import React, { useEffect, useState } from 'react'
import { useResponsive } from 'hooks/useResponsive'
import { config } from 'config'
import { scpcaIntents } from 'config/scpcaHeaders'
import { keys } from 'config/translations'
import { Box, Grid, Text } from 'grommet'
import { useMyDataset } from 'hooks/useMyDataset'
import { ScPCAAnalyticsContextProvider } from 'contexts/ScPCAAnalyticsContext'
import { capitalize } from 'helpers/capitalize'
import { getReadable } from 'helpers/getReadable'
import { Badge } from 'components/Badge'
import { CCDLDatasetDownloadModal } from 'components/CCDLDatasetDownloadModal'
import { DatasetAddProjectModal } from 'components/DatasetAddProjectModal'
import { InfoText } from 'components/InfoText'
import { InfoViewMyDataset } from 'components/InfoViewMyDataset'
import { Link } from 'components/Link'
import { Pill } from 'components/Pill'
import { WarningText } from 'components/WarningText'

export const ProjectHeader = ({ project, linked = false }) => {
  const { myDataset, hasMyDatasetRemainingProjectSamples } = useMyDataset()
  const { responsive } = useResponsive()

  const hasUnavailableSample = Number(project.unavailable_samples_count) !== 0
  const unavailableSampleCountText =
    Number(project.unavailable_samples_count) > 1 ? 'samples' : 'sample'

  const [hasRemainingSamples, setHasRemainingSamples] = useState(false)
  useEffect(() => {
    setHasRemainingSamples(hasMyDatasetRemainingProjectSamples(project))
  }, [myDataset])

  return (
    <Box pad={responsive({ horizontal: 'medium' })}>
      <Box
        direction={responsive('column', 'row')}
        align="start"
        justifyContents="between"
        margin={{ bottom: responsive('medium', 'large') }}
      >
        <Box flex="shrink" gap="small" pad={{ right: 'medium' }}>
          <Badge badge="Number" label={project.scpca_id} />
          {linked ? (
            <Link href={`/projects/${project.scpca_id}`}>
              <Text weight="bold" color="brand" size="large">
                {project.title}
              </Text>
            </Link>
          ) : (
            <Text weight="bold" color="brand" size="large">
              {project.title}
            </Text>
          )}
          {myDataset.data[project.scpca_id] && hasRemainingSamples && (
            <Box margin={{ top: 'medium' }}>
              <InfoViewMyDataset />
            </Box>
          )}
        </Box>
        <Box
          gap="small"
          align="end"
          width={{ min: '0px' }}
          flex="grow"
          pad={{ top: responsive('medium', 'none') }}
        >
          <Box align="center" gap="small">
            <ScPCAAnalyticsContextProvider intent={scpcaIntents.ADD_TO_DATASET}>
              <DatasetAddProjectModal project={project} />
            </ScPCAAnalyticsContextProvider>
            <CCDLDatasetDownloadModal label="Download Now" secondary />
            {project.has_bulk_rna_seq && (
              <Pill
                label={`Includes ${getReadable('has_bulk_rna_seq', keys)}`}
              />
            )}
          </Box>
        </Box>
      </Box>
      <Grid
        columns={responsive('1', '1/3')}
        gap={responsive('medium')}
        align="center"
      >
        <Badge
          badge="Samples"
          label={`${project.downloadable_sample_count} Downloadable Samples`}
        />
        <Box align={responsive('start', 'center')}>
          <Badge
            badge="SeqUnit"
            label={project.seq_units
              .map((su) => capitalize(su || ''))
              .join(', ')}
          />
        </Box>
        <Box align={responsive('start', 'end')}>
          <Badge
            badge="Kit"
            label={project.technologies
              .map((technology) => getReadable(technology))
              .join(', ')}
          />
        </Box>
      </Grid>

      {hasUnavailableSample && (
        <Box
          border={{ side: 'top' }}
          margin={{ top: 'medium' }}
          pad={{ top: 'medium', bottom: 'small' }}
        >
          <InfoText
            label={`${project.unavailable_samples_count} more ${unavailableSampleCountText} will be made available soon`}
          />
        </Box>
      )}

      {project.has_multiplexed_data && (
        <Box
          border={!hasUnavailableSample ? { side: 'top' } : false}
          margin={{ top: 'medium' }}
          pad={!hasUnavailableSample ? { top: 'medium' } : ''}
        >
          <WarningText
            lineBreak={false}
            text={`${
              project.multiplexed_sample_count || 'N/A'
            } samples are multiplexed.`}
            link={config.links.how_processed_multiplexed}
            linkLabel="Learn more"
            iconMargin="0"
          />
        </Box>
      )}
    </Box>
  )
}

export default ProjectHeader
