import { useEffect, useRef, useState } from 'react'
import { getToken } from '../utils/helpers'

export default function useSSE(url) {
  const [events, setEvents] = useState([])
  const [connected, setConnected] = useState(false)
  const esRef = useRef(null)

  useEffect(() => {
    const token = getToken()
    const fullUrl = `${url}${url.includes('?') ? '&' : '?'}token=${token}`
    const es = new EventSource(fullUrl)
    esRef.current = es

    es.onopen = () => setConnected(true)
    es.onmessage = (e) => {
      try {
        const data = JSON.parse(e.data)
        if (data.type === 'heartbeat') return
        setEvents(prev => [data, ...prev].slice(0, 200))
      } catch {}
    }
    es.onerror = () => setConnected(false)

    return () => es.close()
  }, [url])

  return { events, connected, clear: () => setEvents([]) }
}
