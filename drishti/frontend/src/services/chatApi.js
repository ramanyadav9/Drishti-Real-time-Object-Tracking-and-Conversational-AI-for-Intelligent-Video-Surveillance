const INTEL_BASE = '/intel'

async function intelRequest(path, options = {}) {
  const headers = { ...options.headers }
  if (options.body && !(options.body instanceof FormData)) {
    headers['Content-Type'] = 'application/json'
  }

  const res = await fetch(`${INTEL_BASE}${path}`, { ...options, headers })
  if (!res.ok) {
    const err = await res.json().catch(() => ({ detail: res.statusText }))
    throw new Error(err.detail || 'Intelligence service request failed')
  }

  // Handle PDF downloads
  const ct = res.headers.get('content-type')
  if (ct && ct.includes('application/pdf')) {
    return res.blob()
  }
  return res.json()
}

export const chatApi = {
  send: async (message, sessionId = null, modelPreference = null) => {
    const payload = { message }
    if (sessionId) payload.session_id = sessionId
    if (modelPreference) payload.model_preference = modelPreference
    return intelRequest('/chat', { method: 'POST', body: JSON.stringify(payload) })
  },

  getSession: (sessionId) => intelRequest(`/chat/sessions/${sessionId}`),

  listSessions: () => intelRequest('/chat/sessions'),

  deleteSession: (sessionId) => intelRequest(`/chat/sessions/${sessionId}`, { method: 'DELETE' }),

  // Generate PDF report from a chat session
  generateReport: (sessionId) =>
    intelRequest(`/chat/sessions/${sessionId}/report`, { method: 'POST' }),

  // Download the PDF report
  downloadReport: async (sessionId) => {
    const res = await fetch(`${INTEL_BASE}/chat/sessions/${sessionId}/report/download`)
    if (!res.ok) throw new Error('Failed to download report')
    return res.blob()
  },

  // Health check
  health: () => intelRequest('/health'),
}

export const reportApi = {
  generate: (type, dateFrom = null, dateTo = null, zoneName = null, eventId = null) => {
    const payload = { type }
    if (dateFrom) payload.date_from = dateFrom
    if (dateTo) payload.date_to = dateTo
    if (zoneName) payload.zone_name = zoneName
    if (eventId) payload.event_id = eventId
    return intelRequest('/reports/generate', { method: 'POST', body: JSON.stringify(payload) })
  },

  generatePdf: async (type, dateFrom = null, dateTo = null, zoneName = null, eventId = null) => {
    const payload = { type }
    if (dateFrom) payload.date_from = dateFrom
    if (dateTo) payload.date_to = dateTo
    if (zoneName) payload.zone_name = zoneName
    if (eventId) payload.event_id = eventId
    const res = await fetch(`${INTEL_BASE}/reports/generate/pdf`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(payload),
    })
    if (!res.ok) throw new Error('Failed to generate PDF')
    return res.blob()
  },

  list: () => intelRequest('/reports/list'),

  download: async (filename) => {
    const res = await fetch(`${INTEL_BASE}/reports/download/${filename}`)
    if (!res.ok) throw new Error('Report not found')
    return res.blob()
  },

  types: () => intelRequest('/reports/types'),
}
