// Analytics values the client may send. Each is sent as the header `scpca-<key>`,
// which must also be in ANALYTICS_HEADERS in the API's common config (CORS).
// A header missing there blocks the whole browser request.
export const analyticsHeaderPrefix = 'scpca'
export const analyticsKeys = ['intent', 'page']

// Only these resource methods accept analytics (as `{ token, analytics }`, their last argument):
// datasets.create, datasets.get, datasets.update and ccdlDatasets.get.
// If and when we decide to extend analytics to other resources, `analytics` should be added
// to the resource method in api/resources and passed through to apiRequest,
// as is done with the methods above.
