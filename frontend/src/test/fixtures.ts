import type { BreakRecord, RunView } from '../api/types'

export const breaks: BreakRecord[] = [
  {
    break_id: 'B-001',
    trade_id: 'T-1001',
    counterparty_id: 'CP-ALPHA',
    description: 'SSI mismatch',
    source: 'break_file',
  },
]

export const pendingRun: RunView = {
  thread_id: 'B-001-abc',
  status: 'awaiting_approval',
  awaiting_approval: true,
  triage: {
    break_type: 'ssi_mismatch',
    severity: 'medium',
    missing_fields: [],
    next_step: 'Check SSI',
    confidence: 0.8,
  },
  proposal: { resolution: 'Check SSI', draft_message: 'Dear CP-ALPHA', sources: 'sop.md' },
  citations: [{ document: 'sop-ssi-mismatch.md', section: '1. Verify', snippet: '...' }],
  audit_log: ['intake: B-001'],
}
