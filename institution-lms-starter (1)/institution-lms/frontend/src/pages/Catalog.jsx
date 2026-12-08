import { useEffect, useState } from 'react';
import api from '../api';
export default function Catalog(){
 const [domains,setDomains]=useState([]),[courses,setCourses]=useState([]),[batches,setBatches]=useState([]),[selected,setSelected]=useState('all'),[message,setMessage]=useState(''),[error,setError]=useState('');
 async function load(){try{const [d,c,b]=await Promise.all([api.get('/domains'),api.get('/courses'),api.get('/batches')]);setDomains(d.data);setCourses(c.data);setBatches(b.data);}catch(e){setError('Could not load classes. Please refresh.');}}
 useEffect(()=>{load();},[]);
 async function enroll(id){setMessage('');setError('');try{const r=await api.post('/enrollments',{batch_id:id});setMessage(r.data.message);}catch(e){setError(e.response?.data?.detail||'Enrollment failed');}}
 const visibleCourses=courses.filter(c=>selected==='all'||String(c.domain_id)===selected);
 return <><div className="page-heading"><div><div className="eyebrow">COURSE CATALOG</div><h1>Explore learning domains</h1><p>Choose a domain, review the course and register for an available batch.</p></div></div>
 {message&&<div className="success">{message}</div>}{error&&<div className="alert">{error}</div>}
 <div className="filter-row"><button className={selected==='all'?'chip active':'chip'} onClick={()=>setSelected('all')}>All domains</button>{domains.map(d=><button key={d.id} className={selected===String(d.id)?'chip active':'chip'} onClick={()=>setSelected(String(d.id))}>{d.name}</button>)}</div>
 {visibleCourses.map(c=><section className="course-card" key={c.id}><div className="course-icon">✦</div><div className="course-info"><div className="eyebrow">{domains.find(d=>d.id===c.domain_id)?.name||'Technology'}</div><h3>{c.name}</h3><p>{c.description||'Instructor-led practical training.'}</p><small>Duration: {c.duration||'To be announced'}</small>
 <div className="batch-list">{batches.filter(b=>b.course_id===c.id).map(b=><div className="batch-row" key={b.id}><div><b>{b.batch_name}</b><small>{b.start_date} · {b.schedule} · {b.mode}</small></div><button className="button primary small" onClick={()=>enroll(b.id)}>Enroll now</button></div>)}
 {batches.every(b=>b.course_id!==c.id)&&<small className="muted">No open batches currently. Check back soon.</small>}</div></div></section>)}
 {visibleCourses.length===0&&<div className="panel">No courses found in this domain yet.</div>}
 </>;
}
