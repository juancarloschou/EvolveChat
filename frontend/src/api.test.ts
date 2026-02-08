/**
 * Unit tests for API client (F1.1, F1.2, F2.1 — chat and feedback).
 * Traceability: QA_AND_TEST_PLAN §2, BACKLOG_DEMO_2_WEEKS §4.2, DX.1 (acknowledgment)
 */

import { afterEach, beforeEach, describe, expect, it, vi } from 'vitest'
import { getApiBase, postChat, postFeedback, FEEDBACK_ACK } from './api'

describe('getApiBase', () => {
  it('returns a string (env or empty)', () => {
    const base = getApiBase()
    expect(typeof base).toBe('string')
    expect(base).toBeDefined()
  })
})

describe('postChat', () => {
  beforeEach(() => {
    vi.stubGlobal(
      'fetch',
      vi.fn(() =>
        Promise.resolve({
          ok: true,
          json: () =>
            Promise.resolve({
              response: 'Hello',
              session_id: 's1',
              message_id: 'm1',
            }),
        } as Response)
      )
    )
  })

  afterEach(() => {
    vi.unstubAllGlobals()
  })

  it('calls fetch with POST and returns ChatResponse', async () => {
    const result = await postChat('', { message: 'Hi', session_id: 's1' })
    expect(result.response).toBe('Hello')
    expect(result.session_id).toBe('s1')
    expect(result.message_id).toBe('m1')
    expect(fetch).toHaveBeenCalledWith(
      expect.stringContaining('/v1/chat'),
      expect.objectContaining({
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ message: 'Hi', session_id: 's1' }),
      })
    )
  })
})

describe('postFeedback', () => {
  beforeEach(() => {
    vi.stubGlobal(
      'fetch',
      vi.fn(() =>
        Promise.resolve({
          ok: true,
        } as Response)
      )
    )
  })

  afterEach(() => {
    vi.unstubAllGlobals()
  })

  it('calls fetch with POST to /v1/feedback', async () => {
    await postFeedback('', {
      session_id: 's1',
      message_id: 'm1',
      positive: true,
    })
    expect(fetch).toHaveBeenCalledWith(
      expect.stringContaining('/v1/feedback'),
      expect.objectContaining({
        method: 'POST',
        body: JSON.stringify({
          session_id: 's1',
          message_id: 'm1',
          positive: true,
        }),
      })
    )
  })

  it('DX.1: negative feedback acknowledgment matches DEMO_FLOW_VALUE §2.1 step 3', () => {
    expect(FEEDBACK_ACK.negative).toBe(
      "Thanks. I've registered that my answer was improvable. I will learn from this."
    )
    expect(FEEDBACK_ACK.positive).toBe('Thanks for your feedback.')
  })
})
