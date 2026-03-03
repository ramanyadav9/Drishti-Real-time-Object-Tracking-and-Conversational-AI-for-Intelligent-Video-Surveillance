import { User, Bot } from 'lucide-react'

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

      {/* Message bubble */}
      <div
        className={`max-w-[75%] px-4 py-2.5 rounded-2xl text-sm leading-relaxed ${
          isUser
            ? 'bg-drishti-600 text-white rounded-br-md'
            : 'bg-gray-700 text-gray-200 rounded-bl-md'
        }`}
      >
        {message.text}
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
