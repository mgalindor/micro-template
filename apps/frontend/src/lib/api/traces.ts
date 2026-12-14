import { apiFetch } from './client'
import type { Trace } from '../../types/traces'
import type { PagedResult } from '../../types/paged'

export function findTraceById(
  traceId: string,
  page = 1,
  size = 20,
): Promise<PagedResult<Trace>> {
  const query = new URLSearchParams({ page: String(page), size: String(size) })
  return apiFetch<PagedResult<Trace>>(`/traces/${encodeURIComponent(traceId)}?${query.toString()}`)
}
