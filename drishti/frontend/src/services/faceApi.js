import { api } from './api'

export const faceApi = {
  list: () => api.get('/faces'),
  get: (faceId) => api.get(`/faces/${faceId}`),
  updateName: (faceId, name) => api.put(`/faces/${faceId}`, { name }),
  imageUrl: (faceId) => `/api/v1/faces/${faceId}/image?token=${localStorage.getItem('token')}`,
}
