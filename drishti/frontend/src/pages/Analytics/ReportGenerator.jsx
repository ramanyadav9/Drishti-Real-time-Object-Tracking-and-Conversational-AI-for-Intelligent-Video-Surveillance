import { FileText, Calendar } from 'lucide-react'
import Button from '../../components/common/Button'

export default function ReportGenerator() {
  return (
    <div className="bg-gray-800 rounded-xl p-6 border border-gray-700/50">
      <div className="flex items-center gap-2 mb-4">
        <FileText className="w-5 h-5 text-drishti-400" />
        <h3 className="text-sm font-medium text-gray-300">Report Generator</h3>
      </div>

      <div className="space-y-4">
        {/* Date Range Placeholder */}
        <div className="grid grid-cols-2 gap-3">
          <div>
            <label className="block text-xs text-gray-500 mb-1">Start Date</label>
            <div className="flex items-center gap-2 bg-gray-900 border border-gray-700 rounded-lg px-3 py-2">
              <Calendar className="w-4 h-4 text-gray-500" />
              <span className="text-sm text-gray-500">Select date</span>
            </div>
          </div>
          <div>
            <label className="block text-xs text-gray-500 mb-1">End Date</label>
            <div className="flex items-center gap-2 bg-gray-900 border border-gray-700 rounded-lg px-3 py-2">
              <Calendar className="w-4 h-4 text-gray-500" />
              <span className="text-sm text-gray-500">Select date</span>
            </div>
          </div>
        </div>

        <Button variant="secondary" disabled className="w-full">
          Generate Report
        </Button>

        <p className="text-xs text-gray-500 text-center mt-2">
          Report generation available in Phase 2
        </p>
      </div>
    </div>
  )
}
