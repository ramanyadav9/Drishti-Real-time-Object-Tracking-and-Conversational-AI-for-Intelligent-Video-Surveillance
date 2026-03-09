import { useState } from 'react'
import { FileText, Calendar, Loader2, Download } from 'lucide-react'
import Button from '../../components/common/Button'
import { reportsApi } from '../../services/analyticsApi'

const REPORT_TYPES = [
  { value: 'daily_summary', label: 'Daily Summary' },
  { value: 'incident_report', label: 'Incident Report' },
  { value: 'zone_report', label: 'Zone Report' },
]

export default function ReportGenerator({ onReport }) {
  const [type, setType] = useState('daily_summary')
  const [dateFrom, setDateFrom] = useState('')
  const [dateTo, setDateTo] = useState('')
  const [zoneName, setZoneName] = useState('')
  const [loading, setLoading] = useState(false)
  const [pdfLoading, setPdfLoading] = useState(false)
  const [error, setError] = useState('')

  const handleGenerate = async () => {
    setLoading(true)
    setError('')
    try {
      const result = await reportsApi.generate(
        type,
        dateFrom || null,
        dateTo || null,
        zoneName || null,
      )
      if (onReport) onReport(result)
    } catch (e) {
      setError(e.message || 'Failed to generate report')
    } finally {
      setLoading(false)
    }
  }

  const handleDownloadPdf = async () => {
    setPdfLoading(true)
    setError('')
    try {
      const blob = await reportsApi.generatePdf(
        type,
        dateFrom || null,
        dateTo || null,
        zoneName || null,
      )
      const url = URL.createObjectURL(blob)
      const a = document.createElement('a')
      a.href = url
      a.download = `drishti_${type}_report.pdf`
      document.body.appendChild(a)
      a.click()
      document.body.removeChild(a)
      URL.revokeObjectURL(url)
    } catch (e) {
      setError(e.message || 'Failed to generate PDF')
    } finally {
      setPdfLoading(false)
    }
  }

  return (
    <div className="bg-gray-800 rounded-xl p-6 border border-gray-700/50">
      <div className="flex items-center gap-2 mb-4">
        <FileText className="w-5 h-5 text-drishti-400" />
        <h3 className="text-sm font-medium text-gray-300">Report Generator</h3>
      </div>

      <div className="space-y-4">
        {/* Report Type */}
        <div>
          <label className="block text-xs text-gray-500 mb-1">Report Type</label>
          <select
            value={type}
            onChange={(e) => setType(e.target.value)}
            className="w-full bg-gray-900 border border-gray-700 rounded-lg px-3 py-2 text-sm text-gray-200 focus:outline-none focus:border-drishti-500"
          >
            {REPORT_TYPES.map((rt) => (
              <option key={rt.value} value={rt.value}>{rt.label}</option>
            ))}
          </select>
        </div>

        {/* Date Range */}
        <div className="grid grid-cols-2 gap-3">
          <div>
            <label className="block text-xs text-gray-500 mb-1">Start Date</label>
            <div className="flex items-center gap-2 bg-gray-900 border border-gray-700 rounded-lg px-3 py-2">
              <Calendar className="w-4 h-4 text-gray-500 shrink-0" />
              <input
                type="date"
                value={dateFrom}
                onChange={(e) => setDateFrom(e.target.value)}
                className="bg-transparent text-sm text-gray-200 focus:outline-none w-full"
              />
            </div>
          </div>
          <div>
            <label className="block text-xs text-gray-500 mb-1">End Date</label>
            <div className="flex items-center gap-2 bg-gray-900 border border-gray-700 rounded-lg px-3 py-2">
              <Calendar className="w-4 h-4 text-gray-500 shrink-0" />
              <input
                type="date"
                value={dateTo}
                onChange={(e) => setDateTo(e.target.value)}
                className="bg-transparent text-sm text-gray-200 focus:outline-none w-full"
              />
            </div>
          </div>
        </div>

        {/* Zone name for zone_report */}
        {type === 'zone_report' && (
          <div>
            <label className="block text-xs text-gray-500 mb-1">Zone Name (optional)</label>
            <input
              type="text"
              value={zoneName}
              onChange={(e) => setZoneName(e.target.value)}
              placeholder="e.g. Server Room"
              className="w-full bg-gray-900 border border-gray-700 rounded-lg px-3 py-2 text-sm text-gray-200 placeholder-gray-500 focus:outline-none focus:border-drishti-500"
            />
          </div>
        )}

        <div className="flex gap-2">
          <Button
            variant="primary"
            onClick={handleGenerate}
            disabled={loading || pdfLoading}
            className="flex-1"
          >
            {loading ? (
              <span className="flex items-center justify-center gap-2">
                <Loader2 className="w-4 h-4 animate-spin" />
                Generating...
              </span>
            ) : (
              'Preview Report'
            )}
          </Button>
          <Button
            variant="secondary"
            onClick={handleDownloadPdf}
            disabled={loading || pdfLoading}
            className="px-3"
            title="Download as PDF"
          >
            {pdfLoading ? (
              <Loader2 className="w-4 h-4 animate-spin" />
            ) : (
              <Download className="w-4 h-4" />
            )}
          </Button>
        </div>

        {error && (
          <p className="text-xs text-red-400 text-center">{error}</p>
        )}
      </div>
    </div>
  )
}
