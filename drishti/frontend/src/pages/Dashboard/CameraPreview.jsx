import { useState, useEffect } from 'react'
import { cameraApi } from '../../services/cameraApi'
import { CAMERA_STATUSES } from '../../utils/constants'
import Loading from '../../components/common/Loading'
import { Camera, VideoOff } from 'lucide-react'

export default function CameraPreview() {
  const [cameras, setCameras] = useState([])
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    cameraApi.list()
      .then(setCameras)
      .catch(() => setCameras([]))
      .finally(() => setLoading(false))
  }, [])

  if (loading) return <Loading text="Loading cameras..." />

  if (cameras.length === 0) {
    return (
      <div className="bg-gray-900 border border-gray-800 rounded-xl p-8">
        <div className="flex flex-col items-center text-gray-500">
          <Camera className="w-10 h-10 mb-2" />
          <p className="text-sm">No cameras configured</p>
        </div>
      </div>
    )
  }

  return (
    <div className="bg-gray-900 border border-gray-800 rounded-xl p-4">
      <h3 className="text-sm font-medium text-gray-300 mb-3">Camera Feeds</h3>
      <div className="grid grid-cols-2 md:grid-cols-3 lg:grid-cols-4 gap-3">
        {cameras.map((cam) => {
          const status = CAMERA_STATUSES[cam.status] || CAMERA_STATUSES.stopped
          const isRunning = cam.status === 'running'

          return (
            <div
              key={cam.id}
              className="relative bg-gray-800 rounded-lg overflow-hidden border border-gray-700 group"
            >
              {/* Stream thumbnail or placeholder */}
              <div className="aspect-video bg-gray-850 flex items-center justify-center">
                {isRunning ? (
                  <img
                    src={cameraApi.streamUrl(cam.id)}
                    alt={cam.name}
                    className="w-full h-full object-cover"
                    loading="lazy"
                  />
                ) : (
                  <div className="flex flex-col items-center text-gray-600">
                    <VideoOff className="w-8 h-8 mb-1" />
                    <span className="text-xs">Offline</span>
                  </div>
                )}
              </div>

              {/* Info overlay */}
              <div className="absolute bottom-0 left-0 right-0 bg-gradient-to-t from-black/80 to-transparent p-2">
                <div className="flex items-center justify-between">
                  <span className="text-xs text-white font-medium truncate mr-2">
                    {cam.name}
                  </span>
                  <span className="flex items-center gap-1">
                    <span className={`w-2 h-2 rounded-full ${status.color}`} />
                    <span className="text-[10px] text-gray-300">{status.label}</span>
                  </span>
                </div>
              </div>
            </div>
          )
        })}
      </div>
    </div>
  )
}
