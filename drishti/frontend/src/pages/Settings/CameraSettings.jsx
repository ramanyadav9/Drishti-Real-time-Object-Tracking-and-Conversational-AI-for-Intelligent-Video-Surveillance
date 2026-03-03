import { useState, useEffect } from 'react'
import { cameraApi } from '../../services/cameraApi'
import Loading from '../../components/common/Loading'
import { Camera, Wifi, WifiOff, AlertTriangle } from 'lucide-react'

const statusBadge = {
  running: { label: 'Running', cls: 'bg-green-500/20 text-green-400 border-green-500/30' },
  stopped: { label: 'Stopped', cls: 'bg-gray-500/20 text-gray-400 border-gray-500/30' },
  error: { label: 'Error', cls: 'bg-red-500/20 text-red-400 border-red-500/30' },
}

export default function CameraSettings() {
  const [cameras, setCameras] = useState([])
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState(null)

  useEffect(() => {
    async function fetchCameras() {
      try {
        setLoading(true)
        const data = await cameraApi.list()
        setCameras(Array.isArray(data) ? data : data.cameras || [])
      } catch (err) {
        setError(err.message || 'Failed to load cameras')
      } finally {
        setLoading(false)
      }
    }
    fetchCameras()
  }, [])

  if (loading) return <Loading text="Loading camera configurations..." />

  if (error) {
    return (
      <div className="bg-gray-800 rounded-xl p-8 text-center">
        <AlertTriangle className="w-10 h-10 text-yellow-400 mx-auto mb-3" />
        <p className="text-gray-300">{error}</p>
      </div>
    )
  }

  if (cameras.length === 0) {
    return (
      <div className="bg-gray-800 rounded-xl p-8 text-center border border-gray-700/50">
        <Camera className="w-12 h-12 text-gray-600 mx-auto mb-3" />
        <p className="text-gray-400">No cameras configured</p>
        <p className="text-xs text-gray-600 mt-1">Add cameras from the Cameras page</p>
      </div>
    )
  }

  return (
    <div className="bg-gray-800 rounded-xl border border-gray-700/50 overflow-hidden">
      <div className="overflow-x-auto">
        <table className="w-full text-sm">
          <thead>
            <tr className="border-b border-gray-700">
              <th className="text-left py-3 px-4 text-xs font-medium text-gray-400 uppercase tracking-wider">
                Camera
              </th>
              <th className="text-left py-3 px-4 text-xs font-medium text-gray-400 uppercase tracking-wider">
                Source
              </th>
              <th className="text-left py-3 px-4 text-xs font-medium text-gray-400 uppercase tracking-wider">
                Resolution
              </th>
              <th className="text-left py-3 px-4 text-xs font-medium text-gray-400 uppercase tracking-wider">
                FPS
              </th>
              <th className="text-left py-3 px-4 text-xs font-medium text-gray-400 uppercase tracking-wider">
                Status
              </th>
            </tr>
          </thead>
          <tbody className="divide-y divide-gray-700/50">
            {cameras.map((cam) => {
              const status = statusBadge[cam.status] || statusBadge.stopped
              const StatusIcon = cam.status === 'running' ? Wifi : WifiOff
              return (
                <tr key={cam.id} className="hover:bg-gray-750/50 transition-colors">
                  <td className="py-3 px-4">
                    <div className="flex items-center gap-2">
                      <StatusIcon className={`w-4 h-4 ${cam.status === 'running' ? 'text-green-400' : 'text-gray-500'}`} />
                      <span className="text-gray-200 font-medium">{cam.name}</span>
                    </div>
                  </td>
                  <td className="py-3 px-4">
                    <span className="text-gray-400 font-mono text-xs truncate max-w-[200px] block">
                      {cam.source || cam.url || 'N/A'}
                    </span>
                  </td>
                  <td className="py-3 px-4 text-gray-400">
                    {cam.width && cam.height ? `${cam.width}x${cam.height}` : 'Auto'}
                  </td>
                  <td className="py-3 px-4 text-gray-400">
                    {cam.fps || 'Auto'}
                  </td>
                  <td className="py-3 px-4">
                    <span className={`inline-flex items-center px-2 py-0.5 rounded-full text-xs border ${status.cls}`}>
                      {status.label}
                    </span>
                  </td>
                </tr>
              )
            })}
          </tbody>
        </table>
      </div>
    </div>
  )
}
