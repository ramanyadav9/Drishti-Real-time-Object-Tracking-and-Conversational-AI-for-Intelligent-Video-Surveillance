import { useRef, useEffect } from 'react'
import useChat from '../../hooks/useChat'
import MessageBubble from './MessageBubble'
import QueryInput from './QueryInput'
import SuggestedQueries from './SuggestedQueries'
import { Bot } from 'lucide-react'

export default function ChatWindow() {
  const { messages, loading, send } = useChat()
  const messagesEndRef = useRef(null)

  useEffect(() => {
    messagesEndRef.current?.scrollIntoView({ behavior: 'smooth' })
  }, [messages])

  const handleSend = (text) => {
    if (!text.trim()) return
    send(text.trim())
  }

  return (
    <div className="flex flex-col flex-1 bg-gray-800 rounded-xl border border-gray-700/50 overflow-hidden">
      {/* Message Area */}
      <div className="flex-1 overflow-y-auto p-4 space-y-3">
        {messages.length === 0 ? (
          <div className="flex flex-col items-center justify-center h-full text-center">
            <div className="w-16 h-16 bg-drishti-600/20 rounded-full flex items-center justify-center mb-4">
              <Bot className="w-8 h-8 text-drishti-400" />
            </div>
            <p className="text-gray-300 font-medium">Drishti Intelligence</p>
            <p className="text-sm text-gray-500 mt-1 max-w-sm">
              Ask questions about your surveillance data. Try one of the suggestions below.
            </p>
            <div className="mt-6">
              <SuggestedQueries onSelect={handleSend} />
            </div>
          </div>
        ) : (
          <>
            {messages.map((msg, i) => (
              <MessageBubble key={i} message={msg} />
            ))}
            {loading && (
              <div className="flex items-center gap-2 text-gray-500 text-sm pl-2">
                <div className="flex gap-1">
                  <span className="w-1.5 h-1.5 bg-gray-500 rounded-full animate-bounce" style={{ animationDelay: '0ms' }} />
                  <span className="w-1.5 h-1.5 bg-gray-500 rounded-full animate-bounce" style={{ animationDelay: '150ms' }} />
                  <span className="w-1.5 h-1.5 bg-gray-500 rounded-full animate-bounce" style={{ animationDelay: '300ms' }} />
                </div>
                <span>Thinking...</span>
              </div>
            )}
            <div ref={messagesEndRef} />
          </>
        )}
      </div>

      {/* Input Area */}
      <div className="border-t border-gray-700 p-3">
        {messages.length > 0 && (
          <div className="mb-2">
            <SuggestedQueries onSelect={handleSend} />
          </div>
        )}
        <QueryInput onSend={handleSend} disabled={loading} />
      </div>
    </div>
  )
}
