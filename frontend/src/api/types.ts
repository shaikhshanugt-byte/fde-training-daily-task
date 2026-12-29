// Mirrors backend/src/sdc/schemas.py and api/main.py. Keep in sync.

export interface BreakRecord {
  break_id: string
  trade_id: string
  counterparty_id: string
  description: string
  source: string
}

export interface Triage {
  break_type: string
  severity: 'low' | 'medium' | 'high' | 'critical'
  missing_fields: string[]
  next_step: string
  confidence: number
}

export interface Citation {
  document: string
  section: string
  snippet: string
}

export interface Proposal {
  resolution: string
  draft_message: string
  sources: string
}

export interface RunView {
  thread_id: string
  status: 'in_progress' | 'awaiting_approval' | 'escalated' | 'completed' | 'rejected'
  awaiting_approval: boolean
  triage: Triage | null
  proposal: Proposal | null
  citations: Citation[]
  audit_log: string[]
}

export type DecisionAction = 'approve' | 'edit' | 'reject'

export interface ApprovalDecision {
  action: DecisionAction
  edited_message?: string
  reviewer?: string
  comment?: string
}
