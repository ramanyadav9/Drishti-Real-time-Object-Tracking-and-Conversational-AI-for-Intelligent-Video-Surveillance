import {
  Camera,
  MapPin,
  User,
  Fingerprint,
  Activity,
  AlertTriangle,
  Clock,
  Timer,
  Shield,
  FileText,
  Layers,
} from 'lucide-react'
import { formatDate, severityBadge } from '../../utils/helpers'
import { EVENT_TYPES, SEVERITY_COLORS } from '../../utils/constants'

function DetailRow({ icon: Icon, label, value }) {
  if (value === null || value === undefined || value === '') return null
  return (
    <div className="flex items-start gap-3 py-2.5 border-b border-gray-800/50 last:border-b-0">
      <Icon className="h-4 w-4 mt-0.5 text-gray-500 shrink-0" />
      <div className="min-w-0">
        <p className="text-[11px] uppercase tracking-wider text-gray-500 font-medium mb-0.5">
          {label}
        </p>
        <p className="text-sm text-gray-200 break-words">{value}</p>
      </div>
    </div>
  )
}

export default function EventDetail({ event }) {
  if (!event) return null

  const typeInfo = EVENT_TYPES[event.event_type] || { label: event.event_type, color: 'gray' }
  const severityColor = SEVERITY_COLORS[event.severity] || 'text-gray-400'
  const severityBg = severityBadge(event.severity)

  return (
    <div className="p-4 space-y-4">
      {/* Header: Type + Severity */}
      <div className="flex items-center gap-3">
        <span className="inline-flex items-center rounded-lg bg-gray-800 px-3 py-1.5 text-sm font-medium text-gray-200">
          <Activity className="h-4 w-4 mr-2 text-drishti-500" />
          {typeInfo.label}
        </span>
        <span className={`inline-flex items-center rounded-full px-2.5 py-1 text-xs font-bold text-white ${severityBg}`}>
          Severity {event.severity}/10
        </span>
      </div>

      {/* Snapshot Preview */}
      {event.snapshot_path && (
        <div className="rounded-lg overflow-hidden border border-gray-800">
          <img
            src={event.snapshot_path}
            alt="Event snapshot"
            className="w-full h-48 object-cover bg-gray-800"
            onError={(e) => { e.target.style.display = 'none' }}
          />
        </div>
      )}

      {/* Detail Fields */}
      <div className="rounded-lg border border-gray-800 bg-gray-900/50 px-4">
        <DetailRow
          icon={Clock}
          label="Timestamp"
          value={formatDate(event.timestamp)}
        />
        <DetailRow
          icon={Camera}
          label="Camera ID"
          value={event.camera_id}
        />
        <DetailRow
          icon={MapPin}
          label="Zone"
          value={event.zone_name}
        />
        <DetailRow
          icon={Layers}
          label="Zone Type"
          value={event.zone_type}
        />
        <DetailRow
          icon={Fingerprint}
          label="Face ID"
          value={event.face_id}
        />
        <DetailRow
          icon={User}
          label="Person"
          value={event.person_name}
        />
        <DetailRow
          icon={Shield}
          label="Posture"
          value={event.posture}
        />
        <DetailRow
          icon={FileText}
          label="Description"
          value={event.description}
        />
        {event.loitering_seconds != null && event.loitering_seconds > 0 && (
          <DetailRow
            icon={Timer}
            label="Loitering Duration"
            value={`${event.loitering_seconds} seconds`}
          />
        )}
      </div>

      {/* Severity Indicator Bar */}
      <div className="rounded-lg border border-gray-800 bg-gray-900/50 p-4">
        <p className="text-[11px] uppercase tracking-wider text-gray-500 font-medium mb-2">
          Threat Level
        </p>
        <div className="flex items-center gap-3">
          <div className="flex-1 h-2 bg-gray-800 rounded-full overflow-hidden">
            <div
              className={`h-full rounded-full transition-all ${severityBg}`}
              style={{ width: `${(event.severity / 10) * 100}%` }}
            />
          </div>
          <span className={`text-sm font-bold ${severityColor}`}>
            {event.severity}/10
          </span>
        </div>
        {event.severity >= 7 && (
          <div className="mt-2 flex items-center gap-1.5 text-xs text-red-400">
            <AlertTriangle className="h-3.5 w-3.5" />
            <span>High severity event -- investigate immediately</span>
          </div>
        )}
      </div>

      {/* Metadata (if present) */}
      {event.metadata_json && Object.keys(event.metadata_json).length > 0 && (
        <div className="rounded-lg border border-gray-800 bg-gray-900/50 p-4">
          <p className="text-[11px] uppercase tracking-wider text-gray-500 font-medium mb-2">
            Metadata
          </p>
          <pre className="text-xs text-gray-400 overflow-x-auto whitespace-pre-wrap">
            {JSON.stringify(event.metadata_json, null, 2)}
          </pre>
        </div>
      )}
    </div>
  )
}
