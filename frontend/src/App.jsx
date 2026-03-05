import React, { useState } from 'react'

const API = 'http://localhost:8000'

export function App() {
  const [projectId, setProjectId] = useState('')
  const [status, setStatus] = useState('Idle')

  async function createProject() {
    const res = await fetch(`${API}/api/v1/projects`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ name: 'Demo Project', owner: 'demo@agentppt.local' })
    })
    const data = await res.json()
    setProjectId(data.id)
    setStatus(`Project created: ${data.id}`)
  }

  async function runSynthesis() {
    if (!projectId) return
    await fetch(`${API}/api/v1/projects/${projectId}/synthesis`, { method: 'POST' })
    setStatus('Synthesis generated')
  }

  async function generateDeck() {
    if (!projectId) return
    await fetch(`${API}/api/v1/projects/${projectId}/decks`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ audience: 'Exec', slide_count: 10, tone: 'analytical', citation_style: 'footnotes' })
    })
    setStatus('Deck generated to backend artifacts/')
  }

  return (
    <main style={{ fontFamily: 'sans-serif', maxWidth: 900, margin: '2rem auto' }}>
      <h1>AgentPPT</h1>
      <p>Ingest multimodal content, synthesize themes, and generate executive decks.</p>
      <div style={{ display: 'flex', gap: '0.5rem' }}>
        <button onClick={createProject}>1. New Project</button>
        <button onClick={runSynthesis}>2. Run Synthesis</button>
        <button onClick={generateDeck}>3. Generate Deck</button>
      </div>
      <p><strong>Status:</strong> {status}</p>
      <p><strong>Project ID:</strong> {projectId || 'N/A'}</p>
    </main>
  )
}
