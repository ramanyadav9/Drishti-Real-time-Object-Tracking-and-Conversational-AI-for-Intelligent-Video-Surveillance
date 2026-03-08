import { useState, useEffect, useRef, useCallback } from 'react'
import { Video, VideoOff, Camera } from 'lucide-react'
import Button from '../../components/common/Button'
import { cameraApi } from '../../services/cameraApi'
import ZoneDrawer from './ZoneDrawer'

const defaultForm = {
  name: '',
  zone_type: 'restricted',
  threshold: 30,
  camera_id: '',
}

export default function ZoneEditor({ zone, onSave, onCancel }) {
  const [form, setForm] = useState(defaultForm)
  const [cameras, setCameras] = useState([])
  const [camerasLoading, setCamerasLoading] = useState(true)
  const [drawnPoints, setDrawnPoints] = useState([])
  const [isPolygonClosed, setIsPolygonClosed] = useState(false)
  const [livePreview, setLivePreview] = useState(false)
  const overlayCanvasRef = useRef(null)
  const overlayContainerRef = useRef(null)

  // Fetch cameras on mount
  useEffect(() => {
    let cancelled = false
    const fetchCameras = async () => {
      try {
        const res = await cameraApi.list()
        if (!cancelled) setCameras(res.data || res)
      } catch (e) {
        console.error('Failed to fetch cameras:', e)
      } finally {
        if (!cancelled) setCamerasLoading(false)
      }
    }
    fetchCameras()
    return () => { cancelled = true }
  }, [])

  // Populate form when editing
  useEffect(() => {
    if (zone) {
      setForm({
        name: zone.name || '',
        zone_type: zone.zone_type || 'restricted',
        threshold: zone.threshold ?? 30,
        camera_id: zone.camera_id ?? '',
      })
      setDrawnPoints(zone.points || [])
      setIsPolygonClosed(Array.isArray(zone.points) && zone.points.length >= 3)
    } else {
      setForm(defaultForm)
      setDrawnPoints([])
      setIsPolygonClosed(false)
    }
    setLivePreview(false)
  }, [zone])

  const handleChange = (e) => {
    const { name, value } = e.target
    setForm(prev => ({ ...prev, [name]: value }))
  }

  const handlePointsChange = useCallback((normalizedPoints, closed) => {
    setDrawnPoints(normalizedPoints)
    if (typeof closed === 'boolean') setIsPolygonClosed(closed)
  }, [])

  const handleSubmit = (e) => {
    e.preventDefault()
    if (drawnPoints.length < 3) return

    onSave({
      name: form.name.trim(),
      zone_type: form.zone_type,
      threshold: Number(form.threshold),
      camera_id: Number(form.camera_id),
      points: drawnPoints,
    })
  }

  const selectedCamera = cameras.find(c => String(c.id) === String(form.camera_id))
  const isCameraRunning = selectedCamera?.status === 'running'
  const snapshotUrl = form.camera_id ? cameraApi.snapshotUrl(form.camera_id) : null
  const streamUrl = form.camera_id ? cameraApi.streamUrl(form.camera_id) : null

  const color = form.zone_type === 'restricted'
    ? { stroke: '#ef4444', fill: 'rgba(239,68,68,0.2)' }
    : { stroke: '#f97316', fill: 'rgba(249,115,22,0.2)' }

  // Draw overlay on live preview canvas
  useEffect(() => {
    if (!livePreview || !overlayCanvasRef.current || !overlayContainerRef.current) return
    const canvas = overlayCanvasRef.current
    const container = overlayContainerRef.current
    const rect = container.getBoundingClientRect()
    canvas.width = rect.width
    canvas.height = rect.height
    const ctx = canvas.getContext('2d')
    ctx.clearRect(0, 0, canvas.width, canvas.height)

    if (drawnPoints.length < 3) return

    const pts = drawnPoints.map(([nx, ny]) => [nx * canvas.width, ny * canvas.height])

    ctx.beginPath()
    ctx.moveTo(pts[0][0], pts[0][1])
    for (let i = 1; i < pts.length; i++) {
      ctx.lineTo(pts[i][0], pts[i][1])
    }
    ctx.closePath()
    ctx.fillStyle = color.fill
    ctx.fill()
    ctx.strokeStyle = color.stroke
    ctx.lineWidth = 2
    ctx.stroke()

    // Draw vertices
    pts.forEach(([x, y], i) => {
      ctx.beginPath()
      ctx.arc(x, y, 6, 0, Math.PI * 2)
      ctx.fillStyle = '#ffffff'
      ctx.fill()
      ctx.strokeStyle = color.stroke
      ctx.lineWidth = 2
      ctx.stroke()
      ctx.fillStyle = '#000'
      ctx.font = 'bold 9px sans-serif'
      ctx.textAlign = 'center'
      ctx.textBaseline = 'middle'
      ctx.fillText(String(i + 1), x, y)
    })
  }, [livePreview, drawnPoints, color])

  const inputCls = 'w-full bg-gray-800 border border-gray-700 rounded-lg px-3 py-2 text-white text-sm placeholder-gray-500 focus:outline-none focus:border-drishti-500 focus:ring-1 focus:ring-drishti-500'

  return (
    <form onSubmit={handleSubmit} className="space-y-4">
      {/* Row 1: Name + Zone Type */}
      <div className="grid grid-cols-2 gap-4">
        <div>
          <label className="block text-sm font-medium text-gray-300 mb-1">Zone Name</label>
          <input
            type="text"
            name="name"
            value={form.name}
            onChange={handleChange}
            required
            placeholder="e.g. Server Room Perimeter"
            className={inputCls}
          />
        </div>
        <div>
          <label className="block text-sm font-medium text-gray-300 mb-1">Zone Type</label>
          <select
            name="zone_type"
            value={form.zone_type}
            onChange={handleChange}
            className={inputCls}
          >
            <option value="restricted">Restricted</option>
            <option value="loitering">Loitering</option>
          </select>
        </div>
      </div>

      {/* Row 2: Camera + Threshold */}
      <div className="grid grid-cols-2 gap-4">
        <div>
          <label className="block text-sm font-medium text-gray-300 mb-1">Camera</label>
          {camerasLoading ? (
            <div className={inputCls + ' text-gray-500'}>Loading cameras...</div>
          ) : (
            <select
              name="camera_id"
              value={form.camera_id}
              onChange={handleChange}
              required
              className={inputCls}
            >
              <option value="">Select a camera</option>
              {cameras.map(cam => (
                <option key={cam.id} value={cam.id}>
                  {cam.name || `Camera ${cam.id}`} {cam.status === 'running' ? '' : '(offline)'}
                </option>
              ))}
            </select>
          )}
        </div>
        <div>
          <label className="block text-sm font-medium text-gray-300 mb-1">
            Threshold {form.zone_type === 'loitering' ? '(seconds)' : '(count)'}
          </label>
          <input
            type="number"
            name="threshold"
            value={form.threshold}
            onChange={handleChange}
            min={1}
            className={inputCls}
          />
        </div>
      </div>

      {/* Row 3: Zone Drawer or Live Preview */}
      {form.camera_id && (
        <div>
          <label className="block text-sm font-medium text-gray-300 mb-2">
            Draw Zone Polygon
          </label>

          {!livePreview ? (
            <ZoneDrawer
              snapshotUrl={snapshotUrl}
              zoneType={form.zone_type}
              existingPoints={zone?.points || []}
              onPointsChange={handlePointsChange}
            />
          ) : (
            <div className="space-y-3">
              <div
                ref={overlayContainerRef}
                className="relative bg-gray-950 border border-gray-800 rounded-xl overflow-hidden"
              >
                <img
                  src={streamUrl}
                  alt="Live feed"
                  className="w-full block"
                  style={{ aspectRatio: '16/9' }}
                />
                <canvas
                  ref={overlayCanvasRef}
                  className="absolute inset-0 w-full h-full pointer-events-none"
                />
              </div>
              <p className="text-xs text-gray-500">
                Live preview mode -- zone overlay shown on stream. Switch back to edit points.
              </p>
            </div>
          )}
        </div>
      )}

      {!form.camera_id && (
        <div className="bg-gray-950 border border-gray-800 rounded-xl aspect-video flex items-center justify-center">
          <div className="text-center">
            <Camera className="w-10 h-10 text-gray-600 mx-auto mb-2" />
            <p className="text-sm text-gray-500">Select a camera above to draw zone polygon</p>
          </div>
        </div>
      )}

      {/* Row 4: Point count + Preview toggle + Actions */}
      <div className="flex items-center justify-between pt-1">
        <div className="flex items-center gap-3">
          <span className="text-xs text-gray-400">
            {drawnPoints.length} {drawnPoints.length === 1 ? 'vertex' : 'vertices'}
            {isPolygonClosed && drawnPoints.length >= 3 ? ' (closed)' : ''}
          </span>
          {form.camera_id && isCameraRunning && drawnPoints.length >= 3 && (
            <Button
              type="button"
              variant="ghost"
              className="px-2 py-1 text-xs"
              onClick={() => setLivePreview(prev => !prev)}
            >
              <span className="flex items-center gap-1">
                {livePreview ? <VideoOff className="w-3.5 h-3.5" /> : <Video className="w-3.5 h-3.5" />}
                {livePreview ? 'Edit Points' : 'Preview Live'}
              </span>
            </Button>
          )}
        </div>
        <div className="flex items-center gap-3">
          <Button type="button" variant="secondary" onClick={onCancel}>
            Cancel
          </Button>
          <Button
            type="submit"
            disabled={!form.name.trim() || !form.camera_id || !isPolygonClosed || drawnPoints.length < 3}
          >
            {zone ? 'Update Zone' : 'Create Zone'}
          </Button>
        </div>
      </div>
    </form>
  )
}
