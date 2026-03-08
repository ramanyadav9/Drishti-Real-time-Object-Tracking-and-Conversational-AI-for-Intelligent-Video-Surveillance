export function timeAgo(dateStr) {
  // Backend sends UTC timestamps without 'Z' suffix — append it so JS parses as UTC
  const utcStr = dateStr.endsWith('Z') || dateStr.includes('+') ? dateStr : dateStr + 'Z'
  const seconds = Math.floor((Date.now() - new Date(utcStr)) / 1000)
  if (seconds < 0) return 'just now'
  if (seconds < 60) return `${seconds}s ago`
  const minutes = Math.floor(seconds / 60)
  if (minutes < 60) return `${minutes}m ago`
  const hours = Math.floor(minutes / 60)
  if (hours < 24) return `${hours}h ago`
  return `${Math.floor(hours / 24)}d ago`
}

export function formatDate(dateStr) {
  const utcStr = dateStr.endsWith('Z') || dateStr.includes('+') ? dateStr : dateStr + 'Z'
  return new Date(utcStr).toLocaleString()
}

export function severityBadge(severity) {
  if (severity >= 8) return 'bg-red-600'
  if (severity >= 5) return 'bg-orange-500'
  if (severity >= 3) return 'bg-yellow-500'
  return 'bg-blue-500'
}

export function getToken() {
  return localStorage.getItem('token')
}
