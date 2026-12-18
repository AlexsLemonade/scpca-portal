import { apiRequest } from 'api/apiRequest'

const stats = {
  get: () => apiRequest.get('stats')
}

export default stats
