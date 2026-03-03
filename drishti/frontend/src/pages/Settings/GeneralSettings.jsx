import { useState, useEffect } from 'react'
import { api } from '../../services/api'
import Loading from '../../components/common/Loading'
import { Heart, Server, Info, CheckCircle, XCircle } from 'lucide-react'

export default function GeneralSettings() {
  const [health, setHealth] = useState(null)
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState(null)

  useEffect(() => {
    async function checkHealth() {
      try {
        setLoading(true)
        const data = await api.get('/health')
        setHealth(data)
      } catch (err) {
        setError(err.message || 'Health check failed')
      } finally {
        setLoading(false)
      }
    }
    checkHealth()
  }, [])

  return (
    <div className="space-y-6">
      {/* App Info */}
      <div className="bg-gray-800 rounded-xl p-6 border border-gray-700/50">
        <div className="flex items-center gap-2 mb-4">
          <Info className="w-5 h-5 text-drishti-400" />
          <h3 className="text-sm font-medium text-gray-300">Application Info</h3>
        </div>
        <div className="grid grid-cols-1 sm:grid-cols-2 gap-4">
          <InfoRow label="Application" value="Drishti" />
          <InfoRow label="Version" value="v1.0.0" />
          <InfoRow label="Backend Framework" value="FastAPI" />
          <InfoRow label="AI Engine" value="YOLOv8 + ByteTrack" />
        </div>
      </div>

      {/* API Endpoint */}
      <div className="bg-gray-800 rounded-xl p-6 border border-gray-700/50">
        <div className="flex items-center gap-2 mb-4">
          <Server className="w-5 h-5 text-drishti-400" />
          <h3 className="text-sm font-medium text-gray-300">API Configuration</h3>
        </div>
        <div className="grid grid-cols-1 sm:grid-cols-2 gap-4">
          <InfoRow label="API Endpoint" value="/api/v1" />
          <InfoRow label="WebSocket" value="/api/v1/streams" />
          <InfoRow label="Auth Method" value="JWT Bearer Token" />
          <InfoRow label="Database" value="PostgreSQL (asyncpg)" />
        </div>
      </div>

      {/* Health Check */}
      <div className="bg-gray-800 rounded-xl p-6 border border-gray-700/50">
        <div className="flex items-center gap-2 mb-4">
          <Heart className="w-5 h-5 text-drishti-400" />
          <h3 className="text-sm font-medium text-gray-300">Health Check</h3>
        </div>

        {loading ? (
          <Loading text="Checking backend health..." />
        ) : error ? (
          <div className="flex items-center gap-3 p-4 bg-red-900/20 rounded-lg border border-red-800/30">
            <XCircle className="w-5 h-5 text-red-400 shrink-0" />
            <div>
              <p className="text-sm text-red-300 font-medium">Backend Unreachable</p>
              <p className="text-xs text-red-400/70 mt-1">{error}</p>
            </div>
          </div>
        ) : (
          <div className="space-y-3">
            <div className="flex items-center gap-3 p-4 bg-green-900/20 rounded-lg border border-green-800/30">
              <CheckCircle className="w-5 h-5 text-green-400 shrink-0" />
              <div>
                <p className="text-sm text-green-300 font-medium">Backend Online</p>
                <p className="text-xs text-green-400/70 mt-1">
                  Status: {health?.status || 'ok'}
                </p>
              </div>
            </div>
            {health && (
              <div className="grid grid-cols-1 sm:grid-cols-2 gap-4 mt-3">
                {Object.entries(health).map(([key, value]) => (
                  <InfoRow
                    key={key}
                    label={key.replace(/_/g, ' ')}
                    value={typeof value === 'object' ? JSON.stringify(value) : String(value)}
                  />
                ))}
              </div>
            )}
          </div>
        )}
      </div>
    </div>
  )
}

function InfoRow({ label, value }) {
  return (
    <div>
      <p className="text-xs text-gray-500 capitalize">{label}</p>
      <p className="text-sm text-gray-200 mt-0.5 font-mono">{value}</p>
    </div>
  )
}
