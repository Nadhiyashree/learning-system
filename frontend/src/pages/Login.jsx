import { useState } from 'react';
import { Link, useNavigate } from 'react-router-dom';
import { useLearning } from '../context/LearningContext.jsx';
import skillpathMark from '../assets/skillpath-mark.svg';

export default function Login() {
  const { login } = useLearning();
  const navigate = useNavigate();
  const [email, setEmail] = useState('alex.morgan@example.com');
  const [password, setPassword] = useState('');
  const [error, setError] = useState('');

  function submit(event) {
    event.preventDefault();
    if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email)) return setError('Enter a valid email address.');
    if (password.length < 6) return setError('Password must be at least 6 characters.');
    login(email);
    navigate('/dashboard');
  }

  return (
    <div className="auth-page">
      <section className="auth-panel">
        <Link className="brand auth-brand" to="/login"><img className="brand-mark" src={skillpathMark} alt="" /><span>skillpath<span className="brand-period">.</span></span></Link>
        <div className="auth-content">
          <span className="eyebrow">WELCOME BACK</span>
          <h1>Make room for<br />what’s next.</h1>
          <p className="auth-subtitle">Sign in to pick up where your learning journey left off.</p>
          <form onSubmit={submit} className="form-stack">
            <label>Email address<input type="email" value={email} onChange={(event) => setEmail(event.target.value)} autoComplete="email" required /></label>
            <label>Password<input type="password" value={password} onChange={(event) => setPassword(event.target.value)} autoComplete="current-password" minLength="6" required /></label>
            {error && <p className="form-error" role="alert">{error}</p>}
            <button className="button button--primary button--wide" type="submit">Sign in <span aria-hidden="true">→</span></button>
          </form>
          <p className="auth-switch">New to Skillpath? <Link to="/register">Create an account</Link></p>
          <p className="demo-note">Demo mode · Any valid email and 6+ character password works.</p>
        </div>
        <span className="auth-footnote">Learn with intention. Grow with confidence.</span>
      </section>
      <aside className="auth-visual">
        <div className="auth-visual-art">
          <div className="art-orbit orbit-one" /><div className="art-orbit orbit-two" />
          <div className="art-card art-card-main"><span className="art-card-icon">✦</span><span className="art-small">YOUR NEXT CHAPTER</span><strong>Progress<br />looks good<br />on you.</strong><div className="art-progress"><i /></div><span className="art-caption">You’re closer than you think.</span></div>
          <div className="art-card art-card-float"><span className="float-check">✓</span><div><strong>Skill unlocked</strong><small>React · 92% score</small></div></div>
          <div className="art-spark art-spark-one">✳</div><div className="art-spark art-spark-two">✦</div>
        </div>
        <div className="auth-visual-copy"><span>LEARNING, WITH A LITTLE MORE CLARITY</span><p>Your goals deserve<br />a plan that fits you.</p></div>
      </aside>
    </div>
  );
}
