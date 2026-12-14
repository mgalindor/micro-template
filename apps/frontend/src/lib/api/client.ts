// Base de la API. Por defecto es relativa (/api): el mismo origen sirve el SPA y
// la API. VITE_API_BASE_URL (p. ej. https://mi-backend.up.railway.app/api) se usa
// cuando el front se despliega aparte; se fija en el build, no en .env.local.
const API_BASE_URL: string = (import.meta.env.VITE_API_BASE_URL || '/api').replace(/\/+$/, '')

export class ApiError extends Error {
  status: number
  title: string
  detail?: string

  constructor(status: number, title: string, detail?: string) {
    super(detail ?? title)
    this.status = status
    this.title = title
    this.detail = detail
  }
}

/**
 * Wrapper minimo sobre fetch: resuelve la base /api, serializa JSON y
 * traduce respuestas RFC 7807 (application/problem+json) a ApiError.
 */
export async function apiFetch<T>(path: string, init?: RequestInit): Promise<T> {
  const response = await fetch(`${API_BASE_URL}${path}`, {
    ...init,
    headers: {
      'Content-Type': 'application/json',
      ...init?.headers,
    },
  })

  if (!response.ok) {
    const problem = await response.json().catch(() => null)
    throw new ApiError(
      response.status,
      problem?.title ?? response.statusText,
      problem?.detail,
    )
  }

  if (response.status === 204) {
    return undefined as T
  }

  return (await response.json()) as T
}
