import { Menu, LogOut, Wifi, WifiOff } from 'lucide-react'
import useSSE from '../../hooks/useSSE'

export default function Header({ onLogout, onToggleSidebar }) {
  const { connected } = useSSE('/api/v1/events/stream')

  return (
    <header className="bg-gray-900 border-b border-gray-800 px-4 py-3 flex items-center justify-between">
      <div className="flex items-center gap-3">
        <button onClick={onToggleSidebar} className="text-gray-400 hover:text-white">
          <Menu className="w-5 h-5" />
        </button>
        <h1 className="text-sm font-medium text-gray-300">AI Surveillance System</h1>
      </div>
      <div className="flex items-center gap-4">
        <div className="flex items-center gap-1.5 text-xs">
          {connected
            ? <><Wifi className="w-3.5 h-3.5 text-green-400" /><span className="text-green-400">Live</span></>
            : <><WifiOff className="w-3.5 h-3.5 text-red-400" /><span className="text-red-400">Offline</span></>
          }
        </div>
        <button onClick={onLogout} className="flex items-center gap-1.5 text-xs text-gray-400 hover:text-red-400">
          <LogOut className="w-4 h-4" />
          Logout
        </button>
      </div>
    </header>
  )
}
