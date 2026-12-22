// Header keys the client may send to the API. Each is sent as the header `scpca-<key>`,
// which must also be in ANALYTICS_HEADERS in the API's common config (CORS).
// A header missing there blocks the whole browser request, so other keys are dropped.
export const scpcaHeaderPrefix = 'scpca'
export const scpcaHeaderKeys = ['intent', 'page']

// The user action an API request is made for, sent as the `intent` header
export const scpcaIntents = {
  DOWNLOAD: 'DOWNLOAD',
  COPY_LINK: 'COPY_LINK',
  ADD_TO_DATASET: 'ADD_TO_DATASET',
  MOVE_TO_DATASET: 'MOVE_TO_DATASET',
  REMOVE_FROM_DATASET: 'REMOVE_FROM_DATASET',
  SAVE_DATASET: 'SAVE_DATASET',
  PROCESS_DATASET: 'PROCESS_DATASET',
  REGENERATE_DATASET: 'REGENERATE_DATASET'
}

// Route pathnames mapped to the `page` header (unlisted routes send none)
export const scpcaPages = {
  '/projects': 'browse',
  '/projects/[scpca_id]': 'project_details',
  '/portal-wide': 'portal_wide',
  '/download': 'my_dataset',
  '/download/[project_id]': 'my_dataset_project',
  '/datasets/[dataset_id]': 'dataset_details',
  '/datasets/[dataset_id]/[project_id]': 'dataset_project_details'
}
