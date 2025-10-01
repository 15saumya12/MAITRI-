import { useEffect, useRef, useState } from 'react'
import axios from 'axios'
import VoiceStub from '../components/VoiceStub'

export default function Chat() {
  const [messages, setMessages] = useState<{ role: 'user' | 'assistant'; content: string }[]>([])
  const [input, setInput] = useState('')
  const endRef = useRef<HTMLDivElement>(null)

  useEffect(() => { endRef.current?.scrollIntoView({ behavior: 'smooth' }) }, [messages])

  async function send() {
    if (!input.trim()) return
    const userMsg = { role: 'user' as const, content: input }
    setMessages(prev => [...prev, userMsg])
    setInput('')
    const res = await axios.post('/api/ai/chat', { message: userMsg.content })
    setMessages(prev => [...prev, { role: 'assistant', content: res.data.reply + (res.data.suggestions ? `\n\nSuggestions: ${res.data.suggestions.join('; ')}` : '') }])
  }

  return (
    <div className="max-w-3xl mx-auto grid gap-4">
      <VoiceStub />
      <div className="bg-space-700 rounded p-4 h-[60vh] overflow-y-auto">
        {messages.map((m, i) => (
          <div key={i} className={m.role === 'user' ? 'text-right' : 'text-left'}>
            <div className={m.role === 'user' ? 'inline-block bg-blue-600 px-3 py-2 rounded mb-2' : 'inline-block bg-space-500 px-3 py-2 rounded mb-2'}>
              {m.content}
            </div>
          </div>
        ))}
        <div ref={endRef} />
      </div>
      <div className="flex gap-2">
        <input className="flex-1 bg-space-700 rounded px-3 py-2" value={input} onChange={e => setInput(e.target.value)} placeholder="Type your message..." />
        <button className="bg-blue-600 px-4 py-2 rounded" onClick={send}>Send</button>
      </div>
    </div>
  )
}


