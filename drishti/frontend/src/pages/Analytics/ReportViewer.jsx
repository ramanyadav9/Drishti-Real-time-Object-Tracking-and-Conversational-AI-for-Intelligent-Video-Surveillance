import { FolderOpen, FileText, Clock, Cpu } from 'lucide-react'

export default function ReportViewer({ report }) {
  if (!report) {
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

  return (
    <div className="bg-gray-800 rounded-xl p-6 border border-gray-700/50">
      <div className="flex items-center gap-2 mb-4">
        <FileText className="w-5 h-5 text-drishti-400" />
        <h3 className="text-sm font-medium text-gray-300">{report.title}</h3>
      </div>

      {/* Metadata */}
      <div className="flex items-center gap-4 mb-4 text-[11px] text-gray-500">
        <span className="bg-drishti-600/10 text-drishti-400 border border-drishti-600/20 px-2 py-0.5 rounded-full">
          {report.type?.replace(/_/g, ' ')}
        </span>
        {report.model_used && (
          <span className="flex items-center gap-1">
            <Cpu className="w-3 h-3" />
            {report.model_used}
          </span>
        )}
        {report.timing_ms > 0 && (
          <span className="flex items-center gap-1">
            <Clock className="w-3 h-3" />
            {(report.timing_ms / 1000).toFixed(1)}s
          </span>
        )}
      </div>

      {/* Report Content */}
      <div className="bg-gray-900 rounded-lg p-4 max-h-[500px] overflow-y-auto">
        <pre className="text-sm text-gray-300 whitespace-pre-wrap font-sans leading-relaxed">
          {report.content}
        </pre>
      </div>
    </div>
  )
}
