const suggestions = [
  'How many people detected today?',
  'Any security alerts?',
  'Show zone breach events',
  'Camera status summary',
  'Most active camera today',
  'Any loitering alerts?',
]

export default function SuggestedQueries({ onSelect }) {
  return (
    <div className="flex flex-wrap gap-2">
      {suggestions.map((query) => (
        <button
          key={query}
          onClick={() => onSelect(query)}
          className="text-xs bg-gray-700/50 hover:bg-gray-700 text-gray-400 hover:text-gray-200 border border-gray-600/50 rounded-full px-3 py-1.5 transition-colors"
        >
          {query}
        </button>
      ))}
    </div>
  )
}
