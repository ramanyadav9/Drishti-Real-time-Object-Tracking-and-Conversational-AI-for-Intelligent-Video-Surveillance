import { Activity, Shield, Users, Camera, CalendarDays } from 'lucide-react'

const statCards = [
  { key: 'total_events', label: 'Total Events', icon: Activity, color: 'text-blue-400', bg: 'bg-blue-500/10' },
  { key: 'today_events', label: "Today's Events", icon: CalendarDays, color: 'text-drishti-400', bg: 'bg-drishti-500/10' },
  { key: 'alerts', label: 'Alerts', icon: Shield, color: 'text-red-400', bg: 'bg-red-500/10' },
  { key: 'unique_faces', label: 'Unique Faces', icon: Users, color: 'text-purple-400', bg: 'bg-purple-500/10' },
  { key: 'active_cameras', label: 'Active Cameras', icon: Camera, color: 'text-green-400', bg: 'bg-green-500/10' },
]

export default function DashboardStats({ stats }) {
  return (
    <div className="grid grid-cols-2 md:grid-cols-3 lg:grid-cols-5 gap-4">
      {statCards.map(({ key, label, icon: Icon, color, bg }) => (
        <div
          key={key}
          className="bg-gray-900 border border-gray-800 rounded-xl p-4 hover:border-gray-700 transition-colors"
        >
          <div className="flex items-center justify-between mb-3">
            <span className="text-xs font-medium text-gray-400 uppercase tracking-wider">{label}</span>
            <div className={`w-8 h-8 rounded-lg ${bg} flex items-center justify-center`}>
              <Icon className={`w-4 h-4 ${color}`} />
            </div>
          </div>
          <p className="text-2xl font-bold text-white">
            {stats?.[key] ?? '--'}
          </p>
        </div>
      ))}
    </div>
  )
}
