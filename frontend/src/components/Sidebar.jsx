import { NavLink } from 'react-router-dom';
import { useLearning } from '../context/LearningContext.jsx';
import { getRoleCourses } from '../data/mockData.js';
import skillpathMark from '../assets/skillpath-mark.svg';

const links = [
  { to: '/dashboard', label: 'Overview', icon: '⌂' },
  { to: '/profile', label: 'My profile', icon: '◉' },
  { to: '/skill-gap', label: 'Skill analysis', icon: '▥' },
  { to: '/courses', label: 'Courses', icon: '▤' },
  { to: '/progress', label: 'My progress', icon: '↗' },
  { to: '/report', label: 'Final report', icon: '▧' },
];

export default function Sidebar({ open, onNavigate }) {
  const { learner, courses } = useLearning();
  const recommendationsCount = getRoleCourses(courses, learner.targetRole).filter((course) => course.status === 'recommended').length;
  return (
    <>
      {open && <button className="sidebar-backdrop" aria-label="Close navigation" onClick={onNavigate} />}
      <aside className={`sidebar ${open ? 'sidebar--open' : ''}`}>
        <NavLink className="brand" to="/dashboard" onClick={onNavigate}>
          <img className="brand-mark" src={skillpathMark} alt="" />
          <span>skillpath<span className="brand-period">.</span></span>
        </NavLink>
        <div className="sidebar-label">WORKSPACE</div>
        <nav className="side-nav" aria-label="Main navigation">
          {links.map(({ to, label, icon }) => (
            <NavLink key={to} to={to} onClick={onNavigate} className={({ isActive }) => `side-link${isActive ? ' side-link--active' : ''}`}>
              <span className="side-link-icon" aria-hidden="true">{icon}</span>
              <span>{label}</span>
              {to === '/courses' && <span className="nav-count">{recommendationsCount}</span>}
            </NavLink>
          ))}
        </nav>
        <div className="sidebar-spacer" />
        <div className="sidebar-tip">
          <span className="tip-sparkle">✦</span>
          <strong>Small steps add up.</strong>
          <p>Keep learning — you’re building momentum.</p>
          <div className="tip-dots"><i /><i /><i /><i /><i /></div>
        </div>
        <div className="sidebar-profile">
          <div className="avatar">{learner.name.split(' ').map((part) => part[0]).slice(0, 2).join('')}</div>
          <div className="sidebar-profile-text"><strong>{learner.name}</strong><span>Learner account</span></div>
          <span className="profile-menu-dot" aria-hidden="true">···</span>
        </div>
      </aside>
    </>
  );
}
