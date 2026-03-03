import FaceCard from './FaceCard'

export default function FaceGallery({ faces, onSelect }) {
  return (
    <div className="grid grid-cols-2 sm:grid-cols-3 md:grid-cols-4 lg:grid-cols-5 xl:grid-cols-6 gap-4">
      {faces.map((face) => (
        <FaceCard
          key={face.face_id}
          face={face}
          onClick={() => onSelect(face)}
        />
      ))}
    </div>
  )
}
