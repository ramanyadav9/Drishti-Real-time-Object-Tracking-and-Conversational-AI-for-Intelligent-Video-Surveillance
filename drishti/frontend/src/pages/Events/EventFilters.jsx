import { Filter, RotateCcw } from 'lucide-react'
import { EVENT_TYPES } from '../../utils/constants'
import Button from '../../components/common/Button'

export default function EventFilters({ filters, onChange, onApply, onReset }) {
  const hasFilters = filters.event_type || filters.camera_id || filters.severity_min

  return (
    <div className="border-b border-gray-800 bg-gray-900/30 px-6 py-3">
      <div className="flex items-center gap-4 flex-wrap">
        <div className="flex items-center gap-2 text-xs text-gray-400">
          <Filter className="h-3.5 w-3.5" />
          <span className="font-medium">Filters</span>
        </div>

        {/* Event Type Dropdown */}
        <div className="flex flex-col gap-1">
          <select
            value={filters.event_type}
            onChange={(e) => onChange('event_type', e.target.value)}
            className="rounded-lg border border-gray-700 bg-gray-800 px-3 py-1.5 text-sm text-gray-200 focus:border-drishti-500 focus:outline-none focus:ring-1 focus:ring-drishti-500/50 transition-colors"
          >
            <option value="">All Event Types</option>
            {Object.entries(EVENT_TYPES).map(([key, { label }]) => (
              <option key={key} value={key}>
                {label}
              </option>
            ))}
          </select>
        </div>

        {/* Severity Min Dropdown */}
        <div className="flex flex-col gap-1">
          <select
            value={filters.severity_min}
            onChange={(e) => onChange('severity_min', e.target.value)}
            className="rounded-lg border border-gray-700 bg-gray-800 px-3 py-1.5 text-sm text-gray-200 focus:border-drishti-500 focus:outline-none focus:ring-1 focus:ring-drishti-500/50 transition-colors"
          >
            <option value="">Any Severity</option>
            {Array.from({ length: 10 }, (_, i) => i + 1).map((n) => (
              <option key={n} value={n}>
                Severity {'>'}= {n}
              </option>
            ))}
          </select>
        </div>

        {/* Camera ID Input */}
        <div className="flex flex-col gap-1">
          <input
            type="text"
            value={filters.camera_id}
            onChange={(e) => onChange('camera_id', e.target.value)}
            placeholder="Camera ID"
            className="w-32 rounded-lg border border-gray-700 bg-gray-800 px-3 py-1.5 text-sm text-gray-200 placeholder-gray-500 focus:border-drishti-500 focus:outline-none focus:ring-1 focus:ring-drishti-500/50 transition-colors"
          />
        </div>

        {/* Action Buttons */}
        <div className="flex items-center gap-2 ml-auto">
          <Button onClick={onApply} variant="primary" className="text-xs px-3 py-1.5">
            Apply
          </Button>
          {hasFilters && (
            <Button onClick={onReset} variant="ghost" className="text-xs px-3 py-1.5">
              <RotateCcw className="h-3 w-3 mr-1.5 inline" />
              Reset
            </Button>
          )}
        </div>
      </div>
    </div>
  )
}
