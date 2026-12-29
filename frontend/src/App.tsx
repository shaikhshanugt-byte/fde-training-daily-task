import { useEffect, useState } from 'react'
import { api } from './api/client'
import type { ApprovalDecision, BreakRecord, RunView } from './api/types'
import { BreakList } from './components/BreakList'
import { RunPanel } from './components/RunPanel'

export default function App() {
  const [breaks, setBreaks] = useState<BreakRecord[]>([])
  const [selected, setSelected] = useState<BreakRecord>()
  const [run, setRun] = useState<RunView>()
  const [busy, setBusy] = useState(false)
  const [error, setError] = useState<string>()

  useEffect(() => {
    api
      .listBreaks()
      .then(setBreaks)
      .catch((e: Error) => setError(e.message))
  }, [])

  async function guarded(fn: () => Promise<void>) {
    setBusy(true)
    setError(undefined)
    try {
      await fn()
    } catch (e) {
      setError((e as Error).message)
    } finally {
      setBusy(false)
    }
  }

  const triage = (b: BreakRecord) =>
    guarded(async () => {
      setSelected(b)
      setRun(await api.startRun(b.break_id))
    })

  const decide = (d: ApprovalDecision) =>
    guarded(async () => {
      if (run) setRun(await api.decide(run.thread_id, d))
    })

  return (
    <main>
      <header>
        <h1>Settlement Desk Copilot</h1>
        <p>Northbridge Securities · settlement operations</p>
      </header>
      {error && <p role="alert">{error}</p>}
      <div className="layout">
        <BreakList breaks={breaks} selectedId={selected?.break_id} onSelect={triage} />
        {run && <RunPanel key={run.thread_id} run={run} onDecide={decide} busy={busy} />}
      </div>
    </main>
  )
}
