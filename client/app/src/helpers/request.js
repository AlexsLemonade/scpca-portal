import fetch from 'isomorphic-unfetch'

const parseRequestResponse = async (response) => {
  try {
    return await response.json()
  } catch {
    return {}
  }
}

// browser/server safe request with standard pre-parsed responses
const send = async (url, { method, body, headers = {} }) => {
  const config = {
    method,
    headers: { 'content-type': 'application/json', ...headers }
  }

  if (body !== undefined) {
    config.body = JSON.stringify(body)
  }

  try {
    const response = await fetch(url, config)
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

export const request = {
  get: (url, { headers } = {}) => send(url, { method: 'GET', headers }),
  post: (url, body, { headers } = {}) =>
    send(url, { method: 'POST', body, headers }),
  put: (url, body, { headers } = {}) =>
    send(url, { method: 'PUT', body, headers })
}

export default request
