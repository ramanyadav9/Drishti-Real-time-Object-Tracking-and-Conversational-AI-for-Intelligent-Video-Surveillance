import { User, Clock, AlertTriangle } from 'lucide-react'
import { timeAgo, severityBadge } from '../../utils/helpers'
import { EVENT_TYPES, SEVERITY_COLORS } from '../../utils/constants'

const TYPE_BORDER_COLORS = {
  detection: 'border-l-blue-500',
  state_change: 'border-l-yellow-500',
  zone_entry: 'border-l-orange-500',
  zone_exit: 'border-l-green-500',
  restricted_breach: 'border-l-red-500',
  loitering_alert: 'border-l-purple-500',
}

const TYPE_BADGE_BG = {
  detection: 'bg-blue-500/15 text-blue-400',
  state_change: 'bg-yellow-500/15 text-yellow-400',
  zone_entry: 'bg-orange-500/15 text-orange-400',
  zone_exit: 'bg-green-500/15 text-green-400',
  restricted_breach: 'bg-red-500/15 text-red-400',
  loitering_alert: 'bg-purple-500/15 text-purple-400',
}

export default function EventCard({ event, onClick, selected }) {
  const typeInfo = EVENT_TYPES[event.event_type] || { label: event.event_type, color: 'gray' }
  const borderColor = TYPE_BORDER_COLORS[event.event_type] || 'border-l-gray-500'
  const badgeBg = TYPE_BADGE_BG[event.event_type] || 'bg-gray-500/15 text-gray-400'
  const severityColor = SEVERITY_COLORS[event.severity] || 'text-gray-400'
  const severityBg = severityBadge(event.severity)

  return (
    <div
      onClick={onClick}
      className={`
        border-l-4 ${borderColor} px-4 py-3 cursor-pointer transition-colors
        ${selected
          ? 'bg-gray-800/80 ring-1 ring-drishti-500/30'
          : 'hover:bg-gray-800/40'
        }
      `}
    >
      {/* Top Row: Type badge + Severity + Timestamp */}
      <div className="flex items-center justify-between mb-1.5">
        <div className="flex items-center gap-2">
          <span className={`inline-flex items-center rounded-full px-2 py-0.5 text-[11px] font-medium ${badgeBg}`}>
            {typeInfo.label}
          </span>
          <span className={`inline-flex items-center rounded-full px-1.5 py-0.5 text-[10px] font-bold text-white ${severityBg}`}>
            {event.severity}
          </span>
        </div>
        <span className="flex items-center gap-1 text-[11px] text-gray-500">
          <Clock className="h-3 w-3" />
          {timeAgo(event.timestamp)}
        </span>
      </div>

      {/* Description */}
      {event.description && (
        <p className="text-sm text-gray-300 leading-snug mb-1.5 line-clamp-2">
          {event.description}
        </p>
      )}

      {/* Bottom Row: Person info + Face ID */}
      <div className="flex items-center gap-3 text-xs text-gray-500">
        {event.person_name && (
          <span className="flex items-center gap-1">
            <User className="h-3 w-3" />
            {event.person_name}
          </span>
        )}
        {event.face_id && (
          <span className="font-mono text-gray-600">
            ID: {event.face_id}
          </span>
        )}
        {event.severity >= 7 && (
          <span className="flex items-center gap-1 text-red-400">
            <AlertTriangle className="h-3 w-3" />
            High Severity
          </span>
        )}
      </div>
    </div>
  )
}
