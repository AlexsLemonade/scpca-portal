import { apiRequest } from 'helpers/apiRequest'

export const filters = [
  'project__id',
  'id',
  'has_cite_seq_data',
  'scpca_sample_id',
  'technologies',
  'diagnosis',
  'subdiagnosis',
  'age',
  'age_timing',
  'sex',
  'disease_timing',
  'tissue_location',
  'treatment',
  'seq_units'
]

const samples = {
  get: (id) => apiRequest.get(`samples/${id}`),
  list: (query) => apiRequest.get('samples', { query })
}

export default samples
