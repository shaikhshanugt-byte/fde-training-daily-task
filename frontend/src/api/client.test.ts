import { describe, expect, it, vi } from 'vitest'
import { api } from './client'

describe('api client', () => {
  it('POSTs a decision as JSON', async () => {
    const fetchMock = vi
      .spyOn(globalThis, 'fetch')
      .mockResolvedValue(new Response(JSON.stringify({ status: 'completed' })))
    await api.decide('t-1', { action: 'reject' })
    const [url, init] = fetchMock.mock.calls[0]
    expect(url).toBe('/api/runs/t-1/decision')
    expect(init?.method).toBe('POST')
    expect(JSON.parse(init?.body as string)).toEqual({ action: 'reject' })
  })

  it('throws on non-2xx responses', async () => {
    vi.spyOn(globalThis, 'fetch').mockResolvedValue(new Response('nope', { status: 500 }))
    await expect(api.listBreaks()).rejects.toThrow('500')
  })
})
