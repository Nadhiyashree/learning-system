import { useState } from 'react';
import { Outlet } from 'react-router-dom';
import Navbar from './Navbar.jsx';
import Sidebar from './Sidebar.jsx';

export default function AppShell() {
  const [menuOpen, setMenuOpen] = useState(false);
  return (
    <div className="app-shell">
      <Sidebar open={menuOpen} onNavigate={() => setMenuOpen(false)} />
      <div className="main-column">
        <Navbar onMenuClick={() => setMenuOpen(true)} menuOpen={menuOpen} />
        <main className="page-content"><Outlet /></main>
        <footer className="app-footer"><span>© {new Date().getFullYear()} Skillpath</span><span>Made for your next chapter <b>✦</b></span></footer>
      </div>
    </div>
  );
}
