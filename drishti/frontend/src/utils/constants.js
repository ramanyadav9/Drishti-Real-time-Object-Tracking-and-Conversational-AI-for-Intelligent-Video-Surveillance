export const API_BASE = '/api/v1'

export const EVENT_TYPES = {
  detection: { label: 'Detection', color: 'blue' },
  state_change: { label: 'State Change', color: 'yellow' },
  zone_entry: { label: 'Zone Entry', color: 'orange' },
  zone_exit: { label: 'Zone Exit', color: 'green' },
  restricted_breach: { label: 'Restricted Breach', color: 'red' },
  loitering_alert: { label: 'Loitering Alert', color: 'purple' },
}

export const SEVERITY_COLORS = {
  1: 'text-gray-400', 2: 'text-blue-400', 3: 'text-cyan-400',
  4: 'text-yellow-400', 5: 'text-orange-400', 6: 'text-orange-500',
  7: 'text-red-400', 8: 'text-red-500', 9: 'text-red-600', 10: 'text-red-700',
}

export const CAMERA_STATUSES = {
  running: { label: 'Running', color: 'bg-green-500' },
  stopped: { label: 'Stopped', color: 'bg-gray-500' },
  error: { label: 'Error', color: 'bg-red-500' },
}
