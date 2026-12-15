import { apiRequest } from 'helpers/apiRequest'

const options = {
  projects: {
    get: () => apiRequest.get('project-options')
  }
}

export default options
