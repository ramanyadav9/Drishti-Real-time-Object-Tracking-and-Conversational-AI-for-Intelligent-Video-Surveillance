import { AlertTriangle, CheckCircle, Info, XCircle, X } from 'lucide-react'
import clsx from 'clsx'

const styles = {
  info: { bg: 'bg-blue-900/30 border-blue-700', icon: Info, iconColor: 'text-blue-400' },
  success: { bg: 'bg-green-900/30 border-green-700', icon: CheckCircle, iconColor: 'text-green-400' },
  warning: { bg: 'bg-yellow-900/30 border-yellow-700', icon: AlertTriangle, iconColor: 'text-yellow-400' },
  error: { bg: 'bg-red-900/30 border-red-700', icon: XCircle, iconColor: 'text-red-400' },
}

export default function Alert({ type = 'info', message, onClose }) {
  const s = styles[type]
  const Icon = s.icon

  return (
    <div className={clsx('flex items-center gap-3 px-4 py-3 rounded-lg border', s.bg)}>
      <Icon className={clsx('w-5 h-5 shrink-0', s.iconColor)} />
      <span className="flex-1 text-sm text-gray-200">{message}</span>
      {onClose && (
        <button onClick={onClose} className="text-gray-500 hover:text-white">
          <X className="w-4 h-4" />
        </button>
      )}
    </div>
  )
}
