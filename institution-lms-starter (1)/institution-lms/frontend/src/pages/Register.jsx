import { useState } from 'react';
import { Link, useNavigate } from 'react-router-dom';
import api from '../api';
export default function Register() {
  const navigate=useNavigate();
  const [form,setForm]=useState({full_name:'',email:'',password:'',phone:'',qualification:'',college_name:'',graduation_year:''});
  const [error,setError]=useState(''); const [busy,setBusy]=useState(false);
  function change(e){setForm({...form,[e.target.name]:e.target.value});}
  async function submit(e){e.preventDefault();setError('');setBusy(true);try{await api.post('/auth/register',{...form,graduation_year:form.graduation_year?Number(form.graduation_year):null});navigate('/login',{state:{registered:true}});}catch(err){setError(err.response?.data?.detail||'Registration failed');}finally{setBusy(false);}}
  return <div className="auth-wrap"><form className="auth-card wide" onSubmit={submit}><div className="eyebrow">JOIN OUR INSTITUTION</div><h2>Create your student account</h2><p>Enter your details to explore available training programs.</p>
    {error&&<div className="alert">{typeof error==='string'?error:JSON.stringify(error)}</div>}
    <div className="form-grid">
      <label>Full name *<input name="full_name" required value={form.full_name} onChange={change}/></label>
      <label>Email address *<input name="email" type="email" required value={form.email} onChange={change}/></label>
      <label>Password *<input name="password" type="password" minLength="8" required value={form.password} onChange={change} placeholder="At least 8 characters"/></label>
      <label>Mobile number<input name="phone" value={form.phone} onChange={change}/></label>
      <label>Qualification<input name="qualification" value={form.qualification} onChange={change} placeholder="B.Tech, B.Sc…"/></label>
      <label>College name<input name="college_name" value={form.college_name} onChange={change}/></label>
      <label>Graduation year<input name="graduation_year" type="number" min="1950" max="2100" value={form.graduation_year} onChange={change}/></label>
    </div>
    <button className="button primary full" disabled={busy}>{busy?'Creating account…':'Create account'}</button>
    <div className="form-foot">Already registered? <Link to="/login">Sign in</Link></div>
  </form></div>;
}
