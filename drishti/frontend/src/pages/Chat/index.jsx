import ChatWindow from './ChatWindow'
import { MessageSquare } from 'lucide-react'

export default function Chat() {
  return (
    <div className="flex flex-col h-[calc(100vh-8rem)]">
      <div className="flex items-center gap-3 mb-4">
        <MessageSquare className="w-7 h-7 text-drishti-400" />
        <div>
          <h1 className="text-2xl font-bold text-white">Intelligence Chat</h1>
          <p className="text-sm text-gray-400">
            Ask questions about surveillance events and analytics
          </p>
        </div>
        <span className="ml-auto text-xs bg-yellow-500/20 text-yellow-400 border border-yellow-500/30 px-2 py-0.5 rounded-full">
          Phase 2
        </span>
      </div>

      <ChatWindow />
    </div>
  )
}
