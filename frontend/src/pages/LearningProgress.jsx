import { Cell, Pie, PieChart, ResponsiveContainer, Tooltip } from 'recharts';
import PageHeader from '../components/PageHeader.jsx';
import ProgressBar from '../components/ProgressBar.jsx';
import { useLearning } from '../context/LearningContext.jsx';
import { courseStatusLabels, getRoleCourses } from '../data/mockData.js';

const colors = { completed: '#56a98b', 'in-progress': '#6e85d8', recommended: '#e8b28f' };

export default function LearningProgress() {
  const { learner, courses, updateCourseStatus } = useLearning();
  const roleCourses = getRoleCourses(courses, learner.targetRole);
  const completed = roleCourses.filter((course) => course.status === 'completed').length;
  const active = roleCourses.filter((course) => course.status === 'in-progress').length;
  const pending = roleCourses.filter((course) => course.status === 'recommended').length;
  const percentage = roleCourses.length ? Math.round((completed / roleCourses.length) * 100) : 0;
  const chartData = [
    { name: 'Completed', value: completed, status: 'completed' },
    { name: 'In progress', value: active, status: 'in-progress' },
    { name: 'To explore', value: pending, status: 'recommended' },
  ].filter((item) => item.value > 0);

  return (
    <>
      <PageHeader eyebrow="YOUR EFFORT, ADDING UP" title="Learning progress" description="See what you’ve accomplished and choose what to focus on next." action={<span className="role-chip">{learner.targetRole}</span>} />
      <section className="progress-top-grid">
        <article className="panel completion-card"><div><span className="eyebrow">OVERALL COMPLETION</span><div className="completion-value">{percentage}<span>%</span></div><p>of your recommended learning is complete.</p></div><ProgressBar value={percentage} label="Learning path" color="primary" /><div className="completion-foot"><span>Keep going — consistency matters more than speed.</span><span>✦</span></div></article>
        <article className="panel progress-chart-card"><div className="section-heading"><div><span className="eyebrow">COURSE BREAKDOWN</span><h2>Your learning mix</h2></div></div><div className="donut-layout"><div className="donut-chart"><ResponsiveContainer width="100%" height="100%"><PieChart><Pie data={chartData} dataKey="value" nameKey="name" innerRadius="68%" outerRadius="92%" paddingAngle={5} stroke="none">{chartData.map((item) => <Cell key={item.name} fill={colors[item.status]} />)}</Pie><Tooltip /></PieChart></ResponsiveContainer><div className="donut-center"><strong>{courses.length}</strong><span>courses</span></div></div><div className="donut-legend">{chartData.map((item) => <div key={item.name}><i style={{ backgroundColor: colors[item.status] }} /><span>{item.name}</span><strong>{item.value}</strong></div>)}</div></div></article>
      </section>
      <section className="panel course-progress-panel"><div className="section-heading"><div><span className="eyebrow">YOUR COURSEWORK</span><h2>Course progress</h2></div><span className="subtle-count">{roleCourses.length} courses</span></div>
        <div className="progress-table-head"><span>COURSE</span><span>STATUS</span><span>ASSESSMENT</span><span>NEXT STEP</span></div>
        {roleCourses.map((course) => <div className="progress-course-row" key={course.id}><div className="progress-course-title"><span className={`course-mini-icon mini-${course.status}`}>{course.status === 'completed' ? '✓' : course.status === 'in-progress' ? '↗' : '✦'}</span><div><strong>{course.title}</strong><span>{course.skill} · {course.duration}</span></div></div><div><span className={`status-pill status-pill--${course.status}`}>{courseStatusLabels[course.status]}</span></div><div className="assessment-score">{course.score !== null ? `${course.score}%` : '—'}</div><div>{course.status !== 'completed' ? <button className="table-action" onClick={() => updateCourseStatus(course.id, course.status === 'in-progress' ? 'completed' : 'in-progress')}>{course.status === 'in-progress' ? 'Mark complete' : 'Start course'} <span>→</span></button> : <span className="completed-label">Nicely done!</span>}</div></div>)}
      </section>
    </>
  );
}
