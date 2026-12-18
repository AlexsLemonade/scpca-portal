import { apiRequest } from 'api/apiRequest'

const datasets = {
  create: (body, options) => apiRequest.post('datasets', { ...options, body }),
  get: (id, options) => apiRequest.get(`datasets/${id}`, options), // token required for file downloads
  update: (body, options) =>
    apiRequest.put(`datasets/${body.id}`, { ...options, body })
}

export default datasets
