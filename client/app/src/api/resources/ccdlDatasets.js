import { apiRequest } from 'api/apiRequest'

const ccdlDatasets = {
  get: (id, options) => apiRequest.get(`ccdl-datasets/${id}`, options), // token required for file downloads
  list: (query) => apiRequest.get('ccdl-datasets', { query })
}

export default ccdlDatasets
