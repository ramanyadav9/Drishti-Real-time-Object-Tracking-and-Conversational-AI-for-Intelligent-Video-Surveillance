import { api } from './api'

export const zoneApi = {
  list: (cameraId) => api.get(cameraId ? `/zones?camera_id=${cameraId}` : '/zones'),
  create: (data) => api.post('/zones', data),
  update: (id, data) => api.put(`/zones/${id}`, data),
  delete: (id) => api.delete(`/zones/${id}`),
}
