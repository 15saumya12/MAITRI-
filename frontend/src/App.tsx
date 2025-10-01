import { Routes, Route, Link, NavLink } from 'react-router-dom'
import Dashboard from './pages/Dashboard'
import Chat from './pages/Chat'
import Alerts from './pages/Alerts'
import Admin from './pages/Admin'
import Login from './pages/Login'

export default function App() {
  return (
    <div className="min-h-screen flex flex-col">
      <header className="bg-space-700 px-6 py-3 flex items-center justify-between">
        <Link to="/" className="font-semibold tracking-wide">MAITRI</Link>
        <nav className="flex gap-4">
          <NavLink to="/dashboard" className={({isActive}) => isActive ? 'underline' : ''}>Dashboard</NavLink>
          <NavLink to="/chat" className={({isActive}) => isActive ? 'underline' : ''}>Chat</NavLink>
          <NavLink to="/alerts" className={({isActive}) => isActive ? 'underline' : ''}>Alerts</NavLink>
          <NavLink to="/admin" className={({isActive}) => isActive ? 'underline' : ''}>Admin</NavLink>
        </nav>
      </header>
      <main className="flex-1 p-6">
        <Routes>
          <Route path="/" element={<Login />} />
          <Route path="/dashboard" element={<Dashboard />} />
          <Route path="/chat" element={<Chat />} />
          <Route path="/alerts" element={<Alerts />} />
          <Route path="/admin" element={<Admin />} />
        </Routes>
      </main>
    </div>
  )
}


