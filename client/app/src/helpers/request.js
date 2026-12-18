const defaultHeaders = { 'content-type': 'application/json' }

const parseRequestResponse = async (response) => {
  try {
    return await response.json()
  } catch {
    return {}
  }
}

// browser/server safe JSON request with standard pre-parsed responses
// the config is passed to fetch, with the default headers overridden by config.headers
// and the body serialized to JSON
export const request = async (url, { body, headers, ...options } = {}) => {
  // Headers keys are case-insensitive, so `Content-Type` overrides `content-type`
  const fetchHeaders = new Headers(defaultHeaders)
  new Headers(headers).forEach((value, key) => fetchHeaders.set(key, value))

  const fetchConfig = { ...options, headers: fetchHeaders }

  if (body !== undefined) {
    fetchConfig.body = JSON.stringify(body)
  }

  try {
    const response = await fetch(url, fetchConfig)
    return {
      isOk: response.ok,
      status: response.status,
      response: await parseRequestResponse(response)
    }
  } catch (e) {
    return {
      isOk: false,
      status: e.status,
      error: e
    }
  }
}

export default request
