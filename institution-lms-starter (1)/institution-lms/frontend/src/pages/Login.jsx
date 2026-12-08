import { useState } from 'react';
import { Link, useNavigate } from 'react-router-dom';
import { useAuth } from '../auth';
export default function Login() {
  const { login } = useAuth(); const navigate = useNavigate();
  const [form, setForm] = useState({email:'', password:''}); const [error,setError] = useState(''); const [busy,setBusy] = useState(false);
  async function submit(e) { e.preventDefault(); setError(''); setBusy(true); try { await login(form.email,form.password); navigate('/dashboard'); } catch(err) { setError(err.response?.data?.detail || 'Unable to sign in'); } finally { setBusy(false); } }
  return <div className="auth-wrap"><form className="auth-card" onSubmit={submit}><div className="eyebrow">WELCOME BACK</div><h2>Sign in to LearnHub</h2><p>Access your classes and learning dashboard.</p>
    {error && <div className="alert">{error}</div>}
    <label>Email address<input type="email" required value={form.email} onChange={e=>setForm({...form,email:e.target.value})} placeholder="you@example.com"/></label>
    <label>Password<input type="password" required value={form.password} onChange={e=>setForm({...form,password:e.target.value})} placeholder="Your password"/></label>
    <button className="button primary full" disabled={busy}>{busy?'Signing in…':'Sign in'}</button>
    <div className="form-foot">New student? <Link to="/register">Create an account</Link></div>
  </form></div>;
}
