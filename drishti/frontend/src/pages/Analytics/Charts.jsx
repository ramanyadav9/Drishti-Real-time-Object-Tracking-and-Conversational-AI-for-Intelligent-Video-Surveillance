import {
  BarChart,
  Bar,
  XAxis,
  YAxis,
  Tooltip,
  ResponsiveContainer,
  LineChart,
  Line,
  CartesianGrid,
} from 'recharts'

const CHART_COLORS = {
  primary: '#6366f1',
  secondary: '#22d3ee',
  accent: '#f59e0b',
  grid: '#374151',
  text: '#9ca3af',
}

function CustomTooltip({ active, payload, label }) {
  if (!active || !payload?.length) return null
  return (
    <div className="bg-gray-900 border border-gray-700 rounded-lg px-3 py-2 shadow-lg">
      <p className="text-xs text-gray-400 mb-1">{label}</p>
      {payload.map((entry, i) => (
        <p key={i} className="text-sm font-medium" style={{ color: entry.color }}>
          {entry.name}: {entry.value}
        </p>
      ))}
    </div>
  )
}

export default function Charts({ hourlyData = [], summaryData }) {
  // Format hourly data for display
  const barData = hourlyData.map((item) => ({
    hour: item.hour != null ? `${String(item.hour).padStart(2, '0')}:00` : item.label || '',
    events: item.count ?? item.events ?? 0,
    alerts: item.alerts ?? 0,
  }))

  // Build a simple trend line from hourly data (cumulative)
  let cumulative = 0
  const trendData = barData.map((item) => {
    cumulative += item.events
    return { hour: item.hour, total: cumulative }
  })

  return (
    <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
      {/* Hourly Event Counts - Bar Chart */}
      <div className="bg-gray-800 rounded-xl p-5 border border-gray-700/50">
        <h3 className="text-sm font-medium text-gray-300 mb-4">Hourly Event Counts</h3>
        {barData.length === 0 ? (
          <p className="text-gray-500 text-sm text-center py-12">No hourly data available</p>
        ) : (
          <ResponsiveContainer width="100%" height={280}>
            <BarChart data={barData} margin={{ top: 5, right: 10, left: -10, bottom: 5 }}>
              <CartesianGrid strokeDasharray="3 3" stroke={CHART_COLORS.grid} />
              <XAxis
                dataKey="hour"
                tick={{ fill: CHART_COLORS.text, fontSize: 11 }}
                axisLine={{ stroke: CHART_COLORS.grid }}
                tickLine={false}
              />
              <YAxis
                tick={{ fill: CHART_COLORS.text, fontSize: 11 }}
                axisLine={{ stroke: CHART_COLORS.grid }}
                tickLine={false}
                allowDecimals={false}
              />
              <Tooltip content={<CustomTooltip />} />
              <Bar
                dataKey="events"
                name="Events"
                fill={CHART_COLORS.primary}
                radius={[4, 4, 0, 0]}
                maxBarSize={32}
              />
              <Bar
                dataKey="alerts"
                name="Alerts"
                fill={CHART_COLORS.accent}
                radius={[4, 4, 0, 0]}
                maxBarSize={32}
              />
            </BarChart>
          </ResponsiveContainer>
        )}
      </div>

      {/* Event Trend - Line Chart */}
      <div className="bg-gray-800 rounded-xl p-5 border border-gray-700/50">
        <h3 className="text-sm font-medium text-gray-300 mb-4">Event Trend (Cumulative)</h3>
        {trendData.length === 0 ? (
          <p className="text-gray-500 text-sm text-center py-12">No trend data available</p>
        ) : (
          <ResponsiveContainer width="100%" height={280}>
            <LineChart data={trendData} margin={{ top: 5, right: 10, left: -10, bottom: 5 }}>
              <CartesianGrid strokeDasharray="3 3" stroke={CHART_COLORS.grid} />
              <XAxis
                dataKey="hour"
                tick={{ fill: CHART_COLORS.text, fontSize: 11 }}
                axisLine={{ stroke: CHART_COLORS.grid }}
                tickLine={false}
              />
              <YAxis
                tick={{ fill: CHART_COLORS.text, fontSize: 11 }}
                axisLine={{ stroke: CHART_COLORS.grid }}
                tickLine={false}
                allowDecimals={false}
              />
              <Tooltip content={<CustomTooltip />} />
              <Line
                type="monotone"
                dataKey="total"
                name="Total Events"
                stroke={CHART_COLORS.secondary}
                strokeWidth={2}
                dot={false}
                activeDot={{ r: 4, fill: CHART_COLORS.secondary }}
              />
            </LineChart>
          </ResponsiveContainer>
        )}
      </div>
    </div>
  )
}
