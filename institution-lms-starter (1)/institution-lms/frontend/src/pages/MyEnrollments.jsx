import { useEffect,useState } from 'react';
import api from '../api';
export default function MyEnrollments(){
 const [items,setItems]=useState([]),[error,setError]=useState('');
 useEffect(()=>{api.get('/enrollments/my').then(r=>setItems(r.data)).catch(()=>setError('Unable to load your enrollments'));},[]);
 return <><div className="page-heading"><div><div className="eyebrow">YOUR LEARNING</div><h1>My enrollments</h1><p>See your registration status and batch details.</p></div></div>
 {error&&<div className="alert">{error}</div>}
 {items.length===0&&!error?<div className="panel empty"><h3>No enrollments yet</h3><p>Explore the catalog and register for your first class.</p></div>:<div className="panel table-wrap"><table><thead><tr><th>Course</th><th>Batch</th><th>Registered on</th><th>Status</th></tr></thead><tbody>{items.map(x=><tr key={x.id}><td>{x.course_name}</td><td>{x.batch_name}</td><td>{new Date(x.enrolled_at).toLocaleDateString()}</td><td><span className={'status '+x.status}>{x.status}</span></td></tr>)}</tbody></table></div>}
 </>;
}
