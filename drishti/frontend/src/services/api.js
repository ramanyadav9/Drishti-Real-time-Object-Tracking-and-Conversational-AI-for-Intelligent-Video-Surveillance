import { API_BASE } from '../utils/constants'
import { getToken } from '../utils/helpers'
import {
  MOCK_CAMERAS, MOCK_ZONES, MOCK_FACES, MOCK_SUMMARY, MOCK_HOURLY,
  MOCK_CAMERA_STATS, generateMockEvents,
} from './mockData'

// Auto-detect mock mode: set to true when backend is unreachable
let useMock = null // null = not checked yet

async function checkBackend() {
  if (useMock !== null) return
  try {
    const res = await fetch(`${API_BASE}/health`, { signal: AbortSignal.timeout(2000) })
    useMock = !res.ok
  } catch {
    useMock = true
  }
  if (useMock) console.log('%c[Drishti] Mock mode active - backend unreachable', 'color: orange; font-weight: bold')
}

// Mock route handler
const mockRoutes = {
  'GET /cameras': () => MOCK_CAMERAS,
  'GET /zones': () => MOCK_ZONES,
  'GET /faces': () => MOCK_FACES,
  'GET /events': () => generateMockEvents(50),
  'GET /events/alerts': () => generateMockEvents(10).filter(e => e.severity >= 5),
  'GET /analytics/summary': () => MOCK_SUMMARY,
  'GET /analytics/hourly': () => MOCK_HOURLY,
  'GET /analytics/cameras': () => MOCK_CAMERA_STATS,
  'GET /health': () => ({ status: 'ok', service: 'mock', active_cameras: 2 }),
  'POST /cameras': (data) => ({ id: 99, name: data?.name || 'New Camera', status: 'stopped' }),
  'POST /zones': (data) => ({ id: 99, name: data?.name || 'New Zone', zone_type: data?.zone_type }),
  'POST /chat': (data) => ({ answer: `[Mock] I received your query: "${data?.message}". The intelligence service is not running.`, sources: [], model_used: 'mock', session_id: 'mock-session', timing_ms: 100 }),
  'POST /reports/generate': (data) => ({ type: data?.type || 'daily_summary', title: 'Mock Report', content: `[Mock] Report type: ${data?.type}. Intelligence service is not running — start it on port 8100 for real reports.`, model_used: 'mock', timing_ms: 50 }),
  'GET /reports/types': () => ({ types: [{ type: 'daily_summary', description: 'Daily summary' }, { type: 'incident_report', description: 'Incident report' }, { type: 'zone_report', description: 'Zone report' }] }),
}

function matchMockRoute(method, path) {
  // Exact match
  const key = `${method} ${path}`
  if (mockRoutes[key]) return mockRoutes[key]

  // Pattern match (e.g. /cameras/1/start)
  if (path.match(/^\/cameras\/\d+\/start$/)) return () => ({ success: true, status: 'running' })
  if (path.match(/^\/cameras\/\d+\/stop$/)) return () => ({ success: true, status: 'stopped' })
  if (path.match(/^\/cameras\/\d+$/)) {
    const id = parseInt(path.split('/')[2])
    return () => MOCK_CAMERAS.find(c => c.id === id) || MOCK_CAMERAS[0]
  }
  if (path.match(/^\/faces\/F\d+$/)) {
    const fid = path.split('/')[2]
    return () => MOCK_FACES.find(f => f.face_id === fid) || MOCK_FACES[0]
  }
  if (path.match(/^\/zones\?/)) return mockRoutes['GET /zones']
  if (path.match(/^\/events\?/)) return mockRoutes['GET /events']

  return null
}

async function request(path, options = {}) {
  await checkBackend()

  if (useMock) {
    const method = (options.method || 'GET').toUpperCase()
    const cleanPath = path.split('?')[0]
    const handler = matchMockRoute(method, cleanPath) || matchMockRoute(method, path)
    if (handler) {
      await new Promise(r => setTimeout(r, 200 + Math.random() * 300)) // simulate latency
      const body = options.body ? JSON.parse(options.body) : null
      return handler(body)
    }
    console.warn(`[Mock] No handler for ${method} ${path}`)
    return {}
  }

  const token = getToken()
  const headers = { ...options.headers }
  if (token) headers['Authorization'] = `Bearer ${token}`
  if (options.body && !(options.body instanceof FormData)) {
    headers['Content-Type'] = 'application/json'
  }

  const res = await fetch(`${API_BASE}${path}`, { ...options, headers })

  if (res.status === 401) {
    localStorage.removeItem('token')
    window.location.reload()
    return
  }
  if (!res.ok) {
    const err = await res.json().catch(() => ({ detail: res.statusText }))
    throw new Error(err.detail || 'Request failed')
  }
  return res.json()
}

export const api = {
  get: (path) => request(path),
  post: (path, data) => request(path, { method: 'POST', body: JSON.stringify(data) }),
  put: (path, data) => request(path, { method: 'PUT', body: JSON.stringify(data) }),
  delete: (path) => request(path, { method: 'DELETE' }),
  postForm: (path, formData) => request(path, { method: 'POST', body: formData }),
}

export async function login(username, password) {
  await checkBackend()

  if (useMock) {
    if (username === 'admin' && password === 'admin') {
      return 'mock-jwt-token-for-testing'
    }
    throw new Error('Invalid credentials')
  }

  const res = await fetch(`${API_BASE}/auth/login`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/x-www-form-urlencoded' },
    body: new URLSearchParams({ username, password }),
  })
  if (!res.ok) throw new Error('Invalid credentials')
  const data = await res.json()
  return data.access_token
}
