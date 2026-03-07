import { MessageSquare, Plus, Trash2, MessageCircle } from 'lucide-react'
import useChat from '../../hooks/useChat'
import ChatWindow from './ChatWindow'

export default function Chat() {
  const {
    messages,
    loading,
    send,
    newChat,
    switchSession,
    deleteSession,
    activeSessionId,
    sessionList,
  } = useChat()

  return (
    <div className="flex flex-col h-[calc(100vh-8rem)]">
      {/* Header */}
      <div className="flex items-center gap-3 mb-4">
        <MessageSquare className="w-7 h-7 text-drishti-400" />
        <div>
          <h1 className="text-2xl font-bold text-white">Intelligence Chat</h1>
          <p className="text-sm text-gray-400">
            Ask questions about surveillance events and analytics
          </p>
        </div>
        <span className="ml-auto text-xs bg-green-500/20 text-green-400 border border-green-500/30 px-2 py-0.5 rounded-full">
          Live
        </span>
      </div>

      {/* Main Layout: Sidebar + Chat */}
      <div className="flex flex-1 gap-3 min-h-0">
        {/* Sessions Sidebar */}
        <div className="w-56 shrink-0 flex flex-col bg-gray-800 rounded-xl border border-gray-700/50 overflow-hidden">
          {/* New Chat Button */}
          <button
            onClick={newChat}
            className="flex items-center gap-2 m-2 px-3 py-2 bg-drishti-600 hover:bg-drishti-700 text-white text-sm rounded-lg transition-colors"
          >
            <Plus className="w-4 h-4" />
            New Chat
          </button>

          {/* Session List */}
          <div className="flex-1 overflow-y-auto px-2 pb-2 space-y-1">
            {sessionList.length === 0 ? (
              <p className="text-xs text-gray-600 text-center py-4">No conversations yet</p>
            ) : (
              sessionList.map((s) => (
                <div
                  key={s.id}
                  className={`group flex items-center gap-2 px-3 py-2 rounded-lg cursor-pointer transition-colors text-sm ${
                    activeSessionId === s.id
                      ? 'bg-drishti-600/20 text-drishti-300 border border-drishti-600/30'
                      : 'text-gray-400 hover:bg-gray-700/50 hover:text-gray-200 border border-transparent'
                  }`}
                  onClick={() => switchSession(s.id)}
                >
                  <MessageCircle className="w-3.5 h-3.5 shrink-0" />
                  <span className="flex-1 truncate text-xs">{s.title}</span>
                  <button
                    onClick={(e) => { e.stopPropagation(); deleteSession(s.id) }}
                    className="opacity-0 group-hover:opacity-100 text-gray-500 hover:text-red-400 transition-all"
                    title="Delete"
                  >
                    <Trash2 className="w-3 h-3" />
                  </button>
                </div>
              ))
            )}
          </div>
        </div>

        {/* Chat Window */}
        <ChatWindow messages={messages} loading={loading} onSend={send} />
      </div>
    </div>
  )
}
