/**
 * API base URL from env (VITE_API_URL). Empty string uses relative /v1 (proxy in dev).
 */
export function getApiBase(): string {
  return (import.meta.env.VITE_API_URL as string) || ''
}

export interface ChatRequest {
  message: string
  session_id: string
}

export interface ChatResponse {
  response: string
  session_id: string
  message_id?: string
}

export interface FeedbackRequest {
  session_id: string
  message_id: string
  positive: boolean
}

/** DX.1 — Acknowledgment messages shown after feedback (DEMO_FLOW_VALUE.md §2.1 step 3). */
export const FEEDBACK_ACK = {
  positive: 'Thanks for your feedback.',
  negative:
    "Thanks. I've registered that my answer was improvable. I will learn from this.",
} as const

export async function postChat(
  apiBase: string,
  body: ChatRequest
): Promise<ChatResponse> {
  const url = `${apiBase}/v1/chat`.replace(/([^:]\/)\/+/g, '$1')
  const res = await fetch(url, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({
      message: body.message,
      session_id: body.session_id,
    }),
  })
  if (!res.ok) {
    const err = await res.json().catch(() => ({ detail: res.statusText }))
    throw new Error((err as { detail?: string }).detail || 'Chat request failed')
  }
  return res.json() as Promise<ChatResponse>
}

export async function postFeedback(
  apiBase: string,
  body: FeedbackRequest
): Promise<void> {
  const url = `${apiBase}/v1/feedback`.replace(/([^:]\/)\/+/g, '$1')
  const res = await fetch(url, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({
      session_id: body.session_id,
      message_id: body.message_id,
      positive: body.positive,
    }),
  })
  if (!res.ok) {
    const err = await res.json().catch(() => ({ detail: res.statusText }))
    throw new Error((err as { detail?: string }).detail || 'Feedback failed')
  }
}
