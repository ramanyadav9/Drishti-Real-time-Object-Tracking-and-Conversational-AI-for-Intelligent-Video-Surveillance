import { Video, Activity } from 'lucide-react'
import { CAMERA_STATUSES } from '../../utils/constants'

export default function CameraOverlay({ camera }) {
  const status = CAMERA_STATUSES[camera.status] || CAMERA_STATUSES.stopped

  return (
    <div className="absolute inset-x-0 bottom-0 bg-gradient-to-t from-black/80 via-black/40 to-transparent p-4 pointer-events-none">
      <div className="flex items-end justify-between">
        {/* Left: name and status */}
        <div className="space-y-1">
          <h3 className="text-sm font-semibold text-white flex items-center gap-2">
            <Video className="w-4 h-4 text-gray-400" />
            {camera.name}
          </h3>
          <div className="flex items-center gap-1.5">
            <span className={`w-2 h-2 rounded-full ${status.color}`} />
            <span className="text-xs text-gray-300">{status.label}</span>
          </div>
        </div>

        {/* Right: FPS counter placeholder */}
        <div className="flex items-center gap-1.5 bg-gray-900/70 backdrop-blur-sm rounded-md px-2 py-1">
          <Activity className="w-3.5 h-3.5 text-drishti-400" />
          <span className="text-xs font-mono text-gray-300">-- FPS</span>
        </div>
      </div>
    </div>
  )
}
