import clsx from 'clsx'

const variants = {
  primary: 'bg-drishti-600 hover:bg-drishti-700 text-white',
  danger: 'bg-red-600 hover:bg-red-700 text-white',
  secondary: 'bg-gray-700 hover:bg-gray-600 text-gray-200',
  ghost: 'bg-transparent hover:bg-gray-800 text-gray-300',
}

export default function Button({ children, variant = 'primary', className, disabled, ...props }) {
  return (
    <button
      className={clsx(
        'px-4 py-2 rounded-lg text-sm font-medium transition-colors disabled:opacity-50 disabled:cursor-not-allowed',
        variants[variant],
        className
      )}
      disabled={disabled}
      {...props}
    >
      {children}
    </button>
  )
}
