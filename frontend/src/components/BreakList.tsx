import type { BreakRecord } from '../api/types'

interface Props {
  breaks: BreakRecord[]
  selectedId?: string
  onSelect: (b: BreakRecord) => void
}

export function BreakList({ breaks, selectedId, onSelect }: Props) {
  if (breaks.length === 0) return <p>No open breaks.</p>
  return (
    <ul className="break-list" aria-label="Open breaks">
      {breaks.map((b) => (
        <li key={b.break_id}>
          <button
            type="button"
            aria-pressed={b.break_id === selectedId}
            onClick={() => onSelect(b)}
          >
            <strong>{b.break_id}</strong> · {b.trade_id} · {b.counterparty_id}
            <br />
            <small>{b.description}</small>
          </button>
        </li>
      ))}
    </ul>
  )
}
