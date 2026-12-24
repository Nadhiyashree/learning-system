export default function ProgressBar({ value, label, color = 'primary', showValue = true, size = 'regular' }) {
  const progress = Math.min(100, Math.max(0, Number(value) || 0));
  return (
    <div className={`progress-wrap ${size === 'small' ? 'progress-wrap--small' : ''}`}>
      {(label || showValue) && (
        <div className="progress-meta">
          {label && <span>{label}</span>}
          {showValue && <strong>{progress}%</strong>}
        </div>
      )}
      <div
        className="progress-track"
        role="progressbar"
        aria-label={label || 'Progress'}
        aria-valuenow={progress}
        aria-valuemin="0"
        aria-valuemax="100"
      >
        <span className={`progress-fill progress-fill--${color}`} style={{ width: `${progress}%` }} />
      </div>
    </div>
  );
}
