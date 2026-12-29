import { useState } from 'react'
import type { ApprovalDecision, RunView } from '../api/types'

interface Props {
  run: RunView
  onDecide: (decision: ApprovalDecision) => void
  busy?: boolean
}

/** Shows the agent's triage + draft and the human approval gate (increment 2.8). */
export function RunPanel({ run, onDecide, busy = false }: Props) {
  const [draft, setDraft] = useState(run.proposal?.draft_message ?? '')
  const edited = draft !== (run.proposal?.draft_message ?? '')

  return (
    <section className="run-panel" aria-label="Agent run">
      <p>
        Status: <span data-testid="run-status">{run.status}</span>
      </p>

      {run.triage && (
        <dl>
          <dt>Break type</dt>
          <dd>{run.triage.break_type}</dd>
          <dt>Severity</dt>
          <dd>{run.triage.severity}</dd>
          <dt>Confidence</dt>
          <dd>{Math.round(run.triage.confidence * 100)}%</dd>
          <dt>Next step</dt>
          <dd>{run.triage.next_step}</dd>
        </dl>
      )}

      {run.citations.length > 0 && (
        <>
          <h3>SOP sources</h3>
          <ul>
            {run.citations.map((c) => (
              <li key={`${c.document}-${c.section}`}>
                {c.document} — {c.section}
              </li>
            ))}
          </ul>
        </>
      )}

      {run.proposal && (
        <>
          <h3>Draft counterparty message</h3>
          <textarea
            aria-label="Draft message"
            rows={8}
            value={draft}
            disabled={!run.awaiting_approval || busy}
            onChange={(e) => setDraft(e.target.value)}
          />
        </>
      )}

      {run.awaiting_approval && (
        <div className="actions">
          <button
            type="button"
            disabled={busy}
            onClick={() =>
              onDecide(edited ? { action: 'edit', edited_message: draft } : { action: 'approve' })
            }
          >
            {edited ? 'Approve edited' : 'Approve'}
          </button>
          <button type="button" disabled={busy} onClick={() => onDecide({ action: 'reject' })}>
            Reject
          </button>
        </div>
      )}

      <details>
        <summary>Audit log</summary>
        <ol>
          {run.audit_log.map((line, i) => (
            <li key={i}>{line}</li>
          ))}
        </ol>
      </details>
    </section>
  )
}
