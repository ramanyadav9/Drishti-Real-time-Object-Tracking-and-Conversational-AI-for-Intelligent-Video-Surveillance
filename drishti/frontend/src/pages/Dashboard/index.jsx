import { useState, useEffect } from 'react'
import { analyticsApi } from '../../services/analyticsApi'
import DashboardStats from './DashboardStats'
import CameraPreview from './CameraPreview'
import RecentEvents from './RecentEvents'
import Loading from '../../components/common/Loading'

export default function Dashboard() {
  const [stats, setStats] = useState(null)
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState(null)

  useEffect(() => {
    analyticsApi.summary()
      .then(setStats)
      .catch((err) => setError(err.message))
      .finally(() => setLoading(false))
  }, [])

  if (loading) return <Loading text="Loading dashboard..." />

  return (
    <div className="space-y-6">
      {/* Page header */}
      <div>
        <h1 className="text-2xl font-bold text-white">Dashboard</h1>
        <p className="text-sm text-gray-400 mt-1">Surveillance system overview</p>
      </div>

      {/* Stats row */}
      {error ? (
        <div className="bg-red-500/10 border border-red-500/30 text-red-400 text-sm rounded-lg px-4 py-3">
          Failed to load stats: {error}
        </div>
      ) : (
        <DashboardStats stats={stats} />
      )}

      {/* Main content grid */}
      <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
        {/* Camera previews - takes 2 columns */}
        <div className="lg:col-span-2">
          <CameraPreview />
        </div>

        {/* Recent events - takes 1 column */}
        <div className="lg:col-span-1">
          <RecentEvents />
        </div>
      </div>
    </div>
  )
}
