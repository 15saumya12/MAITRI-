import { useEffect, useState } from 'react'
import axios from 'axios'
import { LineChart, Line, XAxis, YAxis, Tooltip, ResponsiveContainer, CartesianGrid } from 'recharts'

type Astronaut = { id: number; name: string; call_sign?: string }
type Vital = { id: number; timestamp: string; heart_rate?: number; sleep_hours?: number; stress_level?: number }

export default function Dashboard() {
  const [astronauts, setAstronauts] = useState<Astronaut[]>([])
  const [selected, setSelected] = useState<number | null>(null)
  const [vitals, setVitals] = useState<Vital[]>([])
  const [predict, setPredict] = useState<any>(null)

  useEffect(() => {
    axios.get('/api/astronauts/').then(r => {
      setAstronauts(r.data)
      if (r.data.length) setSelected(r.data[0].id)
    })
  }, [])

  useEffect(() => {
    if (!selected) return
    axios.get(`/api/vitals/${selected}`).then(r => setVitals(r.data.reverse()))
    axios.get(`/api/ai/predict/${selected}`).then(r => setPredict(r.data))
  }, [selected])

  return (
    <div className="grid gap-6">
      <div className="flex gap-4 items-center">
        <h2 className="text-xl font-semibold">Astronaut Dashboard</h2>
        <select value={selected ?? ''} onChange={e => setSelected(parseInt(e.target.value))} className="bg-space-500 px-2 py-1 rounded">
          {astronauts.map(a => (
            <option key={a.id} value={a.id}>{a.name} {a.call_sign ? `(${a.call_sign})` : ''}</option>
          ))}
        </select>
        {predict && (
          <div className="ml-auto bg-space-700 px-3 py-2 rounded">Risk: {predict.risk} | Fatigue: {predict.fatigue_risk} | Stress: {predict.stress_risk}</div>
        )}
      </div>

      <div className="grid md:grid-cols-2 gap-6">
        <div className="bg-space-700 p-4 rounded">
          <h3 className="font-medium mb-2">Heart Rate</h3>
          <Chart data={vitals} dataKey="heart_rate" color="#60a5fa" />
        </div>
        <div className="bg-space-700 p-4 rounded">
          <h3 className="font-medium mb-2">Sleep Hours</h3>
          <Chart data={vitals} dataKey="sleep_hours" color="#34d399" />
        </div>
        <div className="bg-space-700 p-4 rounded md:col-span-2">
          <h3 className="font-medium mb-2">Stress Level</h3>
          <Chart data={vitals} dataKey="stress_level" color="#f59e0b" />
        </div>
      </div>
    </div>
  )
}

function Chart({ data, dataKey, color }: { data: any[]; dataKey: string; color: string }) {
  return (
    <div style={{ width: '100%', height: 260 }}>
      <ResponsiveContainer>
        <LineChart data={data}>
          <CartesianGrid stroke="#2b3554" />
          <XAxis dataKey="timestamp" tick={false} />
          <YAxis />
          <Tooltip contentStyle={{ background: '#111936', border: '1px solid #2b3554' }} />
          <Line type="monotone" dataKey={dataKey} stroke={color} dot={false} />
        </LineChart>
      </ResponsiveContainer>
    </div>
  )
}


