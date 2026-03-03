import { AlertTriangle, Clock, Camera } from 'lucide-react'

export default function EventCardInChat({ event }) {
  if (!event) return null

  const severity = event.severity ?? 0
  const severityColor =
    severity >= 7 ? 'text-red-400 bg-red-500/10 border-red-500/20' :
    severity >= 4 ? 'text-yellow-400 bg-yellow-500/10 border-yellow-500/20' :
    'text-blue-400 bg-blue-500/10 border-blue-500/20'

  return (
    <div className={`rounded-lg border p-3 text-xs ${severityColor}`}>
      <div className="flex items-center gap-2 mb-2">
        <AlertTriangle className="w-3.5 h-3.5" />
        <span className="font-medium capitalize">
          {event.event_type?.replace(/_/g, ' ') || 'Event'}
        </span>
        <span className="ml-auto opacity-70">Severity {severity}</span>
      </div>
      <div className="flex items-center gap-3 text-[10px] opacity-70">
        {event.camera_name && (
          <span className="flex items-center gap-1">
            <Camera className="w-3 h-3" />
            {event.camera_name}
          </span>
        )}
        {event.timestamp && (
          <span className="flex items-center gap-1">
            <Clock className="w-3 h-3" />
            {new Date(event.timestamp).toLocaleTimeString()}
          </span>
        )}
      </div>
      {event.description && (
        <p className="mt-1.5 opacity-80">{event.description}</p>
      )}
    </div>
  )
}
