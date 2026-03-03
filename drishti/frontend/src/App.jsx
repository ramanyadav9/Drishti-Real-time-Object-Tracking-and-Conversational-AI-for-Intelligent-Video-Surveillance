import { Routes, Route, Navigate } from 'react-router-dom'
import { useState, useEffect } from 'react'
import Sidebar from './components/common/Sidebar'
import Header from './components/common/Header'
import Dashboard from './pages/Dashboard'
import Cameras from './pages/Cameras'
import Events from './pages/Events'
import Zones from './pages/Zones'
import Faces from './pages/Faces'
import Analytics from './pages/Analytics'
import Settings from './pages/Settings'
import Chat from './pages/Chat'
import Login from './pages/Login'

export default function App() {
  const [token, setToken] = useState(localStorage.getItem('token'))
  const [sidebarOpen, setSidebarOpen] = useState(true)

  useEffect(() => {
    if (token) localStorage.setItem('token', token)
    else localStorage.removeItem('token')
  }, [token])

  if (!token) {
    return <Login onLogin={setToken} />
  }

  return (
    <div className="flex h-screen bg-gray-950">
      <Sidebar open={sidebarOpen} onToggle={() => setSidebarOpen(!sidebarOpen)} />
      <div className="flex-1 flex flex-col overflow-hidden">
        <Header onLogout={() => setToken(null)} onToggleSidebar={() => setSidebarOpen(!sidebarOpen)} />
        <main className="flex-1 overflow-auto p-4">
          <Routes>
            <Route path="/" element={<Dashboard />} />
            <Route path="/cameras" element={<Cameras />} />
            <Route path="/events" element={<Events />} />
            <Route path="/zones" element={<Zones />} />
            <Route path="/faces" element={<Faces />} />
            <Route path="/analytics" element={<Analytics />} />
            <Route path="/chat" element={<Chat />} />
            <Route path="/settings" element={<Settings />} />
            <Route path="*" element={<Navigate to="/" />} />
          </Routes>
        </main>
      </div>
    </div>
  )
}
