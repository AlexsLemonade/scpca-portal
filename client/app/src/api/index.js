import ccdlDatasets from './resources/ccdlDatasets'
import datasets from './resources/datasets'
import projects from './resources/projects'
import samples from './resources/samples'
import tokens from './resources/tokens'
import options from './resources/options'
import stats from './resources/stats'

// TODO: Extend this into a factory (e.g. `createAPI(defaults)`) once there's a caller
// that needs default values, such as the analytics hook in #2183.
export const api = {
  ccdlDatasets,
  datasets,
  projects,
  samples,
  tokens,
  options,
  stats
}

export default api
