import { api } from './api'

export const chatApi = {
  send: async (message, sessionId = null, modelPreference = null) => {
    const payload = { message }
    if (sessionId) payload.session_id = sessionId
    if (modelPreference) payload.model_preference = modelPreference
    return api.post('/chat', payload)
  },

  getSession: (sessionId) => api.get(`/chat/sessions/${sessionId}`),

  listSessions: () => api.get('/chat/sessions'),
}
