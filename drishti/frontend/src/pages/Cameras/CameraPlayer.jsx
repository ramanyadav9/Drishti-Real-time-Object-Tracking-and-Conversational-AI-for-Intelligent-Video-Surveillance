import { cameraApi } from '../../services/cameraApi'

export default function CameraPlayer({ cameraId }) {
  return (
    <div className="relative w-full h-full bg-gray-950 rounded-xl overflow-hidden border border-gray-800">
      <img
        src={cameraApi.streamUrl(cameraId)}
        alt="Camera feed"
        className="w-full h-full object-contain"
      />
    </div>
  )
}
