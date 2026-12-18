import { scpcaHeaderKeys, scpcaHeaderPrefix } from 'config/scpcaHeaders'
import { getAPIUrl } from 'helpers/getAPIUrl'
import { request } from 'helpers/request'

// Request helpers for the ScPCA API: apiRequest.get, apiRequest.post and apiRequest.put.
// Each takes the endpoint (relative to the API path, e.g. `datasets/${id}`) and an
// optional `options` object, all of whose keys are optional:
// - query: an object of search params added to the URL (e.g. `{ limit: 10 }`)
// - body: the request body, as an object (serialized to JSON by helpers/request)
// - headers: an object of API headers (e.g. `{ token, intent, page }`), built by getHeaders below
// e.g. apiRequest.put(`datasets/${id}`, { body: dataset, headers: { token, intent } })
// Returns the helpers/request response: `{ isOk, status, response }` or `{ isOk, status, error }`.

// Builds the API headers from `options.headers`:
// - `token` is sent as the `api-key` header
// - every other key is sent as the header `scpca-<key>` (see config/scpcaHeaders)
//   (keys not in scpcaHeaderKeys, and empty values, are left out)
const getHeaders = ({ token, ...scpcaHeaders } = {}) => {
  const headers = {}

  if (token) {
    headers['api-key'] = token
  }

  for (const [key, value] of Object.entries(scpcaHeaders)) {
    if (value && scpcaHeaderKeys.includes(key)) {
      headers[`${scpcaHeaderPrefix}-${key}`] = value
    }
  }

  return headers
}

const send = (method, endpoint, { query, body, headers } = {}) =>
  request(getAPIUrl(endpoint, query), {
    method,
    body,
    headers: getHeaders(headers)
  })

export const apiRequest = {
  get: (endpoint, options) => send('GET', endpoint, options),
  post: (endpoint, options) => send('POST', endpoint, options),
  put: (endpoint, options) => send('PUT', endpoint, options)
}

export default apiRequest
