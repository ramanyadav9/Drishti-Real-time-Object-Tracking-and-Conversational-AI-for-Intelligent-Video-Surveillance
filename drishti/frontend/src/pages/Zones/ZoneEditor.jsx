import { useState, useEffect } from 'react'
import Button from '../../components/common/Button'

const defaultForm = {
  name: '',
  zone_type: 'restricted',
  threshold: 30,
  camera_id: 1,
  points: '[]',
}

export default function ZoneEditor({ zone, onSave, onCancel }) {
  const [form, setForm] = useState(defaultForm)
  const [pointsError, setPointsError] = useState('')

  useEffect(() => {
    if (zone) {
      setForm({
        name: zone.name || '',
        zone_type: zone.zone_type || 'restricted',
        threshold: zone.threshold ?? 30,
        camera_id: zone.camera_id ?? 1,
        points: JSON.stringify(zone.points || [], null, 2),
      })
    } else {
      setForm(defaultForm)
    }
    setPointsError('')
  }, [zone])

  const handleChange = (e) => {
    const { name, value } = e.target
    setForm((prev) => ({ ...prev, [name]: value }))
    if (name === 'points') setPointsError('')
  }

  const handleSubmit = (e) => {
    e.preventDefault()

    let parsedPoints
    try {
      parsedPoints = JSON.parse(form.points)
      if (!Array.isArray(parsedPoints)) {
        setPointsError('Points must be a JSON array of [x, y] coordinates.')
        return
      }
    } catch {
      setPointsError('Invalid JSON. Expected an array like [[x1,y1],[x2,y2],...]')
      return
    }

    onSave({
      name: form.name.trim(),
      zone_type: form.zone_type,
      threshold: Number(form.threshold),
      camera_id: Number(form.camera_id),
      points: parsedPoints,
    })
  }

  return (
    <form onSubmit={handleSubmit} className="space-y-4">
      {/* Name */}
      <div>
        <label className="block text-sm font-medium text-gray-300 mb-1">Zone Name</label>
        <input
          type="text"
          name="name"
          value={form.name}
          onChange={handleChange}
          required
          placeholder="e.g. Server Room Perimeter"
          className="w-full bg-gray-800 border border-gray-700 rounded-lg px-3 py-2 text-white text-sm placeholder-gray-500 focus:outline-none focus:border-drishti-500 focus:ring-1 focus:ring-drishti-500"
        />
      </div>

      {/* Zone Type */}
      <div>
        <label className="block text-sm font-medium text-gray-300 mb-1">Zone Type</label>
        <select
          name="zone_type"
          value={form.zone_type}
          onChange={handleChange}
          className="w-full bg-gray-800 border border-gray-700 rounded-lg px-3 py-2 text-white text-sm focus:outline-none focus:border-drishti-500 focus:ring-1 focus:ring-drishti-500"
        >
          <option value="restricted">Restricted</option>
          <option value="loitering">Loitering</option>
        </select>
      </div>

      {/* Threshold */}
      <div>
        <label className="block text-sm font-medium text-gray-300 mb-1">
          Threshold {form.zone_type === 'loitering' ? '(seconds)' : '(count)'}
        </label>
        <input
          type="number"
          name="threshold"
          value={form.threshold}
          onChange={handleChange}
          min={1}
          className="w-full bg-gray-800 border border-gray-700 rounded-lg px-3 py-2 text-white text-sm focus:outline-none focus:border-drishti-500 focus:ring-1 focus:ring-drishti-500"
        />
      </div>

      {/* Camera ID */}
      <div>
        <label className="block text-sm font-medium text-gray-300 mb-1">Camera ID</label>
        <input
          type="number"
          name="camera_id"
          value={form.camera_id}
          onChange={handleChange}
          min={1}
          className="w-full bg-gray-800 border border-gray-700 rounded-lg px-3 py-2 text-white text-sm focus:outline-none focus:border-drishti-500 focus:ring-1 focus:ring-drishti-500"
        />
      </div>

      {/* Points */}
      <div>
        <label className="block text-sm font-medium text-gray-300 mb-1">
          Points (JSON array of [x, y] coordinates)
        </label>
        <textarea
          name="points"
          value={form.points}
          onChange={handleChange}
          rows={4}
          placeholder='[[100, 200], [300, 200], [300, 400], [100, 400]]'
          className="w-full bg-gray-800 border border-gray-700 rounded-lg px-3 py-2 text-white text-sm font-mono placeholder-gray-500 focus:outline-none focus:border-drishti-500 focus:ring-1 focus:ring-drishti-500"
        />
        {pointsError && (
          <p className="text-red-400 text-xs mt-1">{pointsError}</p>
        )}
        <p className="text-gray-500 text-xs mt-1">
          Enter polygon vertices as a JSON array, e.g. [[x1,y1], [x2,y2], ...]
        </p>
      </div>

      {/* Actions */}
      <div className="flex items-center justify-end gap-3 pt-2">
        <Button type="button" variant="secondary" onClick={onCancel}>
          Cancel
        </Button>
        <Button type="submit">
          {zone ? 'Update Zone' : 'Create Zone'}
        </Button>
      </div>
    </form>
  )
}
