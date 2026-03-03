import { useState } from 'react'
import { Settings as SettingsIcon } from 'lucide-react'
import GeneralSettings from './GeneralSettings'
import CameraSettings from './CameraSettings'
import UserSettings from './UserSettings'

const tabs = [
  { id: 'general', label: 'General' },
  { id: 'cameras', label: 'Cameras' },
  { id: 'users', label: 'Users' },
]

const tabComponents = {
  general: GeneralSettings,
  cameras: CameraSettings,
  users: UserSettings,
}

export default function Settings() {
  const [activeTab, setActiveTab] = useState('general')
  const ActiveComponent = tabComponents[activeTab]

  return (
    <div className="space-y-6">
      <div className="flex items-center gap-3">
        <SettingsIcon className="w-7 h-7 text-drishti-400" />
        <div>
          <h1 className="text-2xl font-bold text-white">Settings</h1>
          <p className="text-sm text-gray-400">System configuration and management</p>
        </div>
      </div>

      {/* Tab Navigation */}
      <div className="flex gap-1 bg-gray-800 rounded-lg p-1 w-fit">
        {tabs.map((tab) => (
          <button
            key={tab.id}
            onClick={() => setActiveTab(tab.id)}
            className={`px-4 py-2 rounded-md text-sm font-medium transition-colors ${
              activeTab === tab.id
                ? 'bg-drishti-600 text-white'
                : 'text-gray-400 hover:text-gray-200 hover:bg-gray-700'
            }`}
          >
            {tab.label}
          </button>
        ))}
      </div>

      {/* Active Tab Content */}
      <ActiveComponent />
    </div>
  )
}
