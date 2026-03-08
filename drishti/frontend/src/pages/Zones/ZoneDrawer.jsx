import { useRef, useState, useEffect, useCallback } from 'react'
import { Undo2, Trash2 } from 'lucide-react'
import Button from '../../components/common/Button'

export default function ZoneDrawer({ snapshotUrl, zoneType = 'restricted', existingPoints = [], onPointsChange }) {
  const canvasRef = useRef(null)
  const containerRef = useRef(null)
  const imgRef = useRef(null)
  const [points, setPoints] = useState([])
  const [isClosed, setIsClosed] = useState(false)
  const [dragIndex, setDragIndex] = useState(-1)
  const [hoverIndex, setHoverIndex] = useState(-1)
  const [cursorPos, setCursorPos] = useState(null)
  const [imgLoaded, setImgLoaded] = useState(false)
  const [canvasSize, setCanvasSize] = useState({ w: 0, h: 0 })
  const isDragging = useRef(false)

  const color = zoneType === 'restricted'
    ? { stroke: '#ef4444', fill: 'rgba(239,68,68,0.2)', glow: 'rgba(239,68,68,0.5)' }
    : { stroke: '#f97316', fill: 'rgba(249,115,22,0.2)', glow: 'rgba(249,115,22,0.5)' }

  const VERTEX_RADIUS = 8
  const VERTEX_HOVER_RADIUS = 12
  const CLOSE_THRESHOLD = 15

  // Load image
  useEffect(() => {
    if (!snapshotUrl) return
    const img = new Image()
    img.crossOrigin = 'anonymous'
    img.onload = () => {
      imgRef.current = img
      setImgLoaded(true)
      updateCanvasSize(img)
    }
    img.onerror = () => {
      setImgLoaded(false)
    }
    img.src = snapshotUrl
  }, [snapshotUrl])

  const updateCanvasSize = useCallback((img) => {
    if (!containerRef.current || !img) return
    const containerWidth = containerRef.current.clientWidth
    const aspect = img.naturalHeight / img.naturalWidth
    const w = containerWidth
    const h = Math.round(containerWidth * aspect)
    setCanvasSize({ w, h })
  }, [])

  // Handle resize
  useEffect(() => {
    const handleResize = () => {
      if (imgRef.current) {
        const oldW = canvasSize.w
        const oldH = canvasSize.h
        updateCanvasSize(imgRef.current)
        // Rescale points after resize
        if (oldW > 0 && oldH > 0) {
          setPoints(prev => {
            if (!containerRef.current || !imgRef.current) return prev
            const newW = containerRef.current.clientWidth
            const aspect = imgRef.current.naturalHeight / imgRef.current.naturalWidth
            const newH = Math.round(newW * aspect)
            return prev.map(([x, y]) => [
              (x / oldW) * newW,
              (y / oldH) * newH
            ])
          })
        }
      }
    }
    window.addEventListener('resize', handleResize)
    return () => window.removeEventListener('resize', handleResize)
  }, [canvasSize, updateCanvasSize])

  // Convert existingPoints (normalized) to pixel coords ONLY on initial load (editing an existing zone)
  const initialLoadDone = useRef(false)
  useEffect(() => {
    if (!imgLoaded || canvasSize.w === 0 || canvasSize.h === 0) return
    if (initialLoadDone.current) return  // only run once
    initialLoadDone.current = true
    if (existingPoints && existingPoints.length >= 3) {
      const pixelPts = existingPoints.map(([nx, ny]) => [
        nx * canvasSize.w,
        ny * canvasSize.h
      ])
      setPoints(pixelPts)
      setIsClosed(true)
    }
  }, [imgLoaded, canvasSize.w, canvasSize.h, existingPoints])

  // Notify parent of normalized points and closed state
  useEffect(() => {
    if (!onPointsChange || canvasSize.w === 0 || canvasSize.h === 0) return
    const normalized = points.map(([x, y]) => [
      parseFloat((x / canvasSize.w).toFixed(6)),
      parseFloat((y / canvasSize.h).toFixed(6))
    ])
    onPointsChange(normalized, isClosed)
  }, [points, isClosed, canvasSize, onPointsChange])

  // Draw
  useEffect(() => {
    const canvas = canvasRef.current
    if (!canvas || !imgRef.current || !imgLoaded) return
    const ctx = canvas.getContext('2d')
    canvas.width = canvasSize.w
    canvas.height = canvasSize.h

    // Draw image
    ctx.drawImage(imgRef.current, 0, 0, canvasSize.w, canvasSize.h)

    if (points.length === 0) return

    // Draw polygon fill if closed
    if (isClosed && points.length >= 3) {
      ctx.beginPath()
      ctx.moveTo(points[0][0], points[0][1])
      for (let i = 1; i < points.length; i++) {
        ctx.lineTo(points[i][0], points[i][1])
      }
      ctx.closePath()
      ctx.fillStyle = color.fill
      ctx.fill()
      ctx.strokeStyle = color.stroke
      ctx.lineWidth = 2
      ctx.stroke()
    } else {
      // Draw lines between points
      ctx.beginPath()
      ctx.moveTo(points[0][0], points[0][1])
      for (let i = 1; i < points.length; i++) {
        ctx.lineTo(points[i][0], points[i][1])
      }
      ctx.strokeStyle = color.stroke
      ctx.lineWidth = 2
      ctx.stroke()

      // Dashed line from last point to cursor
      if (cursorPos && points.length > 0) {
        ctx.beginPath()
        ctx.setLineDash([6, 4])
        ctx.moveTo(points[points.length - 1][0], points[points.length - 1][1])
        ctx.lineTo(cursorPos.x, cursorPos.y)
        ctx.strokeStyle = color.stroke
        ctx.lineWidth = 1.5
        ctx.stroke()
        ctx.setLineDash([])
      }
    }

    // Draw vertices
    points.forEach(([x, y], i) => {
      const isHovered = hoverIndex === i
      const isFirst = i === 0
      const radius = isHovered ? VERTEX_HOVER_RADIUS : VERTEX_RADIUS

      // Close indicator: if not closed and cursor is near first point
      let showCloseIndicator = false
      if (!isClosed && isFirst && cursorPos && points.length >= 3) {
        const dist = Math.hypot(cursorPos.x - x, cursorPos.y - y)
        if (dist < CLOSE_THRESHOLD) {
          showCloseIndicator = true
        }
      }

      // Glow
      if (isHovered || showCloseIndicator) {
        ctx.beginPath()
        ctx.arc(x, y, radius + 4, 0, Math.PI * 2)
        ctx.fillStyle = color.glow
        ctx.fill()
      }

      // Vertex circle
      ctx.beginPath()
      ctx.arc(x, y, showCloseIndicator ? VERTEX_HOVER_RADIUS : radius, 0, Math.PI * 2)
      ctx.fillStyle = '#ffffff'
      ctx.fill()
      ctx.strokeStyle = color.stroke
      ctx.lineWidth = 2.5
      ctx.stroke()

      // Point number
      if (points.length > 1) {
        ctx.fillStyle = '#000000'
        ctx.font = 'bold 10px sans-serif'
        ctx.textAlign = 'center'
        ctx.textBaseline = 'middle'
        ctx.fillText(String(i + 1), x, y)
      }
    })
  }, [points, isClosed, cursorPos, hoverIndex, canvasSize, imgLoaded, color])

  const getCanvasCoords = (e) => {
    const canvas = canvasRef.current
    if (!canvas) return null
    const rect = canvas.getBoundingClientRect()
    const scaleX = canvasSize.w / rect.width
    const scaleY = canvasSize.h / rect.height
    return {
      x: (e.clientX - rect.left) * scaleX,
      y: (e.clientY - rect.top) * scaleY
    }
  }

  const findNearVertex = (pos) => {
    for (let i = 0; i < points.length; i++) {
      const dist = Math.hypot(pos.x - points[i][0], pos.y - points[i][1])
      if (dist < CLOSE_THRESHOLD) return i
    }
    return -1
  }

  const handleMouseDown = (e) => {
    if (e.button === 2) return // right click handled separately
    const pos = getCanvasCoords(e)
    if (!pos) return

    const nearIdx = findNearVertex(pos)

    if (isClosed) {
      // Only allow dragging when closed
      if (nearIdx >= 0) {
        setDragIndex(nearIdx)
        isDragging.current = true
      }
      return
    }

    // Check if clicking near first point to close
    if (!isClosed && points.length >= 3 && nearIdx === 0) {
      setIsClosed(true)
      return
    }

    // If near an existing vertex, start drag
    if (nearIdx >= 0) {
      setDragIndex(nearIdx)
      isDragging.current = true
      return
    }

    // Add new point
    setPoints(prev => [...prev, [pos.x, pos.y]])
  }

  const handleMouseMove = (e) => {
    const pos = getCanvasCoords(e)
    if (!pos) return

    setCursorPos(pos)

    if (isDragging.current && dragIndex >= 0) {
      setPoints(prev => {
        const next = [...prev]
        next[dragIndex] = [pos.x, pos.y]
        return next
      })
      return
    }

    const nearIdx = findNearVertex(pos)
    setHoverIndex(nearIdx)
  }

  const handleMouseUp = () => {
    isDragging.current = false
    setDragIndex(-1)
  }

  const handleMouseLeave = () => {
    setCursorPos(null)
    setHoverIndex(-1)
    isDragging.current = false
    setDragIndex(-1)
  }

  const handleContextMenu = (e) => {
    e.preventDefault()
    const pos = getCanvasCoords(e)
    if (!pos) return
    const nearIdx = findNearVertex(pos)
    if (nearIdx >= 0) {
      setPoints(prev => {
        const next = prev.filter((_, i) => i !== nearIdx)
        if (next.length < 3 && isClosed) {
          setIsClosed(false)
        }
        return next
      })
    }
  }

  const handleUndo = () => {
    if (isClosed) {
      setIsClosed(false)
      return
    }
    setPoints(prev => prev.slice(0, -1))
  }

  const handleClear = () => {
    setPoints([])
    setIsClosed(false)
  }

  if (!snapshotUrl) {
    return (
      <div className="bg-gray-950 border border-gray-800 rounded-xl aspect-video flex items-center justify-center">
        <p className="text-sm text-gray-500">Select a camera to load snapshot</p>
      </div>
    )
  }

  return (
    <div className="space-y-3">
      <div ref={containerRef} className="relative bg-gray-950 border border-gray-800 rounded-xl overflow-hidden">
        {!imgLoaded && (
          <div className="aspect-video flex items-center justify-center">
            <p className="text-sm text-gray-500">Loading snapshot...</p>
          </div>
        )}
        <canvas
          ref={canvasRef}
          className="w-full block"
          style={{ display: imgLoaded ? 'block' : 'none', cursor: isClosed ? (hoverIndex >= 0 ? 'grab' : 'default') : 'crosshair' }}
          onMouseDown={handleMouseDown}
          onMouseMove={handleMouseMove}
          onMouseUp={handleMouseUp}
          onMouseLeave={handleMouseLeave}
          onContextMenu={handleContextMenu}
        />
      </div>

      <div className="flex items-center justify-between">
        <p className="text-xs text-gray-500">
          {isClosed
            ? `${points.length} vertices — polygon closed. Drag to adjust, right-click to remove.`
            : points.length === 0
              ? 'Click on the image to place vertices. Min 3 points to close.'
              : `${points.length} ${points.length === 1 ? 'vertex' : 'vertices'} placed. ${points.length >= 3 ? 'Click first point to close.' : `Need ${3 - points.length} more.`}`
          }
        </p>
        <div className="flex items-center gap-2">
          <Button
            type="button"
            variant="ghost"
            className="px-2 py-1 text-xs"
            onClick={handleUndo}
            disabled={points.length === 0}
          >
            <span className="flex items-center gap-1">
              <Undo2 className="w-3.5 h-3.5" />
              Undo
            </span>
          </Button>
          <Button
            type="button"
            variant="ghost"
            className="px-2 py-1 text-xs text-red-400 hover:text-red-300"
            onClick={handleClear}
            disabled={points.length === 0}
          >
            <span className="flex items-center gap-1">
              <Trash2 className="w-3.5 h-3.5" />
              Clear
            </span>
          </Button>
        </div>
      </div>
    </div>
  )
}
