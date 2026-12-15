// Analytics values the client may send. Each is sent as the header `scpca-<key>`,
// which must also be in ANALYTICS_HEADERS in the API's common config (CORS).
// A header missing there blocks the whole browser request.
export const analyticsHeaderPrefix = 'scpca'
export const analyticsKeys = ['intent', 'page']
