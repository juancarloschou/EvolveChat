import { useEffect, useState } from 'react'
import {
  fetchAdminStats,
  fetchAdminErrors,
  fetchEvolution,
  fetchLearningErrors,
  fetchHistory,
  fetchSessions,
  fetchTwinSettings,
  fetchWorkEvents,
  putTwinSettings,
  type AdminStats,
  type EvolutionData,
  type FeedbackErrorItem,
  type LearningErrorItem,
  type MemoryHistory,
  type SessionListItem,
  type TwinSettings,
  type WorkEventItem,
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
  const [twinUserId] = useState('default')
  const [workEvents, setWorkEvents] = useState<WorkEventItem[]>([])
  const [twinSettings, setTwinSettings] = useState<TwinSettings | null>(null)
  const [twinSaving, setTwinSaving] = useState(false)

  useEffect(() => {
    let cancelled = false
    async function load() {
      setLoading(true)
      setError(null)
      try {
        const [s, list, errList, evo, learnErr, events, twinSet] = await Promise.all([
          fetchAdminStats(apiBase),
          fetchSessions(apiBase, 50),
          fetchAdminErrors(apiBase, 100),
          fetchEvolution(apiBase),
          fetchLearningErrors(apiBase, 100),
          fetchWorkEvents(apiBase, twinUserId, 80).catch(() => [] as WorkEventItem[]),
          fetchTwinSettings(apiBase, twinUserId).catch(() => null),
        ])
        if (!cancelled) {
          setStats(s)
          setSessions(list)
          setErrors(errList)
          setEvolution(evo)
          setLearningErrors(learnErr)
          setWorkEvents(events)
          setTwinSettings(twinSet)
        }
      } catch (e) {
        if (!cancelled) setError(e instanceof Error ? e.message : 'Failed to load')
      } finally {
        if (!cancelled) setLoading(false)
      }
    }
    load()
    return () => { cancelled = true }
  }, [apiBase, twinUserId])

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

      <section className="admin-twin" aria-label="Personal twin — work events">
        <h3>Personal AI Twin (operator-local)</h3>
        <p className="admin-twin-description">
          Capture selected work signals (for example save events and tool metadata) to build procedural hints for your assistant.
        </p>
        <p className="admin-twin-privacy">
          No raw file contents or secrets are required for this flow. You stay in control and can disable capture at any time.
        </p>
        {twinSettings && (
          <div className="admin-twin-consent">
            <label className="admin-twin-toggle">
              <input
                type="checkbox"
                checked={twinSettings.captureEnabled}
                disabled={twinSaving}
                onChange={async (ev) => {
                  setTwinSaving(true)
                  try {
                    const next = await putTwinSettings(apiBase, twinUserId, ev.target.checked)
                    setTwinSettings(next)
                  } catch {
                    /* keep previous */
                  } finally {
                    setTwinSaving(false)
                  }
                }}
              />
              <span>Twin capture enabled (IDE / agent may send work signals)</span>
            </label>
            <p className="admin-twin-state" role="status" aria-live="polite">
              {twinSettings.captureEnabled
                ? 'Capture is enabled. New events can be used to refresh procedural hints.'
                : 'Capture is disabled. New events will be ignored until you enable capture again.'}
            </p>
            <p className="admin-twin-hint">Operator id: <code>{twinUserId}</code> — use the same id in chat <code>user_id</code> for procedural hints.</p>
          </div>
        )}
        {workEvents.length === 0 ? (
          <p className="admin-twin-empty">No work events yet. Install the VS Code extension in <code>personal-agent/vscode-extension</code> or POST to <code>/v1/twin/events</code>.</p>
        ) : (
          <ul className="admin-work-events">
            {workEvents.slice(0, 40).map((ev, i) => {
              const rewardLabel =
                ev.rewardFormulaId != null
                  ? ev.rewardScore != null
                    ? `${ev.rewardFormulaId} · ${ev.rewardScore.toFixed(3)}`
                    : ev.rewardFormulaId
                  : '—'
              const rewardTitle =
                ev.rewardFormulaId != null || ev.rewardScore != null
                  ? `reward_formula_id=${ev.rewardFormulaId ?? ''}; reward_score=${ev.rewardScore ?? ''}`
                  : undefined
              return (
                <li key={i}>
                  <span className="we-type">{ev.type}</span>
                  <span className="we-src">{ev.source}</span>
                  <span className="we-ts">{ev.ts ? new Date(ev.ts).toLocaleString() : '—'}</span>
                  <span className="we-reward" title={rewardTitle}>
                    {rewardLabel}
                  </span>
                  <code className="we-payload">{JSON.stringify(ev.payload)}</code>
                </li>
              )
            })}
          </ul>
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
