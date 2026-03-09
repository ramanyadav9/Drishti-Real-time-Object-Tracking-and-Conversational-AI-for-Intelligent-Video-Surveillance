import { MapPin, Pencil, Trash2, Camera } from 'lucide-react'

const typeBadge = {
  restricted: 'bg-red-500/20 text-red-400 border-red-500/30',
  loitering: 'bg-orange-500/20 text-orange-400 border-orange-500/30',
}

export default function ZoneCard({ zone, onEdit, onDelete, isConfirmingDelete }) {
  const pointCount = Array.isArray(zone.points) ? zone.points.length : 0
  const badgeClass = typeBadge[zone.zone_type] || 'bg-gray-500/20 text-gray-400 border-gray-500/30'

  return (
    <div className="bg-gray-900 border border-gray-800 rounded-xl p-5 hover:border-gray-700 transition-colors group">
      {/* Header */}
      <div className="flex items-start justify-between mb-3">
        <div className="flex items-center gap-2 min-w-0">
          <MapPin className="w-5 h-5 text-drishti-400 shrink-0" />
          <h3 className="text-white font-semibold truncate">{zone.name}</h3>
        </div>
        <span className={`text-xs font-medium px-2 py-0.5 rounded-full border shrink-0 ${badgeClass}`}>
          {zone.zone_type}
        </span>
      </div>

      {/* Details */}
      <div className="space-y-2 text-sm text-gray-400 mb-4">
        <div className="flex items-center justify-between">
          <span>Threshold</span>
          <span className="text-gray-200 font-medium">{zone.threshold ?? '--'}</span>
        </div>
        <div className="flex items-center justify-between">
          <div className="flex items-center gap-1.5">
            <Camera className="w-3.5 h-3.5" />
            <span>Camera ID</span>
          </div>
          <span className="text-gray-200 font-medium">{zone.camera_id ?? '--'}</span>
        </div>
        <div className="flex items-center justify-between">
          <span>Points</span>
          <span className="text-gray-200 font-medium">
            {pointCount} {pointCount === 1 ? 'vertex' : 'vertices'}
          </span>
        </div>
      </div>

      {/* Actions */}
      <div className="flex items-center gap-2 pt-3 border-t border-gray-800">
        <button
          onClick={() => onEdit(zone)}
          className="flex items-center gap-1.5 text-xs text-gray-400 hover:text-drishti-400 transition-colors"
        >
          <Pencil className="w-3.5 h-3.5" />
          Edit
        </button>
        <button
          onClick={() => onDelete(zone)}
          className={`flex items-center gap-1.5 text-xs transition-colors ${
            isConfirmingDelete
              ? 'text-red-400 bg-red-900/40 px-2 py-0.5 rounded'
              : 'text-gray-400 hover:text-red-400'
          }`}
        >
          <Trash2 className="w-3.5 h-3.5" />
          {isConfirmingDelete ? 'Confirm?' : 'Delete'}
        </button>
      </div>
    </div>
  )
}
