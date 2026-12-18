import { apiRequest } from 'api/apiRequest'

const apiToken = {
  create: (body) => apiRequest.post('tokens', { body }),
  get: (id) => apiRequest.get(`tokens/${id}`),
  update: (body) => apiRequest.put(`tokens/${body.id}`, { body })
}

export default apiToken
