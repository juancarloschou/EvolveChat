import { useState } from 'react'
import { Chat } from './Chat'
import { AdminDashboard } from './AdminDashboard'
import { getApiBase } from './api'

const SESSION_STORAGE_KEY = 'godai_session_id'

function getOrCreateSessionId(): string {
  try {
    let id = sessionStorage.getItem(SESSION_STORAGE_KEY)
    if (!id) {
      id = crypto.randomUUID()
      sessionStorage.setItem(SESSION_STORAGE_KEY, id)
    }
    return id
  } catch {
    return crypto.randomUUID()
  }
}

type Page = 'chat' | 'admin'

function App() {
  const [sessionId] = useState(getOrCreateSessionId)
  const [page, setPage] = useState<Page>('chat')
  const apiBase = getApiBase()

  return (
    <div className="app">
      <header className="app-header">
        <h1>Evolve Chat</h1>
        <p className="tagline intro">
          Evolutive AI — An AI assistant that learns from you. It keeps memory of your conversation
          and uses your thumbs up or down on replies to evolve and improve over time.
        </p>
        <nav className="app-nav" aria-label="Main">
          <a
            href="#chat"
            className={page === 'chat' ? 'active' : ''}
            onClick={(e) => { e.preventDefault(); setPage('chat') }}
          >
            Chat
          </a>
          <a
            href="#admin"
            className={page === 'admin' ? 'active' : ''}
            onClick={(e) => { e.preventDefault(); setPage('admin') }}
          >
            Admin
          </a>
        </nav>
      </header>
      <main className="app-main">
        {page === 'chat' && <Chat apiBase={apiBase} sessionId={sessionId} />}
        {page === 'admin' && <AdminDashboard apiBase={apiBase} />}
      </main>
    </div>
  )
}

export default App
