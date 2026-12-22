import React, { useEffect, useState } from 'react'
import { Box, Tabs, Tab, Text } from 'grommet'
import { useRouter } from 'next/router'
import { useMyDataset } from 'hooks/useMyDataset'
import { useResponsive } from 'hooks/useResponsive'
import { CCDLDatasetDownloadModalContextProvider } from 'contexts/CCDLDatasetDownloadModalContext'
import { ProjectSamplesTableContextProvider } from 'contexts/ProjectSamplesTableContext'
import { ScPCAAnalyticsContextProvider } from 'contexts/ScPCAAnalyticsContext'
import { api } from 'api'
import { allModalities } from 'config/datasets'
import { scpcaIntents } from 'config/scpcaHeaders'
import { keys } from 'config/translations'
import { differenceArray } from 'helpers/differenceArray'
import { getReadable } from 'helpers/getReadable'
import { DatasetAddSamplesModal } from 'components/DatasetAddSamplesModal'
import { DetailsTable } from 'components/DetailsTable'
import { Link } from 'components/Link'
import { PageMeta } from 'components/PageMeta'
import { ProjectHeader } from 'components/ProjectHeader'
import { ProjectAbstractDetail } from 'components/ProjectAbstractDetail'
import { ProjectAdditionalProcessing } from 'components/ProjectAdditionalProcessing'
import { ProjectAdditionalRestrictions } from 'components/ProjectAdditionalRestrictions'
import { ProjectPublicationsDetail } from 'components/ProjectPublicationsDetail'
import { ProjectExternalAccessionsDetail } from 'components/ProjectExternalAccessionsDetail'
import { ProjectSamplesTable } from 'components/ProjectSamplesTable'
import { ProjectSamplesSummaryTable } from 'components/ProjectSamplesSummaryTable'

const Project = ({ project, ccdlDatasets }) => {
  const { myDataset, getMyDatasetProjectDataSamples } = useMyDataset()
  const { responsive } = useResponsive()

  const router = useRouter()
  const showSamples = router.asPath.indexOf('samples') !== -1
  const [activeIndex, setActiveIndex] = useState(showSamples ? 1 : 0)
  const onActive = (nextIndex) => setActiveIndex(nextIndex)

  const [disableAddToDatasetModal, setDisableAddToDatasetModal] =
    useState(false)

  const ccdlDataDatasets = ccdlDatasets.filter((d) => d.format !== 'METADATA')
  const ccdlMetadataDatasets = ccdlDatasets.filter(
    (d) => d.format === 'METADATA'
  )

  // Disable DatasetAddSamplesModal if all samples are added
  useEffect(() => {
    const datasetProjectData = getMyDatasetProjectDataSamples(project)
    const samplesLeft = allModalities
      .map((m) =>
        differenceArray(project.modality_samples[m], datasetProjectData[m])
      )
      .flat()

    setDisableAddToDatasetModal(samplesLeft.length === 0)
  }, [myDataset])

  if (!project) return '404'

  return (
    <>
      <PageMeta title={project.title} description={project.abstract} />
      <Box width="xlarge">
        <CCDLDatasetDownloadModalContextProvider
          project={project}
          datasets={ccdlDataDatasets}
        >
          <ProjectHeader project={project} />
        </CCDLDatasetDownloadModalContextProvider>
        <Box pad={{ vertical: 'large' }}>
          <Tabs activeIndex={activeIndex} onActive={onActive}>
            <Tab title="Project Details">
              <Box pad={{ vertical: 'large' }}>
                <DetailsTable
                  data={project}
                  order={[
                    {
                      label: 'Abstract',
                      value: (
                        <ProjectAbstractDetail abstract={project.abstract} />
                      )
                    },
                    {
                      label: 'Additional Processing',
                      value: (
                        <ProjectAdditionalProcessing
                          projectId={project.scpca_id}
                          additionalProcessing={project.additional_processing}
                          hasAdditionalDocumentation={
                            project.has_additional_documentation
                          }
                        />
                      )
                    },
                    {
                      label: 'Publications',
                      value:
                        project.publications.length > 0 ? (
                          <ProjectPublicationsDetail
                            publications={project.publications}
                          />
                        ) : (
                          ''
                        )
                    },
                    {
                      label: 'Also deposited under',
                      value:
                        project.external_accessions.length > 0 ? (
                          <ProjectExternalAccessionsDetail
                            externalAccessions={project.external_accessions}
                          />
                        ) : (
                          ''
                        )
                    },
                    {
                      label: 'DOI',
                      value:
                        project.publications.length > 0 ? (
                          <Text>
                            {project.publications.map((publication) => (
                              <Box key={publication.doi}>
                                <Link
                                  label={publication.doi}
                                  href={publication.doi_url}
                                />
                              </Box>
                            ))}
                          </Text>
                        ) : (
                          ''
                        )
                    },
                    {
                      label: 'Disease Timings',
                      value:
                        project.disease_timings.length > 0 ? (
                          <Text>{project.disease_timings.join(', ')}</Text>
                        ) : (
                          ''
                        )
                    },
                    {
                      accessorKey: 'sample_count',
                      label: getReadable('sample_count', keys)
                    },
                    {
                      accessorKey: 'human_readable_pi_name',
                      label: getReadable('human_readable_pi_name', keys)
                    },
                    {
                      label: 'Contact Information',
                      value:
                        project.contacts.length > 0
                          ? project.contacts.map((contact, i) => (
                              <Box
                                key={contact.email}
                                margin={{ top: i ? 'small' : 'none' }}
                              >
                                <Link
                                  label={`${contact.name} <${contact.email}>`}
                                  href={`mailto:${contact.email}`}
                                />
                              </Box>
                            ))
                          : ''
                    },
                    {
                      label: 'Additional Restrictions',
                      value: (
                        <ProjectAdditionalRestrictions
                          text={project.additional_restrictions || 'Pending'}
                        />
                      )
                    }
                  ]}
                />
              </Box>
              <Text size="large" weight="bold">
                Sample Summary
              </Text>
              <Box
                pad={{ vertical: 'medium' }}
                width={{ max: 'full' }}
                overflow="auto"
              >
                <Box direction="row" margin={{ bottom: 'small' }}>
                  <Text margin={{ right: 'xsmall' }} weight="bold">
                    Available Modalities:
                  </Text>
                  <Text>
                    {project.modalities.map((m) => getReadable(m)).join(', ')}
                  </Text>
                </Box>
                <ProjectSamplesSummaryTable summaries={project.summaries} />
              </Box>
            </Tab>
            <Tab title="Sample Details">
              <Box
                pad={{ vertical: 'medium' }}
                width={{ max: 'full' }}
                overflow="auto"
              >
                <CCDLDatasetDownloadModalContextProvider
                  project={project}
                  datasets={ccdlMetadataDatasets}
                >
                  <ProjectSamplesTableContextProvider
                    project={project}
                    samples={project.samples}
                    canAdd
                  >
                    <ProjectSamplesTable stickies={responsive(0, 3)}>
                      <Box
                        direction="row"
                        justify="end"
                        margin={{ vertical: 'medium' }}
                      >
                        <ScPCAAnalyticsContextProvider
                          intent={scpcaIntents.ADD_TO_DATASET}
                        >
                          <DatasetAddSamplesModal
                            project={project}
                            samples={project.samples}
                            disabled={disableAddToDatasetModal}
                          />
                        </ScPCAAnalyticsContextProvider>
                      </Box>
                    </ProjectSamplesTable>
                  </ProjectSamplesTableContextProvider>
                </CCDLDatasetDownloadModalContextProvider>
              </Box>
            </Tab>
          </Tabs>
        </Box>
      </Box>
    </>
  )
}

export const getServerSideProps = async ({ query }) => {
  const { scpca_id: projectId } = query

  const ccdlDatasetQuery = {
    ccdl_project_id: projectId,
    limit: 100
  }

  const [projectRequest, ccdlDatasetRequest] = await Promise.all([
    api.projects.get(projectId),
    api.ccdlDatasets.list(ccdlDatasetQuery)
  ])

  if (projectRequest.isOk && ccdlDatasetRequest.isOk) {
    const project = projectRequest.response
    const { results: ccdlDatasets } = ccdlDatasetRequest.response
    return {
      props: { project, ccdlDatasets }
    }
  }

  if (projectRequest.status === 404) {
    return { notFound: true }
  }

  return {
    props: {
      project: null,
      ccdlDatasets: null
    }
  }
}

export default Project
