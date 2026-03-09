import { useState, useCallback, useRef } from 'react'
import { Plus } from 'lucide-react'
import useCamera from '../../hooks/useCamera'
import Loading from '../../components/common/Loading'
import Button from '../../components/common/Button'
import CameraGrid from './CameraGrid'
import CameraPlayer from './CameraPlayer'
import AddCameraModal from './AddCameraModal'
import { cameraApi } from '../../services/cameraApi'

export default function CamerasPage() {
  const { cameras, loading, refresh } = useCamera()
  const [addOpen, setAddOpen] = useState(false)
  const [selectedId, setSelectedId] = useState(null)
  const [confirmDeleteId, setConfirmDeleteId] = useState(null)
  const timerRef = useRef(null)

  const handleAction = useCallback(async (action, camera) => {
    try {
      if (action === 'start') await cameraApi.start(camera.id)
      else if (action === 'stop') await cameraApi.stop(camera.id)
      else if (action === 'restart') await cameraApi.restart(camera.id)
      else if (action === 'delete') {
        // Inline confirm: first click sets confirm state, second click deletes
        if (confirmDeleteId !== camera.id) {
          setConfirmDeleteId(camera.id)
          clearTimeout(timerRef.current)
          timerRef.current = setTimeout(() => setConfirmDeleteId(null), 3000)
          return
        }
        setConfirmDeleteId(null)
        await cameraApi.delete(camera.id)
      }
      refresh()
    } catch (err) {
      console.error(`Camera ${action} failed:`, err)
    }
  }, [refresh, confirmDeleteId])

  if (loading) return <Loading text="Loading cameras..." />

  if (selectedId) {
    return (
      <div className="h-full flex flex-col">
        <div className="flex items-center gap-3 mb-4">
          <Button variant="ghost" onClick={() => setSelectedId(null)}>
            &larr; Back to cameras
          </Button>
          <h1 className="text-lg font-semibold text-white">
            {cameras.find(c => c.id === selectedId)?.name || 'Camera'}
          </h1>
        </div>
        <div className="flex-1 min-h-0">
          <CameraPlayer cameraId={selectedId} />
        </div>
      </div>
    )
  }

  return (
    <div className="space-y-6">
      <div className="flex items-center justify-between">
        <div>
          <h1 className="text-2xl font-bold text-white">Cameras</h1>
          <p className="text-sm text-gray-400 mt-1">
            {cameras.length} camera{cameras.length !== 1 ? 's' : ''} configured
          </p>
        </div>
        <Button onClick={() => setAddOpen(true)}>
          <span className="flex items-center gap-2">
            <Plus className="w-4 h-4" />
            Add Camera
          </span>
        </Button>
      </div>

      {cameras.length === 0 ? (
        <div className="flex flex-col items-center justify-center py-24 text-gray-500">
          <p className="text-lg mb-2">No cameras configured</p>
          <p className="text-sm">Click "Add Camera" to get started.</p>
        </div>
      ) : (
        <CameraGrid
          cameras={cameras}
          onSelect={(camera) => setSelectedId(camera.id)}
          onAction={handleAction}
          confirmDeleteId={confirmDeleteId}
        />
      )}

      <AddCameraModal
        open={addOpen}
        onClose={() => setAddOpen(false)}
        onCreated={() => {
          setAddOpen(false)
          refresh()
        }}
      />
    </div>
  )
}
