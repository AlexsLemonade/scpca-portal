import { apiRequest } from 'helpers/apiRequest'

export const filters = [
  'id',
  'pi_name',
  'has_bulk_rna_seq',
  'title',
  'abstract',
  'technologies',
  'diagnoses',
  'seq_units',
  'disease_timings'
]

const projects = {
  get: (id) => apiRequest.get(`projects/${id}`),
  list: (query) => apiRequest.get('projects', { query })
}

export default projects
