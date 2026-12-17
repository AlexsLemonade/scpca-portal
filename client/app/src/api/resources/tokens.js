import { apiRequest } from 'api/apiRequest'

const apiToken = {
  create: (body) => apiRequest.post('tokens', { body }),
  get: (id) => apiRequest.get(`tokens/${id}`),
  update: (id, body) => apiRequest.put(`tokens/${id}`, { body })
}

export default apiToken
