import { useState } from 'react';
import PageHeader from '../components/PageHeader.jsx';
import { useLearning } from '../context/LearningContext.jsx';
import { initialLearner, roleSkills, skillOptions } from '../data/mockData.js';

export default function LearnerProfile() {
  const { learner, courses, updateLearner } = useLearning();
  const [saved, setSaved] = useState(false);
  const completedCourses = courses.filter((course) => course.status === 'completed');
  function update(field, value) {
    updateLearner({ [field]: value });
    setSaved(true);
  }
  function toggleSkill(skill) {
    const next = learner.skills.includes(skill)
      ? learner.skills.filter((item) => item !== skill)
      : [...learner.skills, skill];
    update('skills', next);
  }

  return (
    <>
      <PageHeader eyebrow="YOUR LEARNING IDENTITY" title="Learner profile" description="Keep your details and skills up to date to get more relevant recommendations." action={saved && <span className="saved-message">✓ Changes saved</span>} />
      <div className="profile-layout">
        <section className="panel profile-form-panel">
          <div className="profile-identity"><div className="profile-avatar">{learner.name.split(' ').map((part) => part[0]).slice(0, 2).join('')}</div><div><h2>{learner.name}</h2><span>Learner profile</span></div><button className="button button--small button--outline" onClick={() => { updateLearner(initialLearner); setSaved(true); }}>Reset demo</button></div>
          <div className="form-section"><span className="eyebrow">PERSONAL DETAILS</span>
            <div className="form-grid">
              <label>Full name<input value={learner.name} onChange={(event) => update('name', event.target.value)} /></label>
              <label>Email address<input type="email" value={learner.email} onChange={(event) => update('email', event.target.value)} /></label>
              <label>Location<input value={learner.location} onChange={(event) => update('location', event.target.value)} /></label>
              <label>Target career role<select value={learner.targetRole} onChange={(event) => update('targetRole', event.target.value)}>{Object.keys(roleSkills).map((role) => <option key={role}>{role}</option>)}</select></label>
            </div>
            <label className="bio-label">A little about you<textarea rows="3" value={learner.bio} onChange={(event) => update('bio', event.target.value)} /></label>
            <p className="form-helper">Your profile updates are saved automatically in this browser.</p>
          </div>
          <div className="form-section skills-form-section"><div className="section-heading"><div><span className="eyebrow">YOUR TOOLKIT</span><h2>Skills I already have</h2></div><span className="subtle-count">{learner.skills.length} selected</span></div>
            <p className="form-helper">Select the skills you feel comfortable using today.</p>
            <div className="skill-picker">{skillOptions.map((skill) => <button key={skill} className={`skill-choice${learner.skills.includes(skill) ? ' skill-choice--selected' : ''}`} onClick={() => toggleSkill(skill)} aria-pressed={learner.skills.includes(skill)}>{learner.skills.includes(skill) ? '✓' : '+'} <span>{skill}</span></button>)}</div>
          </div>
        </section>
        <aside className="profile-side">
          <div className="panel role-card"><span className="eyebrow">YOUR NORTH STAR</span><div className="role-card-icon">✧</div><h3>{learner.targetRole}</h3><p>Your chosen role shapes the skill analysis and course ideas you see.</p><span className="role-skill-count">{(roleSkills[learner.targetRole] || []).length} core skills to explore</span></div>
          <div className="panel completed-panel"><div className="section-heading"><h3>Completed courses</h3><span className="count-badge">{completedCourses.length}</span></div>{completedCourses.length ? completedCourses.map((course) => <div className="completed-row" key={course.id}><span className="completed-check">✓</span><div><strong>{course.title}</strong><span>{course.score}% assessment</span></div></div>) : <p className="empty-note">Your completed courses will appear here.</p>}</div>
        </aside>
      </div>
    </>
  );
}
