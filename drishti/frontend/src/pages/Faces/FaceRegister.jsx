import { useState, useRef } from 'react'
import { Upload, X, User, Info, CheckCircle, AlertCircle } from 'lucide-react'
import Button from '../../components/common/Button'
import { faceApi } from '../../services/faceApi'

export default function FaceRegister({ onRegister }) {
  const [file, setFile] = useState(null)
  const [preview, setPreview] = useState(null)
  const [name, setName] = useState('')
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState(null)
  const [success, setSuccess] = useState(null)
  const fileInputRef = useRef(null)

  const handleFile = (f) => {
    if (!f) return
    if (!f.type.startsWith('image/')) {
      setError('Please upload an image file (JPG, PNG)')
      return
    }
    if (f.size > 5 * 1024 * 1024) {
      setError('Image must be under 5MB')
      return
    }
    setError(null)
    setFile(f)
    setPreview(URL.createObjectURL(f))
  }

  const handleDrop = (e) => {
    e.preventDefault()
    handleFile(e.dataTransfer.files[0])
  }

  const clearFile = () => {
    setFile(null)
    setPreview(null)
    if (fileInputRef.current) fileInputRef.current.value = ''
  }

  const handleSubmit = async () => {
    if (!file || !name.trim()) return
    setLoading(true)
    setError(null)
    try {
      const result = await faceApi.register(file, name.trim())
      setSuccess(`Registered ${name.trim()} as ${result.face_id}`)
      setTimeout(() => {
        onRegister?.()
      }, 1500)
    } catch (err) {
      setError(err.message || 'Registration failed')
    } finally {
      setLoading(false)
    }
  }

  return (
    <div className="space-y-5">
      {/* Error banner */}
      {error && (
        <div className="flex items-center gap-2 bg-red-500/10 border border-red-500/30 rounded-lg px-4 py-3 text-red-400 text-sm">
          <AlertCircle className="w-4 h-4 shrink-0" />
          {error}
        </div>
      )}

      {/* Success banner */}
      {success && (
        <div className="flex items-center gap-2 bg-green-500/10 border border-green-500/30 rounded-lg px-4 py-3 text-green-400 text-sm">
          <CheckCircle className="w-4 h-4 shrink-0" />
          {success}
        </div>
      )}

      {/* Upload area */}
      {!preview ? (
        <div
          onDrop={handleDrop}
          onDragOver={(e) => e.preventDefault()}
          onClick={() => fileInputRef.current?.click()}
          className="border-2 border-dashed border-gray-700 rounded-xl p-8 text-center hover:border-drishti-500 transition-colors cursor-pointer"
        >
          <Upload className="w-10 h-10 text-gray-500 mx-auto mb-3" />
          <h3 className="text-sm font-semibold text-gray-300 mb-1">Upload Face Image</h3>
          <p className="text-xs text-gray-500 max-w-xs mx-auto">
            Drag and drop a clear photo of the person's face, or click to browse. JPG, PNG up to 5MB.
          </p>
          <input
            ref={fileInputRef}
            type="file"
            accept="image/*"
            className="hidden"
            onChange={(e) => handleFile(e.target.files[0])}
          />
        </div>
      ) : (
        <div className="relative inline-block">
          <img
            src={preview}
            alt="Preview"
            className="w-full max-h-64 object-contain rounded-xl border border-gray-700"
          />
          <button
            onClick={clearFile}
            className="absolute top-2 right-2 bg-gray-900/80 rounded-full p-1 hover:bg-red-600 transition-colors"
          >
            <X className="w-4 h-4 text-white" />
          </button>
        </div>
      )}

      {/* Name input */}
      <div>
        <label className="block text-sm font-medium text-gray-300 mb-1">Person Name</label>
        <div className="relative">
          <User className="absolute left-3 top-1/2 -translate-y-1/2 w-4 h-4 text-gray-500" />
          <input
            type="text"
            value={name}
            onChange={(e) => setName(e.target.value)}
            placeholder="Enter the person's name"
            className="w-full bg-gray-800 border border-gray-700 rounded-lg pl-9 pr-3 py-2 text-white text-sm placeholder-gray-500 focus:border-drishti-500 focus:outline-none"
          />
        </div>
      </div>

      {/* Tips */}
      <div className="flex items-start gap-3 bg-gray-800/50 rounded-lg p-4">
        <Info className="w-5 h-5 text-drishti-400 shrink-0 mt-0.5" />
        <div className="text-sm text-gray-400 space-y-1">
          <p className="font-medium text-gray-300">Tips for best results</p>
          <ul className="list-disc list-inside space-y-0.5 text-xs">
            <li>Use a clear, front-facing photo with good lighting</li>
            <li>Ensure the face is clearly visible and not obscured</li>
            <li>Avoid group photos - one person per image</li>
          </ul>
        </div>
      </div>

      {/* Submit */}
      <div className="flex justify-end">
        <Button
          onClick={handleSubmit}
          disabled={!file || !name.trim() || loading}
          className={!file || !name.trim() || loading ? 'opacity-50 cursor-not-allowed' : ''}
        >
          {loading ? 'Registering...' : 'Register'}
        </Button>
      </div>
    </div>
  )
}
