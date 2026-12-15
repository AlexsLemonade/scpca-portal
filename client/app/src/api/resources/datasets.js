import { apiRequest } from 'helpers/apiRequest'

const datasets = {
  create: (body, authorization) =>
    apiRequest.post('datasets', body, { token: authorization }),
  get: (id, authorization) =>
    apiRequest.get(`datasets/${id}`, { token: authorization }), // token required for file downloads
  update: (id, body, authorization) =>
    apiRequest.put(`datasets/${id}`, body, { token: authorization })
}

export default datasets
