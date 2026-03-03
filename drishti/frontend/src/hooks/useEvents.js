import { useState, useEffect, useCallback } from 'react'
import { eventApi } from '../services/eventApi'

export default function useEvents(params = {}) {
  const [events, setEvents] = useState([])
  const [loading, setLoading] = useState(true)

  const refresh = useCallback(async () => {
    setLoading(true)
    try {
      const data = await eventApi.list(params)
      setEvents(data)
    } catch (e) {
      console.error('Failed to load events:', e)
    } finally {
      setLoading(false)
    }
  }, [JSON.stringify(params)])

  useEffect(() => { refresh() }, [refresh])

  return { events, loading, refresh }
}
