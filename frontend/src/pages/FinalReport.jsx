import { Link } from 'react-router-dom';
import PageHeader from '../components/PageHeader.jsx';
import ProgressBar from '../components/ProgressBar.jsx';
import { useLearning } from '../context/LearningContext.jsx';
import { getRoleCourses, roleSkills } from '../data/mockData.js';

export default function FinalReport() {
  const { learner, courses } = useLearning();
  const skills = roleSkills[learner.targetRole] || [];
  const roleCourses = getRoleCourses(courses, learner.targetRole);
  const missing = skills.filter((skill) => !learner.skills.includes(skill));
  const completed = roleCourses.filter((course) => course.status === 'completed');
  const progress = roleCourses.length ? Math.round((completed.length / roleCourses.length) * 100) : 0;
  return (
    <>
      <PageHeader eyebrow="A SNAPSHOT OF YOUR JOURNEY" title="Your learning report" description="A personal overview of where you are and what you’re building toward." action={<button className="button button--outline" onClick={() => window.print()}>Print report <span>↗</span></button>} />
      <section className="report-cover"><div><span className="banner-eyebrow">LEARNER PROGRESS REPORT</span><h2>{learner.name}</h2><p>{learner.targetRole} learning pathway · Generated for your personal review</p></div><div className="report-cover-mark">s<span>.</span></div></section>
      <div className="report-stat-grid"><div className="panel report-stat"><span className="eyebrow">CURRENT SKILLS</span><strong>{learner.skills.length}</strong><span>skills in your toolkit</span></div><div className="panel report-stat"><span className="eyebrow">SKILLS TO EXPLORE</span><strong>{missing.length}</strong><span>areas for your next step</span></div><div className="panel report-stat"><span className="eyebrow">COURSES COMPLETE</span><strong>{completed.length}<small>/{roleCourses.length}</small></strong><span>learning resources completed</span></div><div className="panel report-stat"><span className="eyebrow">OVERALL PROGRESS</span><strong>{progress}<small>%</small></strong><span>toward your learning goals</span></div></div>
      <div className="report-grid">
        <section className="panel report-section"><div className="section-heading"><div><span className="eyebrow">SKILL SNAPSHOT</span><h2>Your current toolkit</h2></div><Link className="text-link" to="/profile">Edit profile ↗</Link></div><div className="report-skill-tags">{learner.skills.map((skill) => <span className="report-skill report-skill--have" key={skill}>✓ &nbsp;{skill}</span>)}</div>{missing.length > 0 && <><div className="report-subheading">Skills to explore</div><div className="report-skill-tags">{missing.map((skill) => <span className="report-skill report-skill--missing" key={skill}>＋ &nbsp;{skill}</span>)}</div></>}</section>
        <section className="panel report-section"><div className="section-heading"><div><span className="eyebrow">LEARNING PATH</span><h2>Course completion</h2></div><Link className="text-link" to="/progress">Details ↗</Link></div><ProgressBar value={progress} label="Overall progress" color="primary" /><div className="report-course-list">{roleCourses.slice(0, 4).map((course) => <div className="report-course" key={course.id}><span className={`course-mini-icon mini-${course.status}`}>{course.status === 'completed' ? '✓' : '↗'}</span><div><strong>{course.title}</strong><span>{course.skill}</span></div><span className="report-course-score">{course.score !== null ? `${course.score}%` : '—'}</span></div>)}</div></section>
      </div>
      <section className="report-footer-note"><span>✦</span><div><strong>Every step counts.</strong><p>Your learning path is personal and always evolving. Revisit your profile as you grow.</p></div><Link className="button button--primary button--small" to="/courses">Continue learning →</Link></section>
    </>
  );
}
