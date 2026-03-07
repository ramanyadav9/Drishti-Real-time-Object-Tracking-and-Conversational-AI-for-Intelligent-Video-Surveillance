import { useState, useCallback, useRef, useEffect } from 'react'
import { chatApi } from '../services/chatApi'

const STORAGE_KEY = 'drishti_chat_sessions'

function loadSessions() {
  try {
    const raw = localStorage.getItem(STORAGE_KEY)
    return raw ? JSON.parse(raw) : {}
  } catch {
    return {}
  }
}

function saveSessions(sessions) {
  try {
    localStorage.setItem(STORAGE_KEY, JSON.stringify(sessions))
  } catch { /* quota exceeded - ignore */ }
}

export default function useChat() {
  const [sessions, setSessions] = useState(() => loadSessions())
  const [activeSessionId, setActiveSessionId] = useState(null)
  const [loading, setLoading] = useState(false)
  const sessionRef = useRef(null)

  // Sync activeSessionId with ref
  useEffect(() => {
    sessionRef.current = activeSessionId
  }, [activeSessionId])

  // Persist sessions to localStorage on change
  useEffect(() => {
    saveSessions(sessions)
  }, [sessions])

  const messages = activeSessionId ? (sessions[activeSessionId]?.messages || []) : []

  const updateSession = useCallback((sessionId, msgs, title = null) => {
    setSessions(prev => {
      const existing = prev[sessionId] || {}
      return {
        ...prev,
        [sessionId]: {
          ...existing,
          messages: msgs,
          title: title || existing.title || 'New Chat',
          updatedAt: Date.now(),
        },
      }
    })
  }, [])

  const send = useCallback(async (text) => {
    // Add user message immediately
    const currentId = sessionRef.current
    const currentMsgs = currentId ? (sessions[currentId]?.messages || []) : []
    const newMsgs = [...currentMsgs, { role: 'user', text }]

    if (currentId) {
      updateSession(currentId, newMsgs)
    }

    setLoading(true)
    try {
      const res = await chatApi.send(text, currentId)

      // If first message - backend returns a new session_id
      const sid = res.session_id || currentId
      if (!currentId && sid) {
        setActiveSessionId(sid)
        sessionRef.current = sid
      }

      const assistantMsg = {
        role: 'assistant',
        text: res.answer,
        sources: res.sources || [],
        model: res.model_used || '',
        timing: res.timing_ms || 0,
      }

      const finalMsgs = [...newMsgs, assistantMsg]
      // Use first user message as title
      const title = newMsgs.length === 1 ? text.slice(0, 50) : null
      updateSession(sid || currentId, finalMsgs, title)

    } catch {
      const errorMsg = {
        role: 'assistant',
        text: 'Error contacting intelligence service. Make sure it is running on port 8100.',
      }
      const sid = currentId || 'error-session'
      if (!currentId) {
        setActiveSessionId(sid)
        sessionRef.current = sid
      }
      updateSession(sid, [...newMsgs, errorMsg])
    } finally {
      setLoading(false)
    }
  }, [sessions, updateSession])

  const newChat = useCallback(() => {
    setActiveSessionId(null)
    sessionRef.current = null
  }, [])

  const switchSession = useCallback((sessionId) => {
    setActiveSessionId(sessionId)
    sessionRef.current = sessionId
  }, [])

  const deleteSession = useCallback((sessionId) => {
    setSessions(prev => {
      const next = { ...prev }
      delete next[sessionId]
      return next
    })
    if (activeSessionId === sessionId) {
      setActiveSessionId(null)
      sessionRef.current = null
    }
  }, [activeSessionId])

  // Get sorted session list (most recent first)
  const sessionList = Object.entries(sessions)
    .map(([id, data]) => ({ id, title: data.title || 'Chat', messageCount: data.messages?.length || 0, updatedAt: data.updatedAt || 0 }))
    .sort((a, b) => b.updatedAt - a.updatedAt)

  return {
    messages,
    loading,
    send,
    newChat,
    switchSession,
    deleteSession,
    activeSessionId,
    sessionList,
  }
}
