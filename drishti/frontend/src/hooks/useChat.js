// Phase 2 placeholder
import { useState } from 'react'
import { chatApi } from '../services/chatApi'

export default function useChat() {
  const [messages, setMessages] = useState([])
  const [loading, setLoading] = useState(false)

  const send = async (text) => {
    setMessages(prev => [...prev, { role: 'user', text }])
    setLoading(true)
    try {
      const res = await chatApi.send(text)
      setMessages(prev => [...prev, { role: 'assistant', text: res.reply }])
    } catch {
      setMessages(prev => [...prev, { role: 'assistant', text: 'Error contacting intelligence service' }])
    } finally {
      setLoading(false)
    }
  }

  return { messages, loading, send }
}
