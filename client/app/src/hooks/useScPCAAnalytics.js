import { useContext } from 'react'
import { useRouter } from 'next/router'
import { ScPCAAnalyticsContext } from 'contexts/ScPCAAnalyticsContext'
import { scpcaPages } from 'config/scpcaHeaders'

// Returns scpcaHeaders (page from the route, intent from the nearest provider)
// Spread first into a request's headers so the call's own headers take priority
export const useScPCAAnalytics = () => {
  const { intent } = useContext(ScPCAAnalyticsContext)
  const { pathname } = useRouter()

  const scpcaHeaders = { page: scpcaPages[pathname], intent }

  return { scpcaHeaders }
}
