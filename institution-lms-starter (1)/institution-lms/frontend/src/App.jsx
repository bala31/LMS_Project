import { Link, Navigate, Route, Routes, useNavigate } from 'react-router-dom';
import { GraduationCap, LogOut, LayoutDashboard, BookOpen, Users, Layers } from 'lucide-react';
import { useAuth } from './auth';
import Login from './pages/Login';
import Register from './pages/Register';
import StudentDashboard from './pages/StudentDashboard';
import Catalog from './pages/Catalog';
import MyEnrollments from './pages/MyEnrollments';
import AdminDashboard from './pages/AdminDashboard';

function Protected({ children, role }) {
  const { user, loading } = useAuth();
  if (loading) return <div className="center">Loading your account…</div>;
  if (!user) return <Navigate to="/login" replace />;
  if (role && user.role !== role) return <Navigate to="/dashboard" replace />;
  return children;
}
function Shell({ children }) {
  const { user, logout } = useAuth();
  const navigate = useNavigate();
  return <div className="app-shell">
    <header className="topbar">
      <Link to="/" className="brand"><GraduationCap /> <span>LearnHub</span></Link>
      <nav>
        {user ? <>
          <Link to="/dashboard">Dashboard</Link>
          {user.role === 'student' ? <><Link to="/catalog">Explore classes</Link><Link to="/my-enrollments">My classes</Link></> : <Link to="/admin">Admin</Link>}
          <span className="user-label">{user.full_name}</span>
          <button className="link-button" onClick={() => { logout(); navigate('/login'); }}><LogOut size={16}/> Logout</button>
        </> : <><Link to="/login">Login</Link><Link className="nav-cta" to="/register">Register</Link></>}
      </nav>
    </header>
    <main className="main">{children}</main>
    <footer>© {new Date().getFullYear()} LearnHub Institution · Student Learning Portal</footer>
  </div>;
}
function Home() {
  const { user } = useAuth();
  return <section className="hero">
    <div className="eyebrow">YOUR LEARNING JOURNEY STARTS HERE</div>
    <h1>Learn skills that<br/><span>move you forward.</span></h1>
    <p>Explore instructor-led technology programs, choose your domain and register for a batch that fits your schedule.</p>
    <div className="hero-actions"><Link className="button primary" to={user ? '/dashboard' : '/register'}>{user ? 'Go to dashboard' : 'Get started'}</Link><Link className="button secondary" to="/login">Student login</Link></div>
    <div className="hero-stats"><div><b>5+</b><span>Learning domains</span></div><div><b>Live</b><span>Instructor-led classes</span></div><div><b>100%</b><span>Project-focused learning</span></div></div>
  </section>;
}
export default function App() {
  const { user } = useAuth();
  return <Shell><Routes>
    <Route path="/" element={<Home/>}/>
    <Route path="/login" element={user ? <Navigate to="/dashboard"/> : <Login/>}/>
    <Route path="/register" element={user ? <Navigate to="/dashboard"/> : <Register/>}/>
    <Route path="/dashboard" element={<Protected>{user?.role === 'admin' ? <AdminDashboard/> : <StudentDashboard/>}</Protected>}/>
    <Route path="/catalog" element={<Protected role="student"><Catalog/></Protected>}/>
    <Route path="/my-enrollments" element={<Protected role="student"><MyEnrollments/></Protected>}/>
    <Route path="/admin" element={<Protected role="admin"><AdminDashboard/></Protected>}/>
    <Route path="*" element={<div className="panel"><h2>Page not found</h2><Link to="/">Return home</Link></div>}/>
  </Routes></Shell>;
}
