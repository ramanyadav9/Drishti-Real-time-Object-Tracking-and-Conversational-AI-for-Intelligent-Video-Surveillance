import { useState, useEffect } from 'react'
import AnalyticsDashboard from './AnalyticsDashboard'
import ReportGenerator from './ReportGenerator'
import ReportViewer from './ReportViewer'
import SavedReports from './SavedReports'
import { BarChart3 } from 'lucide-react'

export default function Analytics() {
  const [report, setReport] = useState(null)

  return (
    <div className="space-y-6">
      <div className="flex items-center gap-3">
        <BarChart3 className="w-7 h-7 text-drishti-400" />
        <div>
          <h1 className="text-2xl font-bold text-white">Analytics</h1>
          <p className="text-sm text-gray-400">Event statistics and surveillance insights</p>
        </div>
      </div>

      <AnalyticsDashboard />

      <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
        <ReportGenerator onReport={setReport} />
        <ReportViewer report={report} />
      </div>

      <SavedReports />
    </div>
  )
}
