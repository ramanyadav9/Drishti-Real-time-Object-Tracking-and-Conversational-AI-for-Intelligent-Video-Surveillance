import { api } from './api'

export const analyticsApi = {
  summary: () => api.get('/analytics/summary'),
  hourly: (date) => api.get(date ? `/analytics/hourly?date=${date}` : '/analytics/hourly'),
  cameras: () => api.get('/analytics/cameras'),
}
