import { useState, useMemo } from 'react'
import { Activity, Radio, X } from 'lucide-react'
import useEvents from '../../hooks/useEvents'
import useSSE from '../../hooks/useSSE'
import { API_BASE } from '../../utils/constants'
import Loading from '../../components/common/Loading'
import EventFilters from './EventFilters'
import EventList from './EventList'
import EventDetail from './EventDetail'
import EventTimeline from './EventTimeline'

const DEFAULT_FILTERS = {
  event_type: '',
  camera_id: '',
  severity_min: '',
  limit: 100,
}

export default function EventsPage() {
  const [filters, setFilters] = useState(DEFAULT_FILTERS)
  const [appliedFilters, setAppliedFilters] = useState(DEFAULT_FILTERS)
  const [selectedEvent, setSelectedEvent] = useState(null)
  const [view, setView] = useState('list') // 'list' | 'timeline'

  const { events, loading, refresh } = useEvents(appliedFilters)
  const { events: liveEvents, connected } = useSSE(`${API_BASE}/events/stream`)

  const liveCount = liveEvents.length

  function handleApply() {
    setAppliedFilters({ ...filters })
    setSelectedEvent(null)
  }

  function handleReset() {
    setFilters(DEFAULT_FILTERS)
    setAppliedFilters(DEFAULT_FILTERS)
    setSelectedEvent(null)
  }

  function handleFilterChange(key, value) {
    setFilters(prev => ({ ...prev, [key]: value }))
  }

  // Merge live SSE events at the top when no filters are active
  const displayEvents = useMemo(() => {
    const hasActiveFilters = appliedFilters.event_type || appliedFilters.camera_id || appliedFilters.severity_min
    if (!hasActiveFilters && liveEvents.length > 0) {
      const liveIds = new Set(liveEvents.map(e => e.id))
      const deduped = events.filter(e => !liveIds.has(e.id))
      return [...liveEvents, ...deduped]
    }
    return events
  }, [events, liveEvents, appliedFilters])

  return (
    <div className="min-h-screen bg-gray-950 text-white">
      {/* Page Header */}
      <div className="border-b border-gray-800 bg-gray-900/50 px-6 py-4">
        <div className="flex items-center justify-between">
          <div className="flex items-center gap-3">
            <Activity className="h-6 w-6 text-drishti-500" />
            <h1 className="text-xl font-semibold">Events</h1>
            {liveCount > 0 && (
              <span className="flex items-center gap-1.5 rounded-full bg-red-600/20 px-3 py-0.5 text-xs font-medium text-red-400">
                <span className="h-1.5 w-1.5 rounded-full bg-red-500 animate-pulse" />
                {liveCount} live
              </span>
            )}
          </div>
          <div className="flex items-center gap-3">
            {/* SSE Connection indicator */}
            <span className={`flex items-center gap-1.5 text-xs ${connected ? 'text-green-400' : 'text-gray-500'}`}>
              <Radio className="h-3.5 w-3.5" />
              {connected ? 'Live' : 'Disconnected'}
            </span>

            {/* View toggle */}
            <div className="flex rounded-lg border border-gray-700 overflow-hidden">
              <button
                onClick={() => setView('list')}
                className={`px-3 py-1.5 text-xs font-medium transition-colors ${
                  view === 'list' ? 'bg-gray-700 text-white' : 'text-gray-400 hover:text-gray-200'
                }`}
              >
                List
              </button>
              <button
                onClick={() => setView('timeline')}
                className={`px-3 py-1.5 text-xs font-medium transition-colors ${
                  view === 'timeline' ? 'bg-gray-700 text-white' : 'text-gray-400 hover:text-gray-200'
                }`}
              >
                Timeline
              </button>
            </div>
          </div>
        </div>
      </div>

      {/* Filters */}
      <EventFilters
        filters={filters}
        onChange={handleFilterChange}
        onApply={handleApply}
        onReset={handleReset}
      />

      {/* Main Content */}
      <div className="flex flex-1">
        {/* Events List / Timeline */}
        <div className={`flex-1 ${selectedEvent ? 'max-w-2xl' : ''}`}>
          {loading ? (
            <Loading text="Loading events..." />
          ) : displayEvents.length === 0 ? (
            <div className="flex flex-col items-center justify-center py-20 text-gray-500">
              <Activity className="h-12 w-12 mb-3 opacity-30" />
              <p className="text-sm">No events found</p>
              <p className="text-xs mt-1">Try adjusting your filters or wait for new events</p>
            </div>
          ) : view === 'list' ? (
            <EventList
              events={displayEvents}
              onSelect={setSelectedEvent}
              selectedId={selectedEvent?.id}
            />
          ) : (
            <EventTimeline events={displayEvents} />
          )}
        </div>

        {/* Detail Panel */}
        {selectedEvent && (
          <div className="w-[420px] border-l border-gray-800 bg-gray-900/50 overflow-y-auto">
            <div className="flex items-center justify-between px-4 py-3 border-b border-gray-800">
              <h3 className="text-sm font-medium text-gray-300">Event Details</h3>
              <button
                onClick={() => setSelectedEvent(null)}
                className="p-1 rounded hover:bg-gray-800 text-gray-500 hover:text-gray-300 transition-colors"
              >
                <X className="h-4 w-4" />
              </button>
            </div>
            <EventDetail event={selectedEvent} />
          </div>
        )}
      </div>
    </div>
  )
}
