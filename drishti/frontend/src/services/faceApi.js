import { api } from './api'

export const faceApi = {
  list: () => api.get('/faces'),
  get: (faceId) => api.get(`/faces/${faceId}`),
  updateName: (faceId, name) => api.put(`/faces/${faceId}`, { name }),
  imageUrl: (faceId) => `/api/v1/faces/${faceId}/image?token=${localStorage.getItem('token')}`,
  register: async (file, name) => {
    const formData = new FormData()
    formData.append('file', file)
    formData.append('name', name)
    const token = localStorage.getItem('token')
    const res = await fetch('/api/v1/faces', {
      method: 'POST',
      headers: { Authorization: `Bearer ${token}` },
      body: formData,
    })
    const text = await res.text()
    let data
    try {
      data = JSON.parse(text)
    } catch {
      throw new Error(res.ok ? 'Unexpected response from server' : `Server error (${res.status})`)
    }
    if (!res.ok) throw new Error(data.detail || 'Registration failed')
    return data
  },
}
