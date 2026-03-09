import { Play, Square, RotateCcw, Trash2, MapPin } from 'lucide-react'
import { cameraApi } from '../../services/cameraApi'
import { CAMERA_STATUSES } from '../../utils/constants'

export default function CameraCard({ camera, onSelect, onAction, isConfirmingDelete }) {
  const status = CAMERA_STATUSES[camera.status] || CAMERA_STATUSES.stopped
  const isRunning = camera.status === 'running'

  return (
    <div className="bg-gray-900 border border-gray-800 rounded-xl overflow-hidden hover:border-gray-700 transition-colors group">
      {/* Preview area */}
      <div
        className="relative aspect-video bg-gray-950 cursor-pointer"
        onClick={onSelect}
      >
        {isRunning ? (
          <img
            src={cameraApi.streamUrl(camera.id)}
            alt={camera.name}
            className="w-full h-full object-cover"
          />
        ) : (
          <div className="flex items-center justify-center h-full text-gray-600">
            <span className="text-sm">Camera offline</span>
          </div>
        )}

        {/* Status badge */}
        <div className="absolute top-2 right-2 flex items-center gap-1.5 bg-gray-900/80 backdrop-blur-sm rounded-full px-2.5 py-1">
          <span className={`w-2 h-2 rounded-full ${status.color}`} />
          <span className="text-xs text-gray-300">{status.label}</span>
        </div>
      </div>

      {/* Info */}
      <div className="p-4 space-y-3">
        <div>
          <h3 className="text-sm font-semibold text-white truncate">{camera.name}</h3>
          {camera.location && (
            <p className="text-xs text-gray-500 flex items-center gap-1 mt-1">
              <MapPin className="w-3 h-3" />
              {camera.location}
              {camera.building && ` - ${camera.building}`}
              {camera.block && ` (${camera.block})`}
            </p>
          )}
        </div>

        {/* Actions */}
        <div className="flex items-center gap-2">
          {isRunning ? (
            <>
              <button
                onClick={() => onAction('stop')}
                className="flex items-center gap-1.5 px-3 py-1.5 rounded-lg bg-gray-800 hover:bg-gray-700 text-gray-300 text-xs transition-colors"
                title="Stop"
              >
                <Square className="w-3.5 h-3.5" />
                Stop
              </button>
              <button
                onClick={() => onAction('restart')}
                className="flex items-center gap-1.5 px-3 py-1.5 rounded-lg bg-gray-800 hover:bg-gray-700 text-gray-300 text-xs transition-colors"
                title="Restart"
              >
                <RotateCcw className="w-3.5 h-3.5" />
                Restart
              </button>
            </>
          ) : (
            <button
              onClick={() => onAction('start')}
              className="flex items-center gap-1.5 px-3 py-1.5 rounded-lg bg-drishti-600 hover:bg-drishti-700 text-white text-xs transition-colors"
              title="Start"
            >
              <Play className="w-3.5 h-3.5" />
              Start
            </button>
          )}
          <button
            onClick={() => onAction('delete')}
            className={`ml-auto flex items-center gap-1.5 px-3 py-1.5 rounded-lg text-xs transition-colors ${
              isConfirmingDelete
                ? 'bg-red-600 text-white hover:bg-red-700'
                : 'bg-gray-800 hover:bg-red-900/60 text-gray-400 hover:text-red-400'
            }`}
            title={isConfirmingDelete ? 'Click again to confirm' : 'Delete'}
          >
            <Trash2 className="w-3.5 h-3.5" />
            {isConfirmingDelete && <span>Confirm?</span>}
          </button>
        </div>
      </div>
    </div>
  )
}
