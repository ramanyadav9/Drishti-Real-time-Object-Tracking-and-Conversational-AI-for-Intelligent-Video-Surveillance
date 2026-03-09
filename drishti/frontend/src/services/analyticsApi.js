import { api } from './api'
import { reportApi } from './chatApi'

export const analyticsApi = {
  summary: () => api.get('/analytics/summary'),
  hourly: (date) => api.get(date ? `/analytics/hourly?date=${date}` : '/analytics/hourly'),
  cameras: () => api.get('/analytics/cameras'),
}

// Re-export reportApi as reportsApi for backward compatibility
export const reportsApi = {
  generate: reportApi.generate,
  generatePdf: reportApi.generatePdf,
  list: reportApi.list,
  download: reportApi.download,
  types: reportApi.types,
}
