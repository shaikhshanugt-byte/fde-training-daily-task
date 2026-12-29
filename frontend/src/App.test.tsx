import { render, screen } from '@testing-library/react'
import userEvent from '@testing-library/user-event'
import { describe, expect, it, vi } from 'vitest'
import App from './App'
import { api } from './api/client'
import { breaks, pendingRun } from './test/fixtures'

describe('App', () => {
  it('lists breaks, triages one and approves it', async () => {
    vi.spyOn(api, 'listBreaks').mockResolvedValue(breaks)
    vi.spyOn(api, 'startRun').mockResolvedValue(pendingRun)
    const decide = vi
      .spyOn(api, 'decide')
      .mockResolvedValue({ ...pendingRun, status: 'completed', awaiting_approval: false })

    render(<App />)
    await userEvent.click(await screen.findByRole('button', { name: /B-001/ }))
    await userEvent.click(await screen.findByRole('button', { name: 'Approve' }))

    expect(decide).toHaveBeenCalledWith('B-001-abc', { action: 'approve' })
    expect(await screen.findByTestId('run-status')).toHaveTextContent('completed')
  })

  it('shows an error when the backend is down', async () => {
    vi.spyOn(api, 'listBreaks').mockRejectedValue(new Error('GET /breaks failed: 502'))
    render(<App />)
    expect(await screen.findByRole('alert')).toHaveTextContent('502')
  })
})
