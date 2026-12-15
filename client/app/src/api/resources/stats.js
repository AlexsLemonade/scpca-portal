import { apiRequest } from 'helpers/apiRequest'

const stats = {
  get: () => apiRequest.get('stats')
}

export default stats
