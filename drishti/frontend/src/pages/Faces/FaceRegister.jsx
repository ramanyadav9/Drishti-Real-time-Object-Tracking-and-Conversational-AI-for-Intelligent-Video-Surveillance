import { Upload, Info } from 'lucide-react'
import Button from '../../components/common/Button'

export default function FaceRegister({ onRegister }) {
  return (
    <div className="space-y-5">
      {/* Placeholder upload area */}
      <div className="border-2 border-dashed border-gray-700 rounded-xl p-8 text-center hover:border-gray-600 transition-colors">
        <Upload className="w-10 h-10 text-gray-600 mx-auto mb-3" />
        <h3 className="text-sm font-semibold text-gray-300 mb-1">
          Upload Face Image
        </h3>
        <p className="text-xs text-gray-500 max-w-xs mx-auto">
          Drag and drop a clear photo of the person's face, or click to browse.
          Supported formats: JPG, PNG.
        </p>
      </div>

      {/* Name input placeholder */}
      <div>
        <label className="block text-sm font-medium text-gray-300 mb-1">Person Name</label>
        <input
          type="text"
          disabled
          placeholder="Enter the person's name"
          className="w-full bg-gray-800 border border-gray-700 rounded-lg px-3 py-2 text-white text-sm placeholder-gray-500 opacity-50 cursor-not-allowed"
        />
      </div>

      {/* Info notice */}
      <div className="flex items-start gap-3 bg-gray-800/50 rounded-lg p-4">
        <Info className="w-5 h-5 text-drishti-400 shrink-0 mt-0.5" />
        <div className="text-sm text-gray-400 space-y-1">
          <p className="font-medium text-gray-300">Coming Soon</p>
          <p>
            Face registration will allow you to upload a photo and associate it with a name.
            The AI pipeline will then recognize this person across all camera feeds automatically.
          </p>
        </div>
      </div>

      {/* Action */}
      <div className="flex justify-end">
        <Button disabled className="opacity-50 cursor-not-allowed">
          Register
        </Button>
      </div>
    </div>
  )
}
