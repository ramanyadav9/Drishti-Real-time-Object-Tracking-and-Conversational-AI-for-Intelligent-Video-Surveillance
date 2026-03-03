import { PenTool, Info } from 'lucide-react'
import Button from '../../components/common/Button'

export default function ZoneDrawer({ cameraId, onSave }) {
  return (
    <div className="bg-gray-900 border border-gray-800 rounded-xl overflow-hidden">
      {/* Canvas placeholder */}
      <div className="relative aspect-video bg-gray-950 flex items-center justify-center">
        <div className="text-center px-6">
          <PenTool className="w-12 h-12 text-gray-600 mx-auto mb-4" />
          <h3 className="text-lg font-semibold text-gray-300 mb-2">
            Zone Drawing Tool
          </h3>
          <p className="text-sm text-gray-500 max-w-md">
            Draw polygons on the camera feed to define detection zones.
            Click to place vertices, and close the polygon by clicking the first point.
          </p>
        </div>

        {/* Camera ID badge */}
        {cameraId && (
          <div className="absolute top-3 left-3 bg-gray-800/80 backdrop-blur-sm border border-gray-700 rounded-lg px-3 py-1.5 text-xs text-gray-300">
            Camera {cameraId}
          </div>
        )}
      </div>

      {/* Instructions */}
      <div className="p-4 border-t border-gray-800">
        <div className="flex items-start gap-3 mb-4">
          <Info className="w-5 h-5 text-drishti-400 shrink-0 mt-0.5" />
          <div className="text-sm text-gray-400 space-y-1">
            <p className="font-medium text-gray-300">How to draw a zone:</p>
            <ol className="list-decimal list-inside space-y-0.5">
              <li>Select a camera feed to overlay the drawing canvas</li>
              <li>Click on the feed to place polygon vertices</li>
              <li>Click the first point again to close the polygon</li>
              <li>Adjust points by dragging them</li>
              <li>Save the zone with a name and type</li>
            </ol>
          </div>
        </div>

        <div className="flex items-center justify-end gap-3">
          <Button
            variant="secondary"
            disabled
            className="opacity-50 cursor-not-allowed"
          >
            Clear
          </Button>
          <Button
            disabled
            className="opacity-50 cursor-not-allowed"
            onClick={() => onSave?.([])}
          >
            Save Points
          </Button>
        </div>
      </div>
    </div>
  )
}
