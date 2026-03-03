import { useState, useEffect, useCallback } from 'react'
import { cameraApi } from '../services/cameraApi'

export default function useCamera() {
  const [cameras, setCameras] = useState([])
  const [loading, setLoading] = useState(true)

  const refresh = useCallback(async () => {
    setLoading(true)
    try {
      const data = await cameraApi.list()
      setCameras(data)
    } catch (e) {
      console.error('Failed to load cameras:', e)
    } finally {
      setLoading(false)
    }
  }, [])

  useEffect(() => { refresh() }, [refresh])

  return { cameras, loading, refresh }
}
