import { useEffect, useRef } from 'react'
import useSSE from '../../hooks/useSSE'
import { timeAgo } from '../../utils/helpers'
import { EVENT_TYPES, SEVERITY_COLORS } from '../../utils/constants'
import { Bell, Wifi, WifiOff } from 'lucide-react'

export default function RecentEvents() {
  const { events, connected } = useSSE('/api/v1/events/stream')
  const listRef = useRef(null)

  // Auto-scroll to top when new events arrive
  useEffect(() => {
    if (listRef.current) {
      listRef.current.scrollTop = 0
    }
  }, [events.length])

  const displayEvents = events.slice(0, 10)

  return (
    <div className="bg-gray-900 border border-gray-800 rounded-xl p-4 flex flex-col">
      {/* Header */}
      <div className="flex items-center justify-between mb-3">
        <h3 className="text-sm font-medium text-gray-300">Recent Events</h3>
        <div className="flex items-center gap-1.5">
          {connected ? (
            <Wifi className="w-3.5 h-3.5 text-green-400" />
          ) : (
            <WifiOff className="w-3.5 h-3.5 text-red-400" />
          )}
          <span className={`text-xs ${connected ? 'text-green-400' : 'text-red-400'}`}>
            {connected ? 'Live' : 'Disconnected'}
          </span>
        </div>
      </div>

      {/* Event list */}
      <div ref={listRef} className="flex-1 overflow-auto max-h-[400px] space-y-2">
        {displayEvents.length === 0 ? (
          <div className="flex flex-col items-center justify-center py-8 text-gray-500">
            <Bell className="w-8 h-8 mb-2" />
            <p className="text-sm">No events yet</p>
            <p className="text-xs text-gray-600 mt-1">Events will appear here in real-time</p>
          </div>
        ) : (
          displayEvents.map((event, idx) => {
            const eventType = EVENT_TYPES[event.event_type] || {
              label: event.event_type || 'Unknown',
              color: 'gray',
            }
            const severityClass = SEVERITY_COLORS[event.severity] || 'text-gray-400'

            return (
              <div
                key={event.id || idx}
                className="flex items-start gap-3 p-2.5 rounded-lg bg-gray-800/50 hover:bg-gray-800 transition-colors"
              >
                {/* Type badge */}
                <span
                  className={`inline-flex items-center px-2 py-0.5 rounded text-[10px] font-semibold uppercase tracking-wide shrink-0 mt-0.5 bg-${eventType.color}-500/15 text-${eventType.color}-400 border border-${eventType.color}-500/20`}
                >
                  {eventType.label}
                </span>

                {/* Content */}
                <div className="flex-1 min-w-0">
                  <p className="text-sm text-gray-200 truncate">
                    {event.description || `${eventType.label} detected`}
                  </p>
                  <div className="flex items-center gap-2 mt-1">
                    {event.camera_name && (
                      <span className="text-[11px] text-gray-500">{event.camera_name}</span>
                    )}
                    {event.severity && (
                      <span className={`text-[11px] font-medium ${severityClass}`}>
                        Sev {event.severity}
                      </span>
                    )}
                  </div>
                </div>

                {/* Timestamp */}
                <span className="text-[11px] text-gray-500 shrink-0 mt-0.5">
                  {event.created_at ? timeAgo(event.created_at) : 'now'}
                </span>
              </div>
            )
          })
        )}
      </div>
    </div>
  )
}
