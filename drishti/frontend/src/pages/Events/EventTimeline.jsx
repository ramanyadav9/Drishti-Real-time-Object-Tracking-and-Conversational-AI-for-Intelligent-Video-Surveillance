import { timeAgo, formatDate, severityBadge } from '../../utils/helpers'
import { EVENT_TYPES, SEVERITY_COLORS } from '../../utils/constants'

const DOT_COLORS = {
  detection: 'bg-blue-500',
  state_change: 'bg-yellow-500',
  zone_entry: 'bg-orange-500',
  zone_exit: 'bg-green-500',
  restricted_breach: 'bg-red-500',
  loitering_alert: 'bg-purple-500',
}

export default function EventTimeline({ events }) {
  if (!events || events.length === 0) return null

  return (
    <div className="px-6 py-4 overflow-y-auto" style={{ maxHeight: 'calc(100vh - 160px)' }}>
      <div className="relative">
        {/* Vertical line */}
        <div className="absolute left-[15px] top-0 bottom-0 w-px bg-gray-800" />

        {events.map((event, i) => {
          const typeInfo = EVENT_TYPES[event.event_type] || { label: event.event_type }
          const dotColor = DOT_COLORS[event.event_type] || 'bg-gray-500'
          const severityColor = SEVERITY_COLORS[event.severity] || 'text-gray-400'
          const isHighSeverity = event.severity >= 7

          return (
            <div key={event.id || i} className="relative flex gap-4 pb-6 last:pb-0">
              {/* Dot */}
              <div className="relative z-10 flex items-center justify-center shrink-0">
                <div
                  className={`h-[11px] w-[11px] rounded-full ring-4 ring-gray-950 ${dotColor} ${
                    isHighSeverity ? 'animate-pulse' : ''
                  }`}
                  style={{ marginLeft: '10px' }}
                />
              </div>

              {/* Content Card */}
              <div className="flex-1 min-w-0 rounded-lg border border-gray-800 bg-gray-900/50 p-3 hover:bg-gray-800/40 transition-colors">
                {/* Header */}
                <div className="flex items-center justify-between mb-1">
                  <div className="flex items-center gap-2">
                    <span className="text-xs font-medium text-gray-200">
                      {typeInfo.label}
                    </span>
                    <span className={`text-[10px] font-bold ${severityColor}`}>
                      S:{event.severity}
                    </span>
                  </div>
                  <span className="text-[11px] text-gray-500" title={formatDate(event.timestamp)}>
                    {timeAgo(event.timestamp)}
                  </span>
                </div>

                {/* Description */}
                {event.description && (
                  <p className="text-sm text-gray-400 leading-snug line-clamp-2">
                    {event.description}
                  </p>
                )}

                {/* Extra info */}
                <div className="flex items-center gap-3 mt-1.5 text-[11px] text-gray-600">
                  {event.person_name && <span>{event.person_name}</span>}
                  {event.camera_id && <span>Cam {event.camera_id}</span>}
                  {event.zone_name && <span>{event.zone_name}</span>}
                </div>
              </div>
            </div>
          )
        })}
      </div>
    </div>
  )
}
