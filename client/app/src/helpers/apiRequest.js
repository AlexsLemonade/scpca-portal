import { getAPIUrl } from 'helpers/getAPIUrl'
import { request } from 'helpers/request'

// request helpers for the ScPCA API

// Builds the API-specific headers from the request options.
// Currently the only supported option is `token`, sent as the `api-key` header.
const getHeaders = ({ token } = {}) => {
  const headers = {}

  if (token) {
    headers['api-key'] = token
  }

  return headers
}

export const apiRequest = {
  get: (endpoint, { query, ...options } = {}) =>
    request.get(getAPIUrl(endpoint, query), { headers: getHeaders(options) }),
  post: (endpoint, body, options = {}) =>
    request.post(getAPIUrl(endpoint), body, { headers: getHeaders(options) }),
  put: (endpoint, body, options = {}) =>
    request.put(getAPIUrl(endpoint), body, { headers: getHeaders(options) })
}

export default apiRequest
