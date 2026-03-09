import { User, Bot, Clock, Cpu } from 'lucide-react'
import EventCardInChat from './EventCardInChat'

export default function MessageBubble({ message }) {
  const isUser = message.role === 'user'

  return (
    <div className={`flex gap-3 ${isUser ? 'justify-end' : 'justify-start'}`}>
      {/* Assistant avatar */}
      {!isUser && (
        <div className="w-7 h-7 bg-drishti-600/20 rounded-full flex items-center justify-center shrink-0 mt-0.5">
          <Bot className="w-4 h-4 text-drishti-400" />
        </div>
      )}

      <div className={`max-w-[75%] ${isUser ? '' : 'space-y-2'}`}>
        {/* Message bubble */}
        <div
          className={`px-4 py-2.5 rounded-2xl text-sm leading-relaxed whitespace-pre-wrap ${
            isUser
              ? 'bg-drishti-600 text-white rounded-br-md'
              : message.isError
                ? 'bg-red-900/30 text-red-300 rounded-bl-md border border-red-800/40'
                : 'bg-gray-700 text-gray-200 rounded-bl-md'
          }`}
        >
          {message.text}
        </div>

        {/* Source events (assistant only) */}
        {!isUser && message.sources?.length > 0 && (
          <div className="space-y-1.5 pl-1">
            <p className="text-[10px] text-gray-500 uppercase tracking-wider">Sources</p>
            {message.sources.slice(0, 3).map((src, i) => (
              <EventCardInChat key={i} event={src} />
            ))}
          </div>
        )}

        {/* Model + timing metadata (assistant only) */}
        {!isUser && (message.model || message.timing > 0) && (
          <div className="flex items-center gap-3 pl-1 text-[10px] text-gray-600">
            {message.model && (
              <span className="flex items-center gap-1">
                <Cpu className="w-3 h-3" />
                {message.model}
              </span>
            )}
            {message.timing > 0 && (
              <span className="flex items-center gap-1">
                <Clock className="w-3 h-3" />
                {(message.timing / 1000).toFixed(1)}s
              </span>
            )}
          </div>
        )}
      </div>

      {/* User avatar */}
      {isUser && (
        <div className="w-7 h-7 bg-blue-600/20 rounded-full flex items-center justify-center shrink-0 mt-0.5">
          <User className="w-4 h-4 text-blue-400" />
        </div>
      )}
    </div>
  )
}
