import { apiRequest } from 'helpers/apiRequest'

const datasets = {
  create: (body, { token, analytics } = {}) =>
    apiRequest.post('datasets', body, { token, analytics }),
  get: (id, { token, analytics } = {}) =>
    apiRequest.get(`datasets/${id}`, { token, analytics }), // token required for file downloads
  update: (id, body, { token, analytics } = {}) =>
    apiRequest.put(`datasets/${id}`, body, { token, analytics })
}

export default datasets
