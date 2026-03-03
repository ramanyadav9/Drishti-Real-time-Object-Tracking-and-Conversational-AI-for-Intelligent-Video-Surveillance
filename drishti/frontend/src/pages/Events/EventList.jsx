import EventCard from './EventCard'

export default function EventList({ events, onSelect, selectedId }) {
  return (
    <div className="divide-y divide-gray-800/50 overflow-y-auto" style={{ maxHeight: 'calc(100vh - 160px)' }}>
      {events.map((event) => (
        <EventCard
          key={event.id}
          event={event}
          onClick={() => onSelect(event)}
          selected={selectedId === event.id}
        />
      ))}
    </div>
  )
}
