import { useState, useEffect } from 'react'
import { Archive, Download, FileText, RefreshCw } from 'lucide-react'
import { reportsApi } from '../../services/analyticsApi'

export default function SavedReports() {
  const [reports, setReports] = useState([])
  const [loading, setLoading] = useState(false)

  const fetchReports = async () => {
    setLoading(true)
    try {
      const data = await reportsApi.list()
      setReports(data.reports || [])
    } catch {
      // Intelligence service might not be running
      setReports([])
    } finally {
      setLoading(false)
    }
  }

  useEffect(() => {
    fetchReports()
  }, [])

  const handleDownload = async (filename) => {
    try {
      const blob = await reportsApi.download(filename)
      const url = URL.createObjectURL(blob)
      const a = document.createElement('a')
      a.href = url
      a.download = filename
      document.body.appendChild(a)
      a.click()
      document.body.removeChild(a)
      URL.revokeObjectURL(url)
    } catch {
      // ignore
    }
  }

  if (reports.length === 0 && !loading) return null

  return (
    <div className="bg-gray-800 rounded-xl p-6 border border-gray-700/50">
      <div className="flex items-center gap-2 mb-4">
        <Archive className="w-5 h-5 text-drishti-400" />
        <h3 className="text-sm font-medium text-gray-300">Saved Reports</h3>
        <button
          onClick={fetchReports}
          className="ml-auto text-gray-500 hover:text-gray-300 transition-colors"
          title="Refresh"
        >
          <RefreshCw className={`w-4 h-4 ${loading ? 'animate-spin' : ''}`} />
        </button>
      </div>

      <div className="space-y-2">
        {reports.map((r) => (
          <div
            key={r.filename}
            className="flex items-center gap-3 px-3 py-2 bg-gray-900/50 rounded-lg hover:bg-gray-900 transition-colors group"
          >
            <FileText className="w-4 h-4 text-orange-400 shrink-0" />
            <span className="text-sm text-gray-300 flex-1 truncate">{r.filename}</span>
            <span className="text-xs text-gray-500">{r.size_kb} KB</span>
            <button
              onClick={() => handleDownload(r.filename)}
              className="text-gray-500 hover:text-drishti-400 transition-colors opacity-0 group-hover:opacity-100"
              title="Download"
            >
              <Download className="w-4 h-4" />
            </button>
          </div>
        ))}
      </div>
    </div>
  )
}
