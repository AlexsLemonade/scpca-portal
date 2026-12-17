import { apiRequest } from 'api/apiRequest'

const datasets = {
  create: (body, options) => apiRequest.post('datasets', { ...options, body }),
  get: (id, options) => apiRequest.get(`datasets/${id}`, options), // token required for file downloads
  update: (id, body, options) =>
    apiRequest.put(`datasets/${id}`, { ...options, body })
}

export default datasets
