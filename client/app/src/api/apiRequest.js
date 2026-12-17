import { analyticsHeaderPrefix, analyticsKeys } from 'config/analytics'
import { getAPIUrl } from 'helpers/getAPIUrl'
import { request } from 'helpers/request'

// request helpers for the ScPCA API

// Builds the API-specific headers from the request options:
// - `token` is sent as the `api-key` header
// - each known `analytics` value is sent as the header `scpca-<key>` (see config/analytics)
//   (keys not in analyticsKeys, and empty values, are left out)
const getHeaders = ({ token, analytics = {} } = {}) => {
  const headers = {}

  if (token) {
    headers['api-key'] = token
  }

  for (const key of analyticsKeys) {
    if (analytics[key]) {
      headers[`${analyticsHeaderPrefix}-${key}`] = analytics[key]
    }
  }

  return headers
}

export const apiRequest = {
  get: (endpoint, { query, token, analytics } = {}) =>
    request(getAPIUrl(endpoint, query), {
      method: 'GET',
      headers: getHeaders({ token, analytics })
    }),
  post: (endpoint, body, { token, analytics } = {}) =>
    request(getAPIUrl(endpoint), {
      method: 'POST',
      body,
      headers: getHeaders({ token, analytics })
    }),
  put: (endpoint, body, { token, analytics } = {}) =>
    request(getAPIUrl(endpoint), {
      method: 'PUT',
      body,
      headers: getHeaders({ token, analytics })
    })
}

export default apiRequest
