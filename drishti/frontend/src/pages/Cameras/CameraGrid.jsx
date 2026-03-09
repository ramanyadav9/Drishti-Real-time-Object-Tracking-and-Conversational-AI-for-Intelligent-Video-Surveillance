import CameraCard from './CameraCard'

export default function CameraGrid({ cameras, onSelect, onAction, confirmDeleteId }) {
  return (
    <div
      className="grid gap-4"
      style={{ gridTemplateColumns: 'repeat(auto-fill, minmax(320px, 1fr))' }}
    >
      {cameras.map((camera) => (
        <CameraCard
          key={camera.id}
          camera={camera}
          onSelect={() => onSelect(camera)}
          onAction={(action) => onAction(action, camera)}
          isConfirmingDelete={confirmDeleteId === camera.id}
        />
      ))}
    </div>
  )
}
