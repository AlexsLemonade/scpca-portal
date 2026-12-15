import { apiRequest } from 'helpers/apiRequest'

const apiToken = {
  create: (token) => apiRequest.post('tokens', token),
  get: (id) => apiRequest.get(`tokens/${id}`),
  update: (id, token) => apiRequest.put(`tokens/${id}`, token)
}

export default apiToken
