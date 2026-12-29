import type { ApprovalDecision, BreakRecord, RunView } from './types'

const BASE = import.meta.env.VITE_API_BASE ?? '/api'

async function request<T>(path: string, init?: RequestInit): Promise<T> {
  const res = await fetch(`${BASE}${path}`, {
    headers: { 'Content-Type': 'application/json' },
    ...init,
  })
  if (!res.ok) {
    throw new Error(`${init?.method ?? 'GET'} ${path} failed: ${res.status}`)
  }
  return (await res.json()) as T
}

export const api = {
  health: () => request<{ status: string; version: string }>('/health'),
  listBreaks: () => request<BreakRecord[]>('/breaks'),
  startRun: (breakId: string) =>
    request<RunView>(`/breaks/${encodeURIComponent(breakId)}/runs`, { method: 'POST' }),
  decide: (threadId: string, decision: ApprovalDecision) =>
    request<RunView>(`/runs/${encodeURIComponent(threadId)}/decision`, {
      method: 'POST',
      body: JSON.stringify(decision),
    }),
}
