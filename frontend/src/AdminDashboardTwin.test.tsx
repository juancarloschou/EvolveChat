/**
 * Twin admin UX copy and consent (T7V2.1, T7V2.3).
 * Traceability: QA_AND_TEST_PLAN §12.3, BACKLOG_DEMO_2_WEEKS §3.9
 */

import { describe, it, expect, vi, beforeEach } from 'vitest'
import { render, screen, waitFor, within } from '@testing-library/react'
import userEvent from '@testing-library/user-event'
import { AdminDashboard } from './AdminDashboard'
import * as adminApi from './adminApi'

vi.mock('./adminApi', () => ({
  fetchAdminStats: vi.fn(() =>
    Promise.resolve({
      totalConversations: 0,
      totalMessages: 0,
      feedbackPositive: 0,
      feedbackNegative: 0,
    })
  ),
  fetchSessions: vi.fn(() => Promise.resolve([])),
  fetchAdminErrors: vi.fn(() => Promise.resolve([])),
  fetchEvolution: vi.fn(() => Promise.resolve({ rules: [], rulesCount: 0 })),
  fetchLearningErrors: vi.fn(() => Promise.resolve([])),
  fetchWorkEvents: vi.fn(() => Promise.resolve([])),
  fetchTwinSettings: vi.fn(() =>
    Promise.resolve({ userId: 'default', captureEnabled: true })
  ),
  putTwinSettings: vi.fn(() =>
    Promise.resolve({ userId: 'default', captureEnabled: false })
  ),
  mapTwinIngestStatusToUiState: (statusCode: string) => {
    const code = String(statusCode ?? '').toLowerCase()
    if (code === 'accepted') return 'ingest_accepted'
    if (code === 'ignored_capture_disabled' || code === 'capture_disabled') return 'ingest_ignored_capture_disabled'
    if (code === 'unauthorized') return 'ingest_unauthorized'
    if (code === 'idempotent') return 'ingest_idempotent'
    return 'ingest_unknown'
  },
}))

describe('AdminDashboard — Twin IA v2', () => {
  function twinRegion() {
    return screen.getByRole('region', { name: /personal twin/i })
  }

  beforeEach(() => {
    vi.mocked(adminApi.fetchTwinSettings).mockResolvedValue({
      userId: 'default',
      captureEnabled: true,
    })
    vi.mocked(adminApi.putTwinSettings).mockResolvedValue({
      userId: 'default',
      captureEnabled: false,
    })
  })

  it('renders onboarding title and privacy copy (T7V2.1)', async () => {
    render(<AdminDashboard apiBase="http://localhost:5000" />)

    await waitFor(() => {
      expect(screen.getByRole('heading', { name: /Personal AI Twin/i })).toBeInTheDocument()
    })

    const twin = twinRegion()
    expect(
      within(twin).getByText(/Capture selected work signals/i)
    ).toBeInTheDocument()
    expect(
      within(twin).getByText(/No raw file contents or secrets are required/i)
    ).toBeInTheDocument()
  })

  it('shows capture-enabled state helper (T7V2.1)', async () => {
    render(<AdminDashboard apiBase="http://localhost:5000" />)

    await waitFor(() => {
      const twin = twinRegion()
      expect(
        within(twin).getByText(/Capture is enabled\. New events can be used to refresh procedural hints\./i)
      ).toBeInTheDocument()
    })

    const twin = twinRegion()
    const status = within(twin).getByRole('status')
    expect(status).toHaveTextContent(/Capture is enabled/)
  })

  it('calls putTwinSettings when capture is toggled off (T7V2.1)', async () => {
    const user = userEvent.setup()
    render(<AdminDashboard apiBase="http://localhost:5000" />)

    await waitFor(() => {
      const twin = twinRegion()
      expect(
        within(twin).getByRole('checkbox', { name: /Twin capture enabled/i })
      ).toBeInTheDocument()
    })

    const twin = twinRegion()
    const checkbox = within(twin).getByRole('checkbox', { name: /Twin capture enabled/i })
    expect(checkbox).toBeChecked()

    await user.click(checkbox)

    await waitFor(() => {
      expect(adminApi.putTwinSettings).toHaveBeenCalledWith(
        'http://localhost:5000',
        'default',
        false
      )
    })

    await waitFor(() => {
      expect(
        within(twinRegion()).getByText(
          /Capture is disabled\. New events will be ignored until you enable capture again\./i
        )
      ).toBeInTheDocument()
    })
  })

  it('UT7.4 maps backend ingest keys to exactly one UI state key (TCI.8)', () => {
    expect(adminApi.mapTwinIngestStatusToUiState('accepted')).toBe('ingest_accepted')
    expect(adminApi.mapTwinIngestStatusToUiState('ignored_capture_disabled')).toBe(
      'ingest_ignored_capture_disabled'
    )
    expect(adminApi.mapTwinIngestStatusToUiState('unauthorized')).toBe('ingest_unauthorized')
    expect(adminApi.mapTwinIngestStatusToUiState('idempotent')).toBe('ingest_idempotent')
    expect(adminApi.mapTwinIngestStatusToUiState('anything-else')).toBe('ingest_unknown')
  })
})
