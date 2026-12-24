import { useState } from 'react';
import { Link, useNavigate } from 'react-router-dom';
import { useLearning } from '../context/LearningContext.jsx';
import skillpathMark from '../assets/skillpath-mark.svg';

export default function Register() {
  const { register } = useLearning();
  const navigate = useNavigate();
  const [form, setForm] = useState({ name: '', email: '', password: '', confirm: '' });
  const [error, setError] = useState('');

  function update(event) {
    setForm({ ...form, [event.target.name]: event.target.value });
  }

  function submit(event) {
    event.preventDefault();
    if (form.name.trim().length < 2) return setError('Enter your name (at least 2 characters).');
    if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(form.email)) return setError('Enter a valid email address.');
    if (form.password.length < 6) return setError('Password must be at least 6 characters.');
    if (form.password !== form.confirm) return setError('Your passwords do not match.');
    register(form.name.trim(), form.email);
    navigate('/dashboard');
  }

  return (
    <div className="auth-page">
      <section className="auth-panel">
        <Link className="brand auth-brand" to="/login"><img className="brand-mark" src={skillpathMark} alt="" /><span>skillpath<span className="brand-period">.</span></span></Link>
        <div className="auth-content auth-content--register">
          <span className="eyebrow">YOUR NEXT CHAPTER STARTS HERE</span>
          <h1>Build a path<br />that’s yours.</h1>
          <p className="auth-subtitle">Create your learner profile and turn your goals into a plan.</p>
          <form onSubmit={submit} className="form-stack">
            <label>Your name<input name="name" value={form.name} onChange={update} autoComplete="name" required minLength="2" /></label>
            <label>Email address<input name="email" type="email" value={form.email} onChange={update} autoComplete="email" required /></label>
            <div className="form-row">
              <label>Password<input name="password" type="password" value={form.password} onChange={update} autoComplete="new-password" minLength="6" required /></label>
              <label>Confirm password<input name="confirm" type="password" value={form.confirm} onChange={update} autoComplete="new-password" minLength="6" required /></label>
            </div>
            {error && <p className="form-error" role="alert">{error}</p>}
            <button className="button button--primary button--wide" type="submit">Create account <span aria-hidden="true">→</span></button>
          </form>
          <p className="auth-switch">Already have an account? <Link to="/login">Sign in</Link></p>
          <p className="demo-note">Demo mode · Your account is stored in this browser only.</p>
        </div>
        <span className="auth-footnote">Learn with intention. Grow with confidence.</span>
      </section>
      <aside className="auth-visual auth-visual--register">
        <div className="register-quote"><span className="quote-mark">“</span><p>The beautiful thing about learning is that nobody can take it away from you.</p><span>— B.B. King</span></div>
        <div className="quote-decoration"><div /><div /><div /><div /><div /><div /><div /><div /><div /></div>
        <div className="auth-visual-copy"><span>A GOOD PLAN MAKES ALL THE DIFFERENCE</span><p>Start where you are.<br />Grow from there.</p></div>
      </aside>
    </div>
  );
}
