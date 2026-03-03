import { api } from './api'

export const eventApi = {
  list: (params = {}) => {
    const q = new URLSearchParams()
    if (params.event_type) q.set('event_type', params.event_type)
    if (params.camera_id) q.set('camera_id', params.camera_id)
    if (params.severity_min) q.set('severity_min', params.severity_min)
    if (params.limit) q.set('limit', params.limit)
    if (params.offset) q.set('offset', params.offset)
    const qs = q.toString()
    return api.get(`/events${qs ? '?' + qs : ''}`)
  },
  alerts: (limit = 30) => api.get(`/events/alerts?limit=${limit}`),
}
