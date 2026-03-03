import { FolderOpen } from 'lucide-react'

export default function ReportViewer() {
  return (
    <div className="bg-gray-800 rounded-xl p-6 border border-gray-700/50">
      <div className="flex items-center gap-2 mb-4">
        <FolderOpen className="w-5 h-5 text-drishti-400" />
        <h3 className="text-sm font-medium text-gray-300">Reports</h3>
      </div>

      <div className="flex flex-col items-center justify-center py-8 text-center">
        <FolderOpen className="w-12 h-12 text-gray-600 mb-3" />
        <p className="text-gray-400 text-sm">Reports will appear here</p>
        <p className="text-gray-600 text-xs mt-1">
          Generate a report from the panel on the left to get started
        </p>
      </div>
    </div>
  )
}
