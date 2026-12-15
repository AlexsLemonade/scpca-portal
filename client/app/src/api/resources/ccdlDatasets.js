import { apiRequest } from 'helpers/apiRequest'

const ccdlDatasets = {
  get: (id, authorization) =>
    apiRequest.get(`ccdl-datasets/${id}`, { token: authorization }), // token required for file downloads
  list: (query) => apiRequest.get('ccdl-datasets', { query })
}

export default ccdlDatasets
