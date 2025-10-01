import { useState } from 'react'
import axios from 'axios'
import { useNavigate } from 'react-router-dom'

export default function Login() {
  const [email, setEmail] = useState('astro@example.com')
  const [password, setPassword] = useState('password')
  const [mode, setMode] = useState<'login' | 'register'>('login')
  const navigate = useNavigate()

  async function submit() {
    if (mode === 'register') await axios.post('/api/auth/register', { email, password })
    await axios.post('/api/auth/login', { email, password })
    navigate('/dashboard')
  }

  return (
    <div className="max-w-md mx-auto bg-space-700 p-6 rounded grid gap-3">
      <h2 className="text-xl font-semibold">Login / Register</h2>
      <input className="bg-space-500 px-3 py-2 rounded" value={email} onChange={e => setEmail(e.target.value)} placeholder="Email" />
      <input className="bg-space-500 px-3 py-2 rounded" value={password} onChange={e => setPassword(e.target.value)} placeholder="Password" type="password" />
      <div className="flex gap-2 items-center">
        <label className="flex gap-1 items-center text-sm"><input type="radio" checked={mode==='login'} onChange={() => setMode('login')} /> Login</label>
        <label className="flex gap-1 items-center text-sm"><input type="radio" checked={mode==='register'} onChange={() => setMode('register')} /> Register</label>
      </div>
      <button className="bg-blue-600 px-4 py-2 rounded" onClick={submit}>{mode === 'login' ? 'Login' : 'Register'}</button>
    </div>
  )
}


