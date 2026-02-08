import { useEffect, useState } from 'react'
import {
  fetchAdminStats,
  fetchAdminErrors,
  fetchEvolution,
  fetchLearningErrors,
  fetchHistory,
  fetchSessions,
  type AdminStats,
  type EvolutionData,
  type FeedbackErrorItem,
  type LearningErrorItem,
  type MemoryHistory,
  type SessionListItem,
} from './adminApi'
import './AdminDashboard.css'

interface AdminDashboardProps {
  apiBase: string
}

export function AdminDashboard({ apiBase }: AdminDashboardProps) {
  const [stats, setStats] = useState<AdminStats | null>(null)
  const [sessions, setSessions] = useState<SessionListItem[]>([])
  const [errors, setErrors] = useState<FeedbackErrorItem[]>([])
  const [evolution, setEvolution] = useState<EvolutionData | null>(null)
  const [learningErrors, setLearningErrors] = useState<LearningErrorItem[]>([])
  const [history, setHistory] = useState<MemoryHistory | null>(null)
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState<string | null>(null)
  const [selectedSessionId, setSelectedSessionId] = useState<string | null>(null)

  useEffect(() => {
    let cancelled = false
    async function load() {
      setLoading(true)
      setError(null)
      try {
        const [s, list, errList, evo, learnErr] = await Promise.all([
          fetchAdminStats(apiBase),
          fetchSessions(apiBase, 50),
          fetchAdminErrors(apiBase, 100),
          fetchEvolution(apiBase),
          fetchLearningErrors(apiBase, 100),
        ])
        if (!cancelled) {
          setStats(s)
          setSessions(list)
          setErrors(errList)
          setEvolution(evo)
          setLearningErrors(learnErr)
        }
      } catch (e) {
        if (!cancelled) setError(e instanceof Error ? e.message : 'Failed to load')
      } finally {
        if (!cancelled) setLoading(false)
      }
    }
    load()
    return () => { cancelled = true }
  }, [apiBase])

  useEffect(() => {
    if (!selectedSessionId) {
      setHistory(null)
      return
    }
    let cancelled = false
    fetchHistory(apiBase, selectedSessionId)
      .then((h) => { if (!cancelled) setHistory(h) })
      .catch(() => { if (!cancelled) setHistory(null) })
    return () => { cancelled = true }
  }, [apiBase, selectedSessionId])

  if (loading && !stats) {
    return <div className="admin-dashboard admin-loading">Loading…</div>
  }
  if (error) {
    return (
      <div className="admin-dashboard admin-error" role="alert">
        {error}
      </div>
    )
  }

  return (
    <div className="admin-dashboard">
      <h2>Admin — Usage &amp; feedback</h2>
      {stats && (
        <section className="admin-stats" aria-label="Usage statistics">
          <div className="admin-stat">
            <span className="admin-stat-value">{stats.totalConversations}</span>
            <span className="admin-stat-label">Conversations</span>
          </div>
          <div className="admin-stat">
            <span className="admin-stat-value">{stats.totalMessages}</span>
            <span className="admin-stat-label">Messages</span>
          </div>
          <div className="admin-stat">
            <span className="admin-stat-value">{stats.feedbackPositive}</span>
            <span className="admin-stat-label">👍 Positive</span>
          </div>
          <div className="admin-stat">
            <span className="admin-stat-value">{stats.feedbackNegative}</span>
            <span className="admin-stat-label">👎 Negative</span>
          </div>
        </section>
      )}

      <section className="admin-evolution" aria-label="Evolution / Learning applied">
        <h3>Evolution / Learning applied</h3>
        {evolution ? (
          <>
            <p className="admin-evolution-count">
              Rules count: <strong>{evolution.rulesCount}</strong>
            </p>
            {evolution.rules.length === 0 ? (
              <p className="admin-evolution-empty">No learned rules yet.</p>
            ) : (
              <ul className="admin-evolution-rules">
                {evolution.rules.map((rule, i) => (
                  <li key={i}>{rule}</li>
                ))}
              </ul>
            )}
            {learningErrors.length > 0 && (
              <div className="admin-learning-errors">
                <h4>Error memory ({learningErrors.length})</h4>
                <ul className="admin-learning-errors-list">
                  {learningErrors.slice(0, 20).map((e, i) => (
                    <li key={i}>
                      <span className="learn-mistake">{e.mistake.slice(0, 80)}{e.mistake.length > 80 ? '…' : ''}</span>
                      {' → '}
                      <span className="learn-correction">{e.correction.slice(0, 80)}{e.correction.length > 80 ? '…' : ''}</span>
                      {e.learned && <span className="learn-badge">learned</span>}
                    </li>
                  ))}
                </ul>
              </div>
            )}
          </>
        ) : (
          <p className="admin-evolution-empty">Evolution data not available.</p>
        )}
      </section>

      <section className="admin-errors" aria-label="Negative feedback (errors)">
        <h3>Negative feedback (errors)</h3>
        {errors.length === 0 ? (
          <p className="admin-errors-empty">No negative feedback recorded.</p>
        ) : (
          <div className="admin-errors-table-wrap">
            <table className="admin-errors-table">
              <thead>
                <tr>
                  <th>Session</th>
                  <th>Message ID</th>
                  <th>Time</th>
                </tr>
              </thead>
              <tbody>
                {errors.map((e, i) => (
                  <tr key={`${e.sessionId}-${e.messageId}-${i}`}>
                    <td className="admin-errors-session">{e.sessionId.slice(0, 8)}…</td>
                    <td className="admin-errors-msg">{e.messageId.slice(0, 12)}…</td>
                    <td className="admin-errors-ts">{e.ts ? new Date(e.ts).toLocaleString() : '—'}</td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        )}
      </section>

      <section className="admin-sessions" aria-label="Conversation history">
        <h3>Recent sessions</h3>
        <ul className="admin-session-list">
          {sessions.map((s) => (
            <li key={s.sessionId}>
              <button
                type="button"
                className={selectedSessionId === s.sessionId ? 'selected' : ''}
                onClick={() => setSelectedSessionId(s.sessionId)}
              >
                <span className="session-id">{s.sessionId.slice(0, 8)}…</span>
                <span className="session-meta">{s.messageCount} messages</span>
                {s.updatedAt && (
                  <span className="session-date">{new Date(s.updatedAt).toLocaleString()}</span>
                )}
              </button>
            </li>
          ))}
        </ul>
        {selectedSessionId && (
          <div className="admin-history">
            <h4>History: {selectedSessionId.slice(0, 8)}…</h4>
            {history ? (
              <ul className="admin-message-list">
                {history.messages.map((m, i) => (
                  <li key={i} className={`admin-msg admin-msg--${m.role}`}>
                    <span className="admin-msg-role">{m.role}</span>
                    <pre className="admin-msg-content">{m.content}</pre>
                  </li>
                ))}
              </ul>
            ) : (
              <p>Loading…</p>
            )}
          </div>
        )}
      </section>
    </div>
  )
}
