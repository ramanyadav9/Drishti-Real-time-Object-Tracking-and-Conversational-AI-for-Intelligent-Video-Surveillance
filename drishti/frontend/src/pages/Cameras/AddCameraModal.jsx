import { useState } from 'react'
import Modal from '../../components/common/Modal'
import Button from '../../components/common/Button'
import { cameraApi } from '../../services/cameraApi'

const initialForm = {
  name: '',
  rtsp_url: '',
  location: '',
  building: '',
  block: '',
}

export default function AddCameraModal({ open, onClose, onCreated }) {
  const [form, setForm] = useState(initialForm)
  const [submitting, setSubmitting] = useState(false)
  const [error, setError] = useState(null)

  const update = (field) => (e) =>
    setForm((prev) => ({ ...prev, [field]: e.target.value }))

  const handleSubmit = async (e) => {
    e.preventDefault()
    setError(null)

    if (!form.name.trim() || !form.rtsp_url.trim()) {
      setError('Name and RTSP URL are required.')
      return
    }

    setSubmitting(true)
    try {
      await cameraApi.create({
        name: form.name.trim(),
        rtsp_url: form.rtsp_url.trim(),
        location: form.location.trim() || undefined,
        building: form.building.trim() || undefined,
        block: form.block.trim() || undefined,
      })
      setForm(initialForm)
      onCreated()
    } catch (err) {
      setError(err?.response?.data?.detail || 'Failed to add camera.')
    } finally {
      setSubmitting(false)
    }
  }

  const handleClose = () => {
    setForm(initialForm)
    setError(null)
    onClose()
  }

  const inputClass =
    'w-full bg-gray-800 border border-gray-700 rounded-lg px-3 py-2 text-sm text-white placeholder-gray-500 focus:outline-none focus:border-drishti-500 focus:ring-1 focus:ring-drishti-500 transition-colors'

  return (
    <Modal title="Add Camera" open={open} onClose={handleClose}>
      <form onSubmit={handleSubmit} className="space-y-4">
        {error && (
          <div className="bg-red-900/30 border border-red-800 rounded-lg px-3 py-2 text-sm text-red-400">
            {error}
          </div>
        )}

        {/* Name */}
        <div>
          <label className="block text-sm font-medium text-gray-300 mb-1">
            Camera Name <span className="text-red-400">*</span>
          </label>
          <input
            type="text"
            value={form.name}
            onChange={update('name')}
            placeholder="e.g. Main Entrance"
            className={inputClass}
            autoFocus
          />
        </div>

        {/* RTSP URL */}
        <div>
          <label className="block text-sm font-medium text-gray-300 mb-1">
            RTSP URL <span className="text-red-400">*</span>
          </label>
          <input
            type="text"
            value={form.rtsp_url}
            onChange={update('rtsp_url')}
            placeholder="rtsp://192.168.1.100:554/stream"
            className={inputClass}
          />
          <p className="text-xs text-gray-500 mt-1">
            Use <code className="text-gray-400 bg-gray-800 px-1 rounded">0</code> for webcam
          </p>
        </div>

        {/* Location */}
        <div>
          <label className="block text-sm font-medium text-gray-300 mb-1">
            Location
          </label>
          <input
            type="text"
            value={form.location}
            onChange={update('location')}
            placeholder="e.g. Ground Floor Lobby"
            className={inputClass}
          />
        </div>

        {/* Building + Block row */}
        <div className="grid grid-cols-2 gap-3">
          <div>
            <label className="block text-sm font-medium text-gray-300 mb-1">
              Building
            </label>
            <input
              type="text"
              value={form.building}
              onChange={update('building')}
              placeholder="e.g. Block A"
              className={inputClass}
            />
          </div>
          <div>
            <label className="block text-sm font-medium text-gray-300 mb-1">
              Block
            </label>
            <input
              type="text"
              value={form.block}
              onChange={update('block')}
              placeholder="e.g. Wing 2"
              className={inputClass}
            />
          </div>
        </div>

        {/* Buttons */}
        <div className="flex justify-end gap-3 pt-2">
          <Button type="button" variant="secondary" onClick={handleClose}>
            Cancel
          </Button>
          <Button type="submit" disabled={submitting}>
            {submitting ? 'Adding...' : 'Add Camera'}
          </Button>
        </div>
      </form>
    </Modal>
  )
}
