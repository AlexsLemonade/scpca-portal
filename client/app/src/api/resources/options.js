import { apiRequest } from 'api/apiRequest'

const options = {
  projects: {
    get: () => apiRequest.get('project-options')
  }
}

export default options
