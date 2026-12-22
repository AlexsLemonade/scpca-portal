import React, { createContext } from 'react'

export const ScPCAAnalyticsContext = createContext({})

/**
 * This context sets the intent for API requests made by its children (read via useScPCAAnalytics).
 *
 * e.g., The provider may be used as follows:
 * <ScPCAAnalyticsContextProvider intent={scpcaIntents.ADD_TO_DATASET}>
 *   <DatasetAddProjectModal project={project} />  // Wrap a single action component
 * </ScPCAAnalyticsContextProvider>
 */
export const ScPCAAnalyticsContextProvider = ({ intent, children }) => (
  <ScPCAAnalyticsContext.Provider value={{ intent }}>
    {children}
  </ScPCAAnalyticsContext.Provider>
)
