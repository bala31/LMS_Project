import { Link } from 'react-router-dom';
import { BookOpen, CalendarDays, Compass } from 'lucide-react';
import { useAuth } from '../auth';
export default function StudentDashboard(){
  const {user}=useAuth();
  return <><div className="page-heading"><div><div className="eyebrow">STUDENT PORTAL</div><h1>Welcome, {user?.full_name?.split(' ')[0]} 👋</h1><p>Pick a learning path and take the next step in your career.</p></div></div>
    <div className="quick-grid">
      <Link className="quick-card" to="/catalog"><Compass/><h3>Explore domains</h3><p>Discover courses and upcoming batches.</p><span>Browse classes →</span></Link>
      <Link className="quick-card" to="/my-enrollments"><BookOpen/><h3>My enrollments</h3><p>Track your registration and approval status.</p><span>View enrollments →</span></Link>
      <div className="quick-card"><CalendarDays/><h3>Class schedule</h3><p>Your approved batch schedule will appear in My enrollments.</p><span>Stay ready to learn</span></div>
    </div>
    <div className="panel"><h2>Your student profile</h2><div className="profile-grid"><div><small>Full name</small><b>{user?.full_name}</b></div><div><small>Email</small><b>{user?.email}</b></div><div><small>Account type</small><b>Student</b></div><div><small>Qualification</small><b>{user?.qualification||'Not provided'}</b></div></div></div>
  </>;
}
