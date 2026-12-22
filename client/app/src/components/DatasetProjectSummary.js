import React from 'react'
import { Box, Text } from 'grommet'
import { scpcaIntents } from 'config/scpcaHeaders'
import { ScPCAAnalyticsContextProvider } from 'contexts/ScPCAAnalyticsContext'
import { DatasetProjectCard } from 'components/DatasetProjectCard'
import { DatasetRemoveAllModal } from 'components/DatasetRemoveAllModal'

export const DatasetProjectSummary = ({ dataset, readOnly = false }) => {
  const projectKeys = Object.keys(dataset.data) || []
  const canRemoveAll = !readOnly && projectKeys.length > 0

  return (
    <Box margin={{ bottom: 'large' }}>
      <Box
        direction="row"
        border={{ side: 'bottom', color: 'border-black', size: 'small' }}
        margin={{ bottom: 'medium' }}
        pad={{ bottom: 'small' }}
        justify="between"
      >
        <Text serif size="large">
          Project Summary
        </Text>
        {canRemoveAll && (
          <Box>
            <ScPCAAnalyticsContextProvider
              intent={scpcaIntents.REMOVE_FROM_DATASET}
            >
              <DatasetRemoveAllModal />
            </ScPCAAnalyticsContextProvider>
          </Box>
        )}
      </Box>
      {projectKeys.sort().map((pId) => (
        <Box margin={{ bottom: 'large' }} key={pId}>
          <ScPCAAnalyticsContextProvider
            intent={scpcaIntents.REMOVE_FROM_DATASET}
          >
            <DatasetProjectCard
              dataset={dataset}
              projectId={pId}
              readOnly={readOnly}
            />
          </ScPCAAnalyticsContextProvider>
        </Box>
      ))}
    </Box>
  )
}

export default DatasetProjectSummary
