import { useState, useEffect } from 'react'
import { analyticsApi } from '../../services/analyticsApi'
import Loading from '../../components/common/Loading'
import Charts from './Charts'
import { Activity, AlertTriangle, Camera, Users } from 'lucide-react'

const statCards = [
  { key: 'total_events', label: 'Total Events', icon: Activity, color: 'text-blue-400' },
  { key: 'total_alerts', label: 'Alerts', icon: AlertTriangle, color: 'text-red-400' },
  { key: 'active_cameras', label: 'Active Cameras', icon: Camera, color: 'text-green-400' },
  { key: 'unique_tracks', label: 'Unique Tracks', icon: Users, color: 'text-purple-400' },
]

export default function AnalyticsDashboard() {
  const [summary, setSummary] = useState(null)
  const [hourly, setHourly] = useState([])
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState(null)

  useEffect(() => {
    async function fetchData() {
      try {
        setLoading(true)
        const [summaryData, hourlyData] = await Promise.all([
          analyticsApi.summary(),
          analyticsApi.hourly(),
        ])
        setSummary(summaryData)
        setHourly(hourlyData)
      } catch (err) {
        setError(err.message || 'Failed to load analytics')
      } finally {
        setLoading(false)
      }
    }
    fetchData()
  }, [])

  if (loading) return <Loading text="Loading analytics..." />

  if (error) {
    return (
      <div className="bg-gray-800 rounded-xl p-8 text-center">
        <AlertTriangle className="w-10 h-10 text-yellow-400 mx-auto mb-3" />
        <p className="text-gray-300">{error}</p>
        <p className="text-sm text-gray-500 mt-1">Make sure the backend is running at /api/v1</p>
      </div>
    )
  }

  return (
    <div className="space-y-6">
      {/* Summary Cards */}
      <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
        {statCards.map(({ key, label, icon: Icon, color }) => (
          <div
            key={key}
            className="bg-gray-800 rounded-xl p-5 border border-gray-700/50"
          >
            <div className="flex items-center justify-between">
              <div>
                <p className="text-sm text-gray-400">{label}</p>
                <p className="text-2xl font-bold text-white mt-1">
                  {summary?.[key] ?? 0}
                </p>
              </div>
              <Icon className={`w-8 h-8 ${color} opacity-70`} />
            </div>
          </div>
        ))}
      </div>

      {/* Charts */}
      <Charts hourlyData={hourly} summaryData={summary} />
    </div>
  )
}
