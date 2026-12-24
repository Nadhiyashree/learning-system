import { useNavigate } from 'react-router-dom';
import { useLearning } from '../context/LearningContext.jsx';

export default function Navbar({ onMenuClick, menuOpen }) {
  const { learner, logout } = useLearning();
  const navigate = useNavigate();
  function signOut() {
    logout();
    navigate('/login');
  }
  return (
    <header className="topbar">
      <button className="mobile-menu" onClick={onMenuClick} aria-label="Open navigation" aria-expanded={menuOpen}>☰</button>
      <div className="breadcrumbs"><span>Workspace</span><span className="breadcrumb-divider">/</span><strong>Learning hub</strong></div>
      <div className="topbar-actions">
        <span className="topbar-greeting">Good to see you, {learner.name.split(' ')[0]}</span>
        <button className="icon-button notification-button" aria-label="Notifications">♧<i /></button>
        <button className="topbar-avatar" onClick={signOut} title="Sign out">{learner.name.split(' ').map((part) => part[0]).slice(0, 2).join('')}</button>
      </div>
    </header>
  );
}
