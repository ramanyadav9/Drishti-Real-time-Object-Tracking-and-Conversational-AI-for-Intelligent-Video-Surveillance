// Mock data for frontend-only testing (no backend needed)

let mockEventId = 100

export const MOCK_CAMERAS = [
  { id: 1, name: 'Main Entrance', rtsp_url: '0', location: 'Gate A', building: 'Main', block: 'A', status: 'running', model_port: 8200, is_active: true },
  { id: 2, name: 'Parking Lot', rtsp_url: 'rtsp://192.168.1.10/stream', location: 'Lot B', building: 'Main', block: 'B', status: 'stopped', model_port: null, is_active: true },
  { id: 3, name: 'Server Room', rtsp_url: 'rtsp://192.168.1.11/stream', location: 'Floor 2', building: 'Tech', block: 'C', status: 'running', model_port: 8201, is_active: true },
]

export const MOCK_ZONES = [
  { id: 1, name: 'Restricted Server Area', zone_type: 'restricted', points: [[0.1,0.1],[0.4,0.1],[0.4,0.5],[0.1,0.5]], threshold: 0, camera_id: 3 },
  { id: 2, name: 'Lobby Waiting Zone', zone_type: 'loitering', points: [[0.2,0.3],[0.8,0.3],[0.8,0.9],[0.2,0.9]], threshold: 30, camera_id: 1 },
  { id: 3, name: 'Emergency Exit', zone_type: 'restricted', points: [[0.6,0.0],[1.0,0.0],[1.0,0.4],[0.6,0.4]], threshold: 0, camera_id: 1 },
]

export const MOCK_FACES = [
  { id: 1, face_id: 'F0001', name: 'Raman', image_path: null, first_seen: '2026-02-27T08:30:00', last_seen: '2026-02-27T12:15:00', is_registered: true },
  { id: 2, face_id: 'F0002', name: 'F0002', image_path: null, first_seen: '2026-02-27T09:00:00', last_seen: '2026-02-27T11:45:00', is_registered: false },
  { id: 3, face_id: 'F0003', name: 'Security Guard', image_path: null, first_seen: '2026-02-26T07:00:00', last_seen: '2026-02-27T12:00:00', is_registered: true },
  { id: 4, face_id: 'F0004', name: 'F0004', image_path: null, first_seen: '2026-02-27T10:30:00', last_seen: '2026-02-27T10:35:00', is_registered: false },
  { id: 5, face_id: 'F0005', name: 'Admin Staff', image_path: null, first_seen: '2026-02-25T09:00:00', last_seen: '2026-02-27T11:00:00', is_registered: true },
]

const EVENT_POOL = [
  { event_type: 'detection', face_id: 'F0001', person_name: 'Raman', posture: 'Standing', severity: 2, camera_id: 1, description: 'Person detected: Raman (ID: F0001)' },
  { event_type: 'zone_entry', face_id: 'F0003', person_name: 'Security Guard', zone_name: 'Lobby Waiting Zone', zone_type: 'loitering', severity: 4, camera_id: 1, description: 'Person entered Lobby Waiting Zone' },
  { event_type: 'restricted_breach', face_id: 'F0002', person_name: 'F0002', zone_name: 'Restricted Server Area', zone_type: 'restricted', severity: 9, camera_id: 3, description: 'RESTRICTED AREA BREACH in Restricted Server Area' },
  { event_type: 'state_change', face_id: 'F0001', person_name: 'Raman', posture: 'Sitting', severity: 3, camera_id: 1, description: 'Posture changed: Standing -> Sitting' },
  { event_type: 'loitering_alert', face_id: 'F0004', person_name: 'F0004', zone_name: 'Lobby Waiting Zone', zone_type: 'loitering', severity: 5, camera_id: 1, description: 'Loitering detected in Lobby Waiting Zone for 45s', loitering_seconds: 45 },
  { event_type: 'zone_exit', face_id: 'F0003', person_name: 'Security Guard', zone_name: 'Emergency Exit', zone_type: 'restricted', severity: 3, camera_id: 1, description: 'Person left Emergency Exit' },
  { event_type: 'detection', face_id: 'F0005', person_name: 'Admin Staff', posture: 'Standing', severity: 2, camera_id: 3, description: 'Person detected: Admin Staff (ID: F0005)' },
  { event_type: 'state_change', face_id: null, person_name: 'Track_12', posture: 'Standing', severity: 3, camera_id: 2, description: 'Identity resolved: Track_12 -> F0004' },
]

function randomEvent() {
  const base = EVENT_POOL[Math.floor(Math.random() * EVENT_POOL.length)]
  return {
    ...base,
    id: ++mockEventId,
    timestamp: new Date(Date.now() - Math.random() * 3600000).toISOString(),
  }
}

export function generateMockEvents(count = 30) {
  return Array.from({ length: count }, randomEvent)
    .sort((a, b) => new Date(b.timestamp) - new Date(a.timestamp))
}

export const MOCK_SUMMARY = {
  total_events: 1247,
  today_events: 186,
  alerts: 23,
  unique_faces: 42,
  active_cameras: 2,
}

export const MOCK_HOURLY = Array.from({ length: 13 }, (_, i) => ({
  hour: `${String(i + 7).padStart(2, '0')}:00`,
  total: Math.floor(Math.random() * 40) + 5,
  detection: Math.floor(Math.random() * 25) + 3,
  zone_entry: Math.floor(Math.random() * 10),
  restricted_breach: Math.floor(Math.random() * 3),
  loitering_alert: Math.floor(Math.random() * 4),
}))

export const MOCK_CAMERA_STATS = MOCK_CAMERAS.map(c => ({
  camera_id: c.id,
  total_events: Math.floor(Math.random() * 500) + 50,
  detection: Math.floor(Math.random() * 300) + 30,
  zone_entry: Math.floor(Math.random() * 100),
  restricted_breach: Math.floor(Math.random() * 20),
}))
