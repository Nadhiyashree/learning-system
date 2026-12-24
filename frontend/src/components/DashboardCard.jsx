export default function DashboardCard({ label, value, note, icon, tone = 'blue' }) {
  return (
    <article className="stat-card">
      <div className={`stat-icon stat-icon--${tone}`} aria-hidden="true">{icon}</div>
      <p className="stat-label">{label}</p>
      <div className="stat-value">{value}</div>
      <p className="stat-note">{note}</p>
    </article>
  );
}
