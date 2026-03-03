import { User, Shield, Mail, Clock } from 'lucide-react'

export default function UserSettings() {
  // In a real app this would come from auth context / API
  const currentUser = {
    username: 'admin',
    role: 'admin',
    email: 'admin@drishti.local',
    created: 'System default',
  }

  return (
    <div className="space-y-6">
      {/* Current User */}
      <div className="bg-gray-800 rounded-xl p-6 border border-gray-700/50">
        <div className="flex items-center gap-2 mb-5">
          <User className="w-5 h-5 text-drishti-400" />
          <h3 className="text-sm font-medium text-gray-300">Current User</h3>
        </div>

        <div className="flex items-start gap-5">
          <div className="w-14 h-14 bg-drishti-600/20 rounded-full flex items-center justify-center shrink-0">
            <User className="w-7 h-7 text-drishti-400" />
          </div>
          <div className="grid grid-cols-1 sm:grid-cols-2 gap-4 flex-1">
            <div className="flex items-center gap-2">
              <User className="w-4 h-4 text-gray-500" />
              <div>
                <p className="text-xs text-gray-500">Username</p>
                <p className="text-sm text-gray-200">{currentUser.username}</p>
              </div>
            </div>
            <div className="flex items-center gap-2">
              <Shield className="w-4 h-4 text-gray-500" />
              <div>
                <p className="text-xs text-gray-500">Role</p>
                <p className="text-sm text-gray-200 capitalize">{currentUser.role}</p>
              </div>
            </div>
            <div className="flex items-center gap-2">
              <Mail className="w-4 h-4 text-gray-500" />
              <div>
                <p className="text-xs text-gray-500">Email</p>
                <p className="text-sm text-gray-200">{currentUser.email}</p>
              </div>
            </div>
            <div className="flex items-center gap-2">
              <Clock className="w-4 h-4 text-gray-500" />
              <div>
                <p className="text-xs text-gray-500">Account Created</p>
                <p className="text-sm text-gray-200">{currentUser.created}</p>
              </div>
            </div>
          </div>
        </div>
      </div>

      {/* User Management Placeholder */}
      <div className="bg-gray-800 rounded-xl p-6 border border-gray-700/50">
        <div className="flex items-center gap-2 mb-4">
          <Shield className="w-5 h-5 text-drishti-400" />
          <h3 className="text-sm font-medium text-gray-300">User Management</h3>
        </div>
        <div className="text-center py-8">
          <Shield className="w-12 h-12 text-gray-600 mx-auto mb-3" />
          <p className="text-gray-400 text-sm">User management coming soon</p>
          <p className="text-gray-600 text-xs mt-1">
            Add, edit, and remove users with role-based access control
          </p>
        </div>
      </div>
    </div>
  )
}
