export interface AdminStats {
  totalConversations: number
  totalMessages: number
  feedbackPositive: number
  feedbackNegative: number
}

export interface SessionListItem {
  sessionId: string
  updatedAt: string | null
  userId: string | null
  messageCount: number
}

export interface HistoryMessage {
  role: string
  content: string
  id: string | null
  feedback: string | null
}

export interface MemoryHistory {
  sessionId: string
  messages: HistoryMessage[]
}

export interface FeedbackErrorItem {
  sessionId: string
  messageId: string
  positive: boolean
  ts: string | null
}

export async function fetchAdminStats(apiBase: string): Promise<AdminStats> {
  const url = `${apiBase}/v1/admin/stats`.replace(/([^:]\/)\/+/g, '$1')
  const res = await fetch(url)
  if (!res.ok) throw new Error('Failed to fetch stats')
  const data = await res.json()
  return {
    totalConversations: data.totalConversations ?? data.total_conversations ?? 0,
    totalMessages: data.totalMessages ?? data.total_messages ?? 0,
    feedbackPositive: data.feedbackPositive ?? data.feedback_positive ?? 0,
    feedbackNegative: data.feedbackNegative ?? data.feedback_negative ?? 0,
  }
}

export async function fetchSessions(apiBase: string, limit = 50): Promise<SessionListItem[]> {
  const url = `${apiBase}/v1/admin/sessions?limit=${limit}`.replace(/([^:]\/)\/+/g, '$1')
  const res = await fetch(url)
  if (!res.ok) throw new Error('Failed to fetch sessions')
  const data = await res.json()
  return (Array.isArray(data) ? data : []).map((s: Record<string, unknown>) => ({
    sessionId: String(s.sessionId ?? s.session_id ?? ''),
    updatedAt: s.updatedAt != null ? String(s.updatedAt) : (s.updated_at != null ? String(s.updated_at) : null),
    userId: s.userId != null ? String(s.userId) : (s.user_id != null ? String(s.user_id) : null),
    messageCount: Number(s.messageCount ?? s.message_count ?? 0),
  }))
}

export async function fetchHistory(apiBase: string, sessionId: string): Promise<MemoryHistory> {
  const url = `${apiBase}/v1/memory/history?session_id=${encodeURIComponent(sessionId)}`.replace(/([^:]\/)\/+/g, '$1')
  const res = await fetch(url)
  if (!res.ok) throw new Error('Failed to fetch history')
  const data = await res.json()
  const messages = (data.messages ?? []).map((m: Record<string, unknown>) => ({
    role: (m.role as string) ?? 'user',
    content: (m.content as string) ?? '',
    id: (m.id as string) ?? null,
    feedback: (m.feedback as string) ?? null,
  }))
  return { sessionId: data.sessionId ?? data.session_id ?? sessionId, messages }
}

export async function fetchAdminErrors(apiBase: string, limit = 100): Promise<FeedbackErrorItem[]> {
  const url = `${apiBase}/v1/admin/errors?limit=${limit}`.replace(/([^:]\/)\/+/g, '$1')
  const res = await fetch(url)
  if (!res.ok) throw new Error('Failed to fetch admin errors')
  const data = await res.json()
  return (Array.isArray(data) ? data : []).map((e: Record<string, unknown>) => ({
    sessionId: String(e.sessionId ?? e.session_id ?? ''),
    messageId: String(e.messageId ?? e.message_id ?? ''),
    positive: Boolean(e.positive),
    ts: e.ts != null ? String(e.ts) : null,
  }))
}

export interface EvolutionData {
  rules: string[]
  rulesCount: number
}

export async function fetchEvolution(apiBase: string): Promise<EvolutionData> {
  const url = `${apiBase}/v1/admin/evolution`.replace(/([^:]\/)\/+/g, '$1')
  const res = await fetch(url)
  if (!res.ok) throw new Error('Failed to fetch evolution')
  const data = await res.json()
  const rules = data.rules ?? data.Rules ?? []
  return {
    rules: Array.isArray(rules) ? rules : [],
    rulesCount: Number(data.rulesCount ?? data.rules_count ?? data.RulesCount ?? 0),
  }
}

export interface LearningErrorItem {
  problemSignature: string
  mistake: string
  correction: string
  learned: boolean
  ts: string | null
}

export interface WorkEventItem {
  type: string
  source: string
  ts: string | null
  payload: Record<string, unknown>
  /** Audit hook for Twin reward (versioned); snake_case from API. */
  rewardFormulaId: string | null
  rewardScore: number | null
}

export interface TwinSettings {
  userId: string
  captureEnabled: boolean
}

export type TwinIngestUiStateKey =
  | 'ingest_accepted'
  | 'ingest_ignored_capture_disabled'
  | 'ingest_unauthorized'
  | 'ingest_idempotent'
  | 'ingest_unknown'

export function mapTwinIngestStatusToUiState(
  statusCode: string | null | undefined,
): TwinIngestUiStateKey {
  const code = String(statusCode ?? '').trim().toLowerCase()
  if (code === 'accepted') return 'ingest_accepted'
  if (code === 'ignored_capture_disabled' || code === 'capture_disabled') {
    return 'ingest_ignored_capture_disabled'
  }
  if (code === 'unauthorized') return 'ingest_unauthorized'
  if (code === 'idempotent') return 'ingest_idempotent'
  return 'ingest_unknown'
}

export async function fetchWorkEvents(apiBase: string, userId = 'default', limit = 100): Promise<WorkEventItem[]> {
  const url = `${apiBase}/v1/admin/work-events?user_id=${encodeURIComponent(userId)}&limit=${limit}`.replace(/([^:]\/)\/+/g, '$1')
  const res = await fetch(url)
  if (!res.ok) throw new Error('Failed to fetch work events')
  const data = await res.json()
  return (Array.isArray(data) ? data : []).map((e: Record<string, unknown>) => {
    const rawFormula = e.rewardFormulaId ?? e.reward_formula_id
    const rawScore = e.rewardScore ?? e.reward_score
    let rewardScore: number | null = null
    if (rawScore != null && rawScore !== '') {
      const n = Number(rawScore)
      rewardScore = Number.isFinite(n) ? n : null
    }
    return {
      type: String(e.type ?? ''),
      source: String(e.source ?? ''),
      ts: e.ts != null ? String(e.ts) : null,
      payload: (e.payload && typeof e.payload === 'object' ? (e.payload as Record<string, unknown>) : {}) ?? {},
      rewardFormulaId: rawFormula != null && String(rawFormula).trim() !== '' ? String(rawFormula) : null,
      rewardScore,
    }
  })
}

export async function fetchTwinSettings(apiBase: string, userId = 'default'): Promise<TwinSettings> {
  const url = `${apiBase}/v1/admin/twin-settings?user_id=${encodeURIComponent(userId)}`.replace(/([^:]\/)\/+/g, '$1')
  const res = await fetch(url)
  if (!res.ok) throw new Error('Failed to fetch twin settings')
  const data = await res.json()
  return {
    userId: String(data.userId ?? data.user_id ?? userId),
    captureEnabled: Boolean(data.captureEnabled ?? data.capture_enabled ?? true),
  }
}

export async function putTwinSettings(apiBase: string, userId: string, captureEnabled: boolean): Promise<TwinSettings> {
  const url = `${apiBase}/v1/admin/twin-settings`.replace(/([^:]\/)\/+/g, '$1')
  const res = await fetch(url, {
    method: 'PUT',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ user_id: userId, capture_enabled: captureEnabled }),
  })
  if (!res.ok) throw new Error('Failed to update twin settings')
  const data = await res.json()
  return {
    userId: String(data.userId ?? data.user_id ?? userId),
    captureEnabled: Boolean(data.captureEnabled ?? data.capture_enabled ?? captureEnabled),
  }
}

export async function fetchLearningErrors(apiBase: string, limit = 100): Promise<LearningErrorItem[]> {
  const url = `${apiBase}/v1/admin/learning-errors?limit=${limit}`.replace(/([^:]\/)\/+/g, '$1')
  const res = await fetch(url)
  if (!res.ok) throw new Error('Failed to fetch learning errors')
  const data = await res.json()
  const arr = Array.isArray(data) ? data : (data.errors ?? [])
  return arr.map((e: Record<string, unknown>) => ({
    problemSignature: String(e.problemSignature ?? e.problem_signature ?? ''),
    mistake: String(e.mistake ?? ''),
    correction: String(e.correction ?? ''),
    learned: Boolean(e.learned),
    ts: e.ts != null ? String(e.ts) : null,
  }))
}
