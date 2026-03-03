import { UserCheck } from 'lucide-react'
import { faceApi } from '../../services/faceApi'

function formatDate(dateStr) {
  if (!dateStr) return '--'
  try {
    return new Date(dateStr).toLocaleDateString(undefined, {
      month: 'short',
      day: 'numeric',
      hour: '2-digit',
      minute: '2-digit',
    })
  } catch {
    return dateStr
  }
}

export default function FaceCard({ face, onClick }) {
  const imageUrl = faceApi.imageUrl(face.face_id)

  return (
    <button
      onClick={onClick}
      className="bg-gray-900 border border-gray-800 rounded-xl overflow-hidden hover:border-gray-600 transition-colors text-left group focus:outline-none focus:ring-2 focus:ring-drishti-500 focus:ring-offset-2 focus:ring-offset-gray-950"
    >
      {/* Face Image */}
      <div className="aspect-square bg-gray-800 relative overflow-hidden">
        <img
          src={imageUrl}
          alt={face.name || `Face ${face.face_id}`}
          className="w-full h-full object-cover group-hover:scale-105 transition-transform duration-300"
          onError={(e) => {
            e.target.style.display = 'none'
            e.target.parentNode.classList.add('flex', 'items-center', 'justify-center')
            const placeholder = document.createElement('div')
            placeholder.className = 'text-gray-600 text-4xl font-bold'
            placeholder.textContent = (face.name || 'U')[0].toUpperCase()
            e.target.parentNode.appendChild(placeholder)
          }}
        />
        {/* Registered badge */}
        {face.registered && (
          <div className="absolute top-2 right-2 bg-green-500/90 backdrop-blur-sm rounded-full p-1" title="Registered">
            <UserCheck className="w-3 h-3 text-white" />
          </div>
        )}
      </div>

      {/* Info */}
      <div className="p-3 space-y-1">
        <p className="text-sm font-semibold text-white truncate">
          {face.name || `Unknown #${face.face_id}`}
        </p>
        <p className="text-xs text-gray-500 truncate" title={`ID: ${face.face_id}`}>
          ID: {face.face_id}
        </p>
        <div className="text-xs text-gray-500 space-y-0.5">
          {face.first_seen && (
            <p>First: {formatDate(face.first_seen)}</p>
          )}
          {face.last_seen && (
            <p>Last: {formatDate(face.last_seen)}</p>
          )}
        </div>
      </div>
    </button>
  )
}
