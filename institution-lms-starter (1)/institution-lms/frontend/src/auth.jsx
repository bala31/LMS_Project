import { createContext, useContext, useEffect, useState } from 'react';
import api from './api';
const AuthContext = createContext(null);
export function AuthProvider({ children }) {
  const [user, setUser] = useState(() => {
    try { return JSON.parse(localStorage.getItem('lms_user')); } catch { return null; }
  });
  const [loading, setLoading] = useState(Boolean(localStorage.getItem('lms_token')));
  useEffect(() => {
    if (!localStorage.getItem('lms_token')) { setLoading(false); return; }
    api.get('/auth/me').then(r => { setUser(r.data); localStorage.setItem('lms_user', JSON.stringify(r.data)); })
      .catch(() => { localStorage.removeItem('lms_token'); localStorage.removeItem('lms_user'); setUser(null); })
      .finally(() => setLoading(false));
  }, []);
  async function login(email, password) {
    const { data } = await api.post('/auth/login', { email, password });
    localStorage.setItem('lms_token', data.access_token);
    localStorage.setItem('lms_user', JSON.stringify(data.user));
    setUser(data.user);
  }
  function logout() { localStorage.removeItem('lms_token'); localStorage.removeItem('lms_user'); setUser(null); }
  return <AuthContext.Provider value={{ user, loading, login, logout }}>{children}</AuthContext.Provider>;
}
export const useAuth = () => useContext(AuthContext);
