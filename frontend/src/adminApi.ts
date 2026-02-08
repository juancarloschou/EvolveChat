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
