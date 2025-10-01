import { useEffect, useState } from 'react'
import axios from 'axios'

type Alert = { id: number; message: string; level: string; timestamp: string }
type Astronaut = { id: number; name: string }

export default function Alerts() {
  const [astronauts, setAstronauts] = useState<Astronaut[]>([])
  const [selected, setSelected] = useState<number | null>(null)
  const [alerts, setAlerts] = useState<Alert[]>([])

  useEffect(() => {
    axios.get('/api/astronauts/').then(r => { setAstronauts(r.data); if (r.data.length) setSelected(r.data[0].id) })
  }, [])

  useEffect(() => {
    if (!selected) return
    axios.get(`/api/alerts/${selected}`).then(r => setAlerts(r.data))
  }, [selected])

  return (
    <div className="grid gap-4">
      <div className="flex items-center gap-3">
        <h2 className="text-xl font-semibold">Alerts & Interventions</h2>
        <select value={selected ?? ''} onChange={e => setSelected(parseInt(e.target.value))} className="bg-space-500 px-2 py-1 rounded">
          {astronauts.map(a => <option key={a.id} value={a.id}>{a.name}</option>)}
        </select>
      </div>
      <div className="bg-space-700 rounded divide-y divide-space-500">
        {alerts.map(a => (
          <div key={a.id} className="p-3 flex items-center gap-3">
            <span className={`text-xs px-2 py-1 rounded ${a.level === 'critical' ? 'bg-red-600' : a.level === 'warning' ? 'bg-yellow-600' : 'bg-blue-600'}`}>{a.level}</span>
            <span className="flex-1">{a.message}</span>
            <span className="text-xs opacity-70">{new Date(a.timestamp).toLocaleString()}</span>
          </div>
        ))}
      </div>
    </div>
  )
}


