import { useState, useRef } from 'react'
import { Shield, Plus } from 'lucide-react'
import useZones from '../../hooks/useZones'
import { zoneApi } from '../../services/zoneApi'
import Loading from '../../components/common/Loading'
import Button from '../../components/common/Button'
import Modal from '../../components/common/Modal'
import ZoneList from './ZoneList'
import ZoneEditor from './ZoneEditor'

export default function Zones() {
  const { zones, loading, refresh } = useZones()
  const [editorOpen, setEditorOpen] = useState(false)
  const [editingZone, setEditingZone] = useState(null)
  const [confirmDeleteId, setConfirmDeleteId] = useState(null)
  const timerRef = useRef(null)

  const handleAdd = () => {
    setEditingZone(null)
    setEditorOpen(true)
  }

  const handleEdit = (zone) => {
    setEditingZone(zone)
    setEditorOpen(true)
  }

  const handleDelete = async (zone) => {
    if (confirmDeleteId !== zone.id) {
      setConfirmDeleteId(zone.id)
      clearTimeout(timerRef.current)
      timerRef.current = setTimeout(() => setConfirmDeleteId(null), 3000)
      return
    }
    setConfirmDeleteId(null)
    try {
      await zoneApi.delete(zone.id)
      refresh()
    } catch (e) {
      console.error('Failed to delete zone:', e)
    }
  }

  const handleSave = async (data) => {
    try {
      if (editingZone) {
        await zoneApi.update(editingZone.id, data)
      } else {
        await zoneApi.create(data)
      }
      setEditorOpen(false)
      setEditingZone(null)
      refresh()
    } catch (e) {
      console.error('Failed to save zone:', e)
    }
  }

  const handleCancel = () => {
    setEditorOpen(false)
    setEditingZone(null)
  }

  return (
    <div className="space-y-6">
      {/* Header */}
      <div className="flex items-center justify-between">
        <div className="flex items-center gap-3">
          <Shield className="w-7 h-7 text-drishti-400" />
          <div>
            <h1 className="text-2xl font-bold text-white">Zones</h1>
            <p className="text-sm text-gray-400">
              Define restricted and loitering detection zones on camera feeds
            </p>
          </div>
        </div>
        <Button onClick={handleAdd}>
          <span className="flex items-center gap-2">
            <Plus className="w-4 h-4" />
            Add Zone
          </span>
        </Button>
      </div>

      {/* Content */}
      {loading ? (
        <Loading text="Loading zones..." />
      ) : zones.length === 0 ? (
        <div className="flex flex-col items-center justify-center py-20 text-center">
          <Shield className="w-16 h-16 text-gray-600 mb-4" />
          <h3 className="text-lg font-medium text-gray-300">No zones configured</h3>
          <p className="text-sm text-gray-500 mt-1 max-w-md">
            Create zones to define restricted areas or loitering detection regions on your camera feeds.
          </p>
          <Button className="mt-6" onClick={handleAdd}>
            <span className="flex items-center gap-2">
              <Plus className="w-4 h-4" />
              Create First Zone
            </span>
          </Button>
        </div>
      ) : (
        <ZoneList zones={zones} onEdit={handleEdit} onDelete={handleDelete} confirmDeleteId={confirmDeleteId} />
      )}

      {/* Editor Modal */}
      <Modal
        title={editingZone ? 'Edit Zone' : 'Create Zone'}
        open={editorOpen}
        onClose={handleCancel}
        size="max-w-4xl"
      >
        <ZoneEditor
          zone={editingZone}
          onSave={handleSave}
          onCancel={handleCancel}
        />
      </Modal>
    </div>
  )
}
