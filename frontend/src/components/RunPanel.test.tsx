import { render, screen } from '@testing-library/react'
import userEvent from '@testing-library/user-event'
import { describe, expect, it, vi } from 'vitest'
import { pendingRun } from '../test/fixtures'
import { RunPanel } from './RunPanel'

describe('RunPanel', () => {
  it('shows triage and citations', () => {
    render(<RunPanel run={pendingRun} onDecide={vi.fn()} />)
    expect(screen.getByText('ssi_mismatch')).toBeInTheDocument()
    expect(screen.getByText('80%')).toBeInTheDocument()
    expect(screen.getByText(/sop-ssi-mismatch\.md/)).toBeInTheDocument()
  })

  it('approves unchanged draft', async () => {
    const onDecide = vi.fn()
    render(<RunPanel run={pendingRun} onDecide={onDecide} />)
    await userEvent.click(screen.getByRole('button', { name: 'Approve' }))
    expect(onDecide).toHaveBeenCalledWith({ action: 'approve' })
  })

  it('sends an edit when the draft was changed', async () => {
    const onDecide = vi.fn()
    render(<RunPanel run={pendingRun} onDecide={onDecide} />)
    const box = screen.getByLabelText('Draft message')
    await userEvent.clear(box)
    await userEvent.type(box, 'New text')
    await userEvent.click(screen.getByRole('button', { name: 'Approve edited' }))
    expect(onDecide).toHaveBeenCalledWith({ action: 'edit', edited_message: 'New text' })
  })

  it('rejects', async () => {
    const onDecide = vi.fn()
    render(<RunPanel run={pendingRun} onDecide={onDecide} />)
    await userEvent.click(screen.getByRole('button', { name: 'Reject' }))
    expect(onDecide).toHaveBeenCalledWith({ action: 'reject' })
  })

  it('hides the approval gate once the run is finished', () => {
    render(
      <RunPanel
        run={{ ...pendingRun, status: 'completed', awaiting_approval: false }}
        onDecide={vi.fn()}
      />,
    )
    expect(screen.queryByRole('button', { name: 'Approve' })).not.toBeInTheDocument()
    expect(screen.getByTestId('run-status')).toHaveTextContent('completed')
  })
})
