import { useState, useEffect, useCallback } from 'react'
import { zoneApi } from '../services/zoneApi'

export default function useZones(cameraId) {
  const [zones, setZones] = useState([])
  const [loading, setLoading] = useState(true)

  const refresh = useCallback(async () => {
    setLoading(true)
    try {
      const data = await zoneApi.list(cameraId)
      setZones(data)
    } catch (e) {
      console.error('Failed to load zones:', e)
    } finally {
      setLoading(false)
    }
  }, [cameraId])

  useEffect(() => { refresh() }, [refresh])

  return { zones, loading, refresh }
}
