import { apiFetch } from './client'

export interface AppInfo {
  name: string
  version: string
}

export function getInfo(): Promise<AppInfo> {
  return apiFetch<AppInfo>('/info')
}
