import { useState, useEffect } from 'react'
import { ScanFace } from 'lucide-react'
import { faceApi } from '../../services/faceApi'
import Loading from '../../components/common/Loading'
import Modal from '../../components/common/Modal'
import FaceGallery from './FaceGallery'
import FaceDetail from './FaceDetail'
import FaceRegister from './FaceRegister'
import Button from '../../components/common/Button'

export default function Faces() {
  const [faces, setFaces] = useState([])
  const [loading, setLoading] = useState(true)
  const [selectedFace, setSelectedFace] = useState(null)
  const [detailOpen, setDetailOpen] = useState(false)
  const [registerOpen, setRegisterOpen] = useState(false)

  const fetchFaces = async () => {
    setLoading(true)
    try {
      const data = await faceApi.list()
      setFaces(data)
    } catch (e) {
      console.error('Failed to load faces:', e)
    } finally {
      setLoading(false)
    }
  }

  useEffect(() => {
    fetchFaces()
  }, [])

  const handleSelect = (face) => {
    setSelectedFace(face)
    setDetailOpen(true)
  }

  const handleUpdate = async (faceId, name) => {
    try {
      await faceApi.updateName(faceId, name)
      setDetailOpen(false)
      setSelectedFace(null)
      fetchFaces()
    } catch (e) {
      console.error('Failed to update face:', e)
    }
  }

  const handleRegister = () => {
    setRegisterOpen(false)
    fetchFaces()
  }

  return (
    <div className="space-y-6">
      {/* Header */}
      <div className="flex items-center justify-between">
        <div className="flex items-center gap-3">
          <ScanFace className="w-7 h-7 text-drishti-400" />
          <div>
            <h1 className="text-2xl font-bold text-white">Faces</h1>
            <p className="text-sm text-gray-400">
              Recognized faces from camera feeds and face registration
            </p>
          </div>
        </div>
        <Button onClick={() => setRegisterOpen(true)}>
          <span className="flex items-center gap-2">
            <ScanFace className="w-4 h-4" />
            Register Face
          </span>
        </Button>
      </div>

      {/* Content */}
      {loading ? (
        <Loading text="Loading faces..." />
      ) : faces.length === 0 ? (
        <div className="flex flex-col items-center justify-center py-20 text-center">
          <ScanFace className="w-16 h-16 text-gray-600 mb-4" />
          <h3 className="text-lg font-medium text-gray-300">No faces detected yet</h3>
          <p className="text-sm text-gray-500 mt-1 max-w-md">
            Faces will appear here as they are detected by the AI pipeline from active camera feeds.
          </p>
        </div>
      ) : (
        <FaceGallery faces={faces} onSelect={handleSelect} />
      )}

      {/* Face Detail Modal */}
      <Modal
        title="Face Details"
        open={detailOpen}
        onClose={() => { setDetailOpen(false); setSelectedFace(null) }}
      >
        {selectedFace && (
          <FaceDetail face={selectedFace} onUpdate={handleUpdate} />
        )}
      </Modal>

      {/* Register Face Modal */}
      <Modal
        title="Register New Face"
        open={registerOpen}
        onClose={() => setRegisterOpen(false)}
      >
        <FaceRegister onRegister={handleRegister} />
      </Modal>
    </div>
  )
}
