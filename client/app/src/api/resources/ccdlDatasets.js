import { apiRequest } from 'helpers/apiRequest'

const ccdlDatasets = {
  get: (id, { token, analytics } = {}) =>
    apiRequest.get(`ccdl-datasets/${id}`, { token, analytics }), // token required for file downloads
  list: (query) => apiRequest.get('ccdl-datasets', { query })
}

export default ccdlDatasets
