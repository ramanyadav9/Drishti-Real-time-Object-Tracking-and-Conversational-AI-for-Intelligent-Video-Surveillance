import { api } from './api'

export const cameraApi = {
  list: () => api.get('/cameras'),
  get: (id) => api.get(`/cameras/${id}`),
  create: (data) => api.post('/cameras', data),
  update: (id, data) => api.put(`/cameras/${id}`, data),
  delete: (id) => api.delete(`/cameras/${id}`),
  start: (id) => api.post(`/cameras/${id}/start`),
  stop: (id) => api.post(`/cameras/${id}/stop`),
  restart: (id) => api.post(`/cameras/${id}/restart`),
  streamUrl: (id) => `/api/v1/streams/${id}/mjpeg?token=${localStorage.getItem('token')}`,
  snapshotUrl: (id) => `/api/v1/streams/${id}/snapshot?token=${localStorage.getItem('token')}`,
}
