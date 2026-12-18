// Header keys the client may send to the API. Each is sent as the header `scpca-<key>`,
// which must also be in ANALYTICS_HEADERS in the API's common config (CORS).
// A header missing there blocks the whole browser request, so other keys are dropped.
export const scpcaHeaderPrefix = 'scpca'
export const scpcaHeaderKeys = ['intent', 'page']
