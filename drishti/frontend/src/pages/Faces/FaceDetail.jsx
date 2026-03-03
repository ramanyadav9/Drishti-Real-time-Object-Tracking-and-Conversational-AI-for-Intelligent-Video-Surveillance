import { useState } from 'react'
import { Save, Calendar, Clock, Hash, UserCheck } from 'lucide-react'
import { faceApi } from '../../services/faceApi'
import Button from '../../components/common/Button'

function formatDateTime(dateStr) {
  if (!dateStr) return '--'
  try {
    return new Date(dateStr).toLocaleString(undefined, {
      year: 'numeric',
      month: 'short',
      day: 'numeric',
      hour: '2-digit',
      minute: '2-digit',
      second: '2-digit',
    })
  } catch {
    return dateStr
  }
}

export default function FaceDetail({ face, onUpdate }) {
  const [name, setName] = useState(face.name || '')
  const [saving, setSaving] = useState(false)

  const imageUrl = faceApi.imageUrl(face.face_id)

  const handleSave = async () => {
    if (!name.trim()) return
    setSaving(true)
    try {
      await onUpdate(face.face_id, name.trim())
    } finally {
      setSaving(false)
    }
  }

  return (
    <div className="space-y-5">
      {/* Face Image */}
      <div className="flex justify-center">
        <div className="w-40 h-40 rounded-xl overflow-hidden bg-gray-800 border border-gray-700">
          <img
            src={imageUrl}
            alt={face.name || `Face ${face.face_id}`}
            className="w-full h-full object-cover"
            onError={(e) => {
              e.target.style.display = 'none'
            }}
          />
        </div>
      </div>

      {/* Metadata */}
      <div className="bg-gray-800/50 rounded-lg p-4 space-y-3">
        <div className="flex items-center justify-between text-sm">
          <div className="flex items-center gap-2 text-gray-400">
            <Hash className="w-4 h-4" />
            <span>Face ID</span>
          </div>
          <span className="text-gray-200 font-mono text-xs">{face.face_id}</span>
        </div>

        <div className="flex items-center justify-between text-sm">
          <div className="flex items-center gap-2 text-gray-400">
            <UserCheck className="w-4 h-4" />
            <span>Status</span>
          </div>
          <span className={face.registered ? 'text-green-400' : 'text-yellow-400'}>
            {face.registered ? 'Registered' : 'Unregistered'}
          </span>
        </div>

        <div className="flex items-center justify-between text-sm">
          <div className="flex items-center gap-2 text-gray-400">
            <Calendar className="w-4 h-4" />
            <span>First Seen</span>
          </div>
          <span className="text-gray-200 text-xs">{formatDateTime(face.first_seen)}</span>
        </div>

        <div className="flex items-center justify-between text-sm">
          <div className="flex items-center gap-2 text-gray-400">
            <Clock className="w-4 h-4" />
            <span>Last Seen</span>
          </div>
          <span className="text-gray-200 text-xs">{formatDateTime(face.last_seen)}</span>
        </div>
      </div>

      {/* Editable Name */}
      <div>
        <label className="block text-sm font-medium text-gray-300 mb-1">Name</label>
        <div className="flex items-center gap-2">
          <input
            type="text"
            value={name}
            onChange={(e) => setName(e.target.value)}
            placeholder="Enter person's name"
            className="flex-1 bg-gray-800 border border-gray-700 rounded-lg px-3 py-2 text-white text-sm placeholder-gray-500 focus:outline-none focus:border-drishti-500 focus:ring-1 focus:ring-drishti-500"
          />
          <Button onClick={handleSave} disabled={saving || !name.trim()}>
            <span className="flex items-center gap-1.5">
              <Save className="w-4 h-4" />
              {saving ? 'Saving...' : 'Save'}
            </span>
          </Button>
        </div>
      </div>
    </div>
  )
}
