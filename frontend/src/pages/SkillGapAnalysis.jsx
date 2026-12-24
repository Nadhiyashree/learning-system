import { Bar, BarChart, CartesianGrid, Cell, ResponsiveContainer, Tooltip, XAxis, YAxis } from 'recharts';
import PageHeader from '../components/PageHeader.jsx';
import ProgressBar from '../components/ProgressBar.jsx';
import { useLearning } from '../context/LearningContext.jsx';
import { roleSkills } from '../data/mockData.js';

export default function SkillGapAnalysis() {
  const { learner } = useLearning();
  const skills = roleSkills[learner.targetRole] || [];
  const data = skills.map((skill) => ({ skill, level: 100, status: learner.skills.includes(skill) ? 'Have' : 'To learn' }));
  const available = skills.filter((skill) => learner.skills.includes(skill));
  const missing = skills.filter((skill) => !learner.skills.includes(skill));
  const gap = skills.length ? Math.round((missing.length / skills.length) * 100) : 0;

  return (
    <>
      <PageHeader eyebrow="YOUR SKILLS, IN FOCUS" title="Skill gap analysis" description={`A clear view of the skills that matter for your ${learner.targetRole} goals.`} action={<span className="role-chip">✦ &nbsp;{learner.targetRole}</span>} />
      <section className="gap-overview-grid">
        <article className="panel gap-score-card"><div className="gap-score-copy"><span className="eyebrow">YOUR CURRENT GAP</span><h2>{gap}<span>%</span></h2><p>of the core skills for this role are still ahead of you.</p></div><div className="gap-ring" style={{ '--gap': `${100 - gap}%` }}><div><strong>{available.length}<span>/{skills.length}</span></strong><small>skills matched</small></div></div></article>
        <article className="panel skill-summary-card"><div className="section-heading"><div><span className="eyebrow">A GOOD PLACE TO START</span><h2>Your skill snapshot</h2></div><span className="summary-sparkle">✳</span></div><p>You already have <strong>{available.length} of {skills.length}</strong> core skills for this role. {missing.length ? `A little focus on ${missing.slice(0, 2).join(' and ')} can move you forward.` : 'You have covered every core skill in this demo role profile.'}</p><div className="snapshot-bars"><ProgressBar value={skills.length ? Math.round((available.length / skills.length) * 100) : 0} label="Skills you already have" color="green" /><ProgressBar value={gap} label="Skills to focus on" color="peach" /></div></article>
      </section>
      <section className="panel chart-panel"><div className="section-heading"><div><span className="eyebrow">ROLE REQUIREMENTS</span><h2>Skills for a {learner.targetRole}</h2></div><div className="chart-legend"><span><i className="legend-dot dot-green" />Already have</span><span><i className="legend-dot dot-peach" />To explore</span></div></div>
        <div className="skill-chart-wrap"><ResponsiveContainer width="100%" height="100%"><BarChart data={data} layout="vertical" margin={{ top: 8, right: 24, left: 18, bottom: 8 }} barSize={15}>
          <CartesianGrid horizontal={false} stroke="#edf0f5" />
          <XAxis type="number" domain={[0, 100]} hide />
          <YAxis type="category" dataKey="skill" width={130} axisLine={false} tickLine={false} tick={{ fill: '#566174', fontSize: 12 }} />
          <Tooltip formatter={(value, name, item) => [item.payload.status, 'Status']} cursor={{ fill: '#f7f8fb' }} />
          <Bar dataKey="level" radius={[0, 8, 8, 0]} background={{ fill: '#f0f2f6', radius: 8 }}><>{data.map((entry) => <Cell key={entry.skill} fill={entry.status === 'Have' ? '#55a88b' : '#f0b38b'} />)}</></Bar>
        </BarChart></ResponsiveContainer></div>
      </section>
      <section className="skill-lists-grid">
        <div className="panel skill-list-panel"><div className="section-heading"><div><span className="eyebrow">SOLID FOUNDATIONS</span><h2>Skills you have</h2></div><span className="count-badge count-badge--green">{available.length}</span></div>{available.length ? available.map((skill) => <div className="skill-list-row" key={skill}><span className="skill-status-icon skill-status-icon--have">✓</span><strong>{skill}</strong><span className="skill-list-state">In your toolkit</span></div>) : <p className="empty-note">Add existing skills in your profile to get started.</p>}</div>
        <div className="panel skill-list-panel"><div className="section-heading"><div><span className="eyebrow">ROOM TO GROW</span><h2>Skills to explore</h2></div><span className="count-badge count-badge--peach">{missing.length}</span></div>{missing.length ? missing.map((skill) => <div className="skill-list-row" key={skill}><span className="skill-status-icon skill-status-icon--missing">＋</span><strong>{skill}</strong><span className="skill-list-state">Recommended focus</span></div>) : <p className="empty-note">All core skills are currently in your toolkit.</p>}</div>
      </section>
    </>
  );
}
