import { useCallback, useEffect, useRef, useState } from 'react'
import { postChat, postFeedback, FEEDBACK_ACK } from './api'
import './Chat.css'

/** Renders text with **bold** segments as <strong> (Markdown-style); safe for React text children. */
function contentWithBold(text: string): React.ReactNode {
  if (!text || typeof text !== 'string') return text
  const parts = text.split(/\*\*/)
  if (parts.length < 2) return text
  return parts.map((part, i) => (i % 2 === 1 ? <strong key={`b-${i}`}>{part}</strong> : part))
}

export interface Message {
  id: string
  role: 'user' | 'assistant'
  content: string
  timestamp: Date
  messageId?: string
}

interface ChatProps {
  apiBase: string
  sessionId: string
}

export function Chat({ apiBase, sessionId }: ChatProps) {
  const [messages, setMessages] = useState<Message[]>([])
  const [input, setInput] = useState('')
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState<string | null>(null)
  /** DX.1 Option C: per-message feedback state (permanent inline); key = messageId */
  const [feedbackByMessageId, setFeedbackByMessageId] = useState<Record<string, 'positive' | 'negative'>>({})
  const messagesEndRef = useRef<HTMLDivElement | null>(null)

  // Auto-scroll to latest message when messages or loading state changes (§5.1)
  useEffect(() => {
    messagesEndRef.current?.scrollIntoView({ behavior: 'smooth', block: 'end' })
  }, [messages, loading])

  const send = useCallback(async () => {
    const text = input.trim()
    if (!text || loading) return

    const userMsg: Message = {
      id: crypto.randomUUID(),
      role: 'user',
      content: text,
      timestamp: new Date(),
    }
    setMessages((prev) => [...prev, userMsg])
    setInput('')
    setError(null)
    setLoading(true)

    try {
      const data = await postChat(apiBase, {
        message: text,
        session_id: sessionId,
      })
      const messageId = data.message_id ?? (data as { messageId?: string }).messageId
      const assistantMsg: Message = {
        id: crypto.randomUUID(),
        role: 'assistant',
        content: data.response,
        timestamp: new Date(),
        messageId,
      }
      setMessages((prev) => [...prev, assistantMsg])
    } catch (e) {
      setError(e instanceof Error ? e.message : 'Something went wrong')
    } finally {
      setLoading(false)
    }
  }, [apiBase, sessionId, input, loading])

  const handleFeedback = useCallback(
    async (messageId: string, positive: boolean) => {
      setError(null)
      try {
        await postFeedback(apiBase, { session_id: sessionId, message_id: messageId, positive })
        setFeedbackByMessageId((prev) => ({ ...prev, [messageId]: positive ? 'positive' : 'negative' }))
      } catch {
        setError('Could not send feedback')
      }
    },
    [apiBase, sessionId]
  )

  const handleKeyDown = useCallback(
    (e: React.KeyboardEvent) => {
      if (e.key === 'Enter' && !e.shiftKey) {
        e.preventDefault()
        send()
      }
    },
    [send]
  )

  return (
    <section className="chat" aria-label="Chat">
      <div className="chat-messages">
        {messages.length === 0 && (
          <p className="chat-placeholder">Send a message to start the conversation.</p>
        )}
        {messages.map((msg) => (
          <div
            key={msg.id}
            className={`chat-message chat-message--${msg.role}`}
            role="article"
            aria-label={msg.role === 'user' ? 'Your message' : 'Assistant reply'}
          >
            <span className="chat-message-role">{msg.role === 'user' ? 'You' : 'Assistant'}</span>
            <div className="chat-message-content">
              {msg.role === 'assistant' ? contentWithBold(msg.content) : msg.content}
            </div>
            {msg.role === 'assistant' && msg.messageId && (() => {
              const status = feedbackByMessageId[msg.messageId!]
              return status ? (
                <div className="chat-feedback-status" role="status" aria-live="polite" aria-label="Feedback sent">
                  {status === 'positive' && <><span aria-hidden="true">👍</span> {FEEDBACK_ACK.positive}</>}
                  {status === 'negative' && <><span aria-hidden="true">👎</span> {FEEDBACK_ACK.negative}</>}
                </div>
              ) : (
                <div className="chat-feedback">
                  <button
                    type="button"
                    className="chat-feedback-btn"
                    onClick={() => handleFeedback(msg.messageId!, true)}
                    aria-label="Positive feedback"
                  >
                    👍
                  </button>
                  <button
                    type="button"
                    className="chat-feedback-btn"
                    onClick={() => handleFeedback(msg.messageId!, false)}
                    aria-label="Negative feedback"
                  >
                    👎
                  </button>
                </div>
              )
            })()}
          </div>
        ))}
        {loading && (
          <div className="chat-message chat-message--assistant chat-message--loading">
            <span className="chat-message-role">Assistant</span>
            <div className="chat-message-content">…</div>
          </div>
        )}
        <div ref={messagesEndRef} aria-hidden="true" />
      </div>
      {error && (
        <div className="chat-error" role="alert">
          {error}
        </div>
      )}
      <div className="chat-input-row">
        <textarea
          className="chat-input"
          value={input}
          onChange={(e) => setInput(e.target.value)}
          onKeyDown={handleKeyDown}
          placeholder="Type a message…"
          rows={2}
          disabled={loading}
          aria-label="Message input"
        />
        <button
          type="button"
          className="chat-send"
          onClick={send}
          disabled={loading || !input.trim()}
          aria-label="Send message"
        >
          Send
        </button>
      </div>
    </section>
  )
}
