import { useEffect, useState } from 'react'
import { ApiError } from './client'

interface FetchState<T> {
  data: T | null
  error: ApiError | Error | null
  isLoading: boolean
}

/**
 * Hook minimo para GETs: ejecuta `fetcher` cuando cambian las `deps` y expone
 * data/error/isLoading. Para mutaciones, llama a apiFetch directamente.
 */
export function useApiQuery<T>(fetcher: () => Promise<T>, deps: unknown[]): FetchState<T> {
  const [state, setState] = useState<FetchState<T>>({
    data: null,
    error: null,
    isLoading: true,
  })

  useEffect(() => {
    let cancelled = false
    setState((prev) => ({ ...prev, isLoading: true, error: null }))

    fetcher()
      .then((data) => {
        if (!cancelled) setState({ data, error: null, isLoading: false })
      })
      .catch((error: ApiError | Error) => {
        if (!cancelled) setState({ data: null, error, isLoading: false })
      })

    return () => {
      cancelled = true
    }
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, deps)

  return state
}
