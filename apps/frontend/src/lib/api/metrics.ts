import { apiFetch } from './client'
import type { Metric, MetricCreateInput } from '../../types/metrics'
import type { PagedResult } from '../../types/paged'

export interface ListMetricsParams {
  startDate: string
  endDate: string
  name?: string
  page?: number
  size?: number
}

export function listMetrics(params: ListMetricsParams): Promise<PagedResult<Metric>> {
  const query = new URLSearchParams({
    start_date: params.startDate,
    end_date: params.endDate,
    page: String(params.page ?? 1),
    size: String(params.size ?? 20),
  })
  if (params.name) query.set('name', params.name)

  return apiFetch<PagedResult<Metric>>(`/metrics?${query.toString()}`)
}

export function createMetric(input: MetricCreateInput): Promise<Metric> {
  return apiFetch<Metric>('/metrics', {
    method: 'POST',
    body: JSON.stringify(input),
  })
}
