import { useState } from 'react'

export default function VoiceStub() {
  const [recording, setRecording] = useState(false)
  return (
    <div className="bg-space-700 p-3 rounded flex items-center gap-3">
      <button className={`px-3 py-1 rounded ${recording ? 'bg-red-600' : 'bg-blue-600'}`} onClick={() => setRecording(!recording)}>
        {recording ? 'Stop' : 'Record'} (Stub)
      </button>
      <span className="text-sm opacity-80">WebRTC/MediaRecorder placeholder for voice chat.</span>
    </div>
  )
}


