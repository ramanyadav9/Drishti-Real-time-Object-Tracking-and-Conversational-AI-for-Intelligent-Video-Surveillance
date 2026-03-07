import { api } from './api'

export const analyticsApi = {
  summary: () => api.get('/analytics/summary'),
  hourly: (date) => api.get(date ? `/analytics/hourly?date=${date}` : '/analytics/hourly'),
  cameras: () => api.get('/analytics/cameras'),
}

export const reportsApi = {
  generate: (type, dateFrom = null, dateTo = null, zoneName = null, eventId = null) => {
    const payload = { type }
    if (dateFrom) payload.date_from = dateFrom
    if (dateTo) payload.date_to = dateTo
    if (zoneName) payload.zone_name = zoneName
    if (eventId) payload.event_id = eventId
    return api.post('/reports/generate', payload)
  },

  types: () => api.get('/reports/types'),
}
