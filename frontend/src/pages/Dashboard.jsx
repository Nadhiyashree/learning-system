import { Link } from 'react-router-dom';
import DashboardCard from '../components/DashboardCard.jsx';
import PageHeader from '../components/PageHeader.jsx';
import ProgressBar from '../components/ProgressBar.jsx';
import CourseCard from '../components/CourseCard.jsx';
import { useLearning } from '../context/LearningContext.jsx';
import { getRoleCourses, roleSkills } from '../data/mockData.js';

export default function Dashboard() {
  const { learner, courses, activity, updateCourseStatus } = useLearning();
  const requiredSkills = roleSkills[learner.targetRole] || [];
  const missingSkills = requiredSkills.filter((skill) => !learner.skills.includes(skill));
  const roleCourses = getRoleCourses(courses, learner.targetRole);
  const completed = roleCourses.filter((course) => course.status === 'completed').length;
  const progress = roleCourses.length ? Math.round((completed / roleCourses.length) * 100) : 0;
  const recommended = roleCourses.filter((course) => course.status !== 'completed').slice(0, 2);
  const today = new Intl.DateTimeFormat('en-US', { weekday: 'long', month: 'long', day: 'numeric' }).format(new Date()).toUpperCase();

  return (
    <>
      <PageHeader eyebrow={today} title={`Good morning, ${learner.name.split(' ')[0]} ✨`} description="A little progress each day adds up to big results." action={<Link className="button button--primary" to="/report">View my report <span>↗</span></Link>} />
      <section className="welcome-banner">
        <div className="welcome-copy"><span className="banner-eyebrow">YOUR CAREER DIRECTION</span><h2>{learner.targetRole}</h2><p>You're building a thoughtful path toward your next opportunity.</p><Link to="/skill-gap" className="banner-link">Explore your skill analysis <span>→</span></Link></div>
        <div className="banner-art" aria-hidden="true"><div className="banner-sun" /><div className="banner-hill hill-back" /><div className="banner-hill hill-front" /><div className="banner-star">✦</div><div className="banner-flower">✳</div></div>
      </section>
      <section className="stat-grid" aria-label="Learning overview">
        <DashboardCard label="Skills you have" value={learner.skills.length} note="Keep building your toolkit" icon="✳" tone="blue" />
        <DashboardCard label="Skills to explore" value={missingSkills.length} note="A clear path, one skill at a time" icon="◌" tone="peach" />
        <DashboardCard label="Courses completed" value={`${completed}/${roleCourses.length}`} note="You're making steady progress" icon="✓" tone="green" />
        <DashboardCard label="Learning progress" value={`${progress}%`} note="Your effort is adding up" icon="↗" tone="lavender" />
      </section>
      <section className="dashboard-grid">
        <div className="panel progress-panel">
          <div className="section-heading"><div><span className="eyebrow">YOUR MOMENTUM</span><h2>Learning progress</h2></div><Link className="text-link" to="/progress">See details ↗</Link></div>
          <div className="progress-summary"><div className="progress-number">{progress}<span>%</span></div><div><strong>You're moving forward</strong><p>Complete a course to keep your momentum going.</p></div></div>
          <ProgressBar value={progress} label="Overall course completion" color="primary" />
          <div className="progress-legend"><span><i className="legend-dot dot-green" />{completed} completed</span><span><i className="legend-dot dot-blue" />{roleCourses.filter((course) => course.status === 'in-progress').length} in progress</span><span><i className="legend-dot dot-gray" />{roleCourses.filter((course) => course.status === 'recommended').length} to explore</span></div>
          <div className="next-step"><span className="next-step-icon">✦</span><div><strong>Your next step</strong><p>{missingSkills[0] ? `Explore ${missingSkills[0]} to strengthen your ${learner.targetRole} toolkit.` : 'Keep up the great work — your skill set is growing.'}</p></div><Link to="/courses" aria-label="Browse courses">→</Link></div>
        </div>
        <div className="panel activity-panel">
          <div className="section-heading"><div><span className="eyebrow">LITTLE WINS</span><h2>Recent activity</h2></div><span className="activity-spark">✦</span></div>
          <div className="activity-list">
            {activity.slice(0, 4).map((item, index) => <div className="activity-item" key={item.id}><span className={`activity-icon activity-icon--${index % 3}`}>{index === 0 ? '✓' : index === 1 ? '＋' : '↗'}</span><div className="activity-copy"><strong>{item.title}</strong><span>{item.detail}</span></div><time>{item.time}</time></div>)}
          </div>
          <Link className="text-link activity-link" to="/progress">View all progress <span>→</span></Link>
        </div>
      </section>
      <section className="recommended-section">
        <div className="section-heading"><div><span className="eyebrow">CURATED FOR YOUR GOALS</span><h2>Picked for your next step</h2></div><Link className="text-link" to="/courses">Browse all courses ↗</Link></div>
        <div className="course-grid">{recommended.map((course) => <CourseCard key={course.id} course={course} onStatusChange={updateCourseStatus} compact />)}</div>
      </section>
    </>
  );
}
