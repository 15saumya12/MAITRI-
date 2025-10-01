import { useEffect, useState } from 'react'
import axios from 'axios'

type Astronaut = { id: number; name: string; call_sign?: string; mission?: string }

export default function Admin() {
  const [astronauts, setAstronauts] = useState<Astronaut[]>([])
  const [form, setForm] = useState({ name: '', call_sign: '', mission: '' })

  function refresh() { axios.get('/api/astronauts/').then(r => setAstronauts(r.data)) }

  useEffect(() => { refresh() }, [])

  async function add() {
    if (!form.name.trim()) return
    await axios.post('/api/astronauts/', form)
    setForm({ name: '', call_sign: '', mission: '' })
    refresh()
  }

  return (
    <div className="grid gap-4">
      <h2 className="text-xl font-semibold">Team/Admin Panel</h2>
      <div className="bg-space-700 p-4 rounded grid gap-3 max-w-xl">
        <div className="grid grid-cols-3 gap-2">
          <input placeholder="Name" className="bg-space-500 px-2 py-1 rounded" value={form.name} onChange={e => setForm({ ...form, name: e.target.value })} />
          <input placeholder="Call Sign" className="bg-space-500 px-2 py-1 rounded" value={form.call_sign} onChange={e => setForm({ ...form, call_sign: e.target.value })} />
          <input placeholder="Mission" className="bg-space-500 px-2 py-1 rounded" value={form.mission} onChange={e => setForm({ ...form, mission: e.target.value })} />
        </div>
        <button className="bg-blue-600 px-3 py-1 rounded w-max" onClick={add}>Add Astronaut</button>
      </div>
      <div className="bg-space-700 rounded divide-y divide-space-500">
        {astronauts.map(a => (
          <div key={a.id} className="p-3">
            <div className="font-medium">{a.name} {a.call_sign ? `(${a.call_sign})` : ''}</div>
            <div className="text-sm opacity-75">Mission: {a.mission ?? '-'}</div>
          </div>
        ))}
      </div>
    </div>
  )
}


