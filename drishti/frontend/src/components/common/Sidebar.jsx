import { NavLink } from 'react-router-dom'
import { LayoutDashboard, Camera, Bell, Map, Users, BarChart3, MessageSquare, Settings, Eye } from 'lucide-react'
import clsx from 'clsx'

const links = [
  { to: '/', icon: LayoutDashboard, label: 'Dashboard' },
  { to: '/cameras', icon: Camera, label: 'Cameras' },
  { to: '/events', icon: Bell, label: 'Events' },
  { to: '/zones', icon: Map, label: 'Zones' },
  { to: '/faces', icon: Users, label: 'Faces' },
  { to: '/analytics', icon: BarChart3, label: 'Analytics' },
  { to: '/chat', icon: MessageSquare, label: 'Chat' },
  { to: '/settings', icon: Settings, label: 'Settings' },
]

export default function Sidebar({ open }) {
  return (
    <aside className={clsx(
      'bg-gray-900 border-r border-gray-800 flex flex-col transition-all duration-200',
      open ? 'w-56' : 'w-16'
    )}>
      <div className="flex items-center gap-2 p-4 border-b border-gray-800">
        <Eye className="w-7 h-7 text-drishti-500 shrink-0" />
        {open && <span className="text-lg font-bold text-white">Drishti</span>}
      </div>
      <nav className="flex-1 py-3">
        {links.map(({ to, icon: Icon, label }) => (
          <NavLink
            key={to}
            to={to}
            end={to === '/'}
            className={({ isActive }) => clsx(
              'flex items-center gap-3 px-4 py-2.5 mx-2 rounded-lg text-sm transition-colors',
              isActive ? 'bg-drishti-600/20 text-drishti-400' : 'text-gray-400 hover:bg-gray-800 hover:text-white'
            )}
          >
            <Icon className="w-5 h-5 shrink-0" />
            {open && <span>{label}</span>}
          </NavLink>
        ))}
      </nav>
    </aside>
  )
}
