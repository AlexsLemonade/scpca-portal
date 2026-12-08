from scpca_portal.enums import CCDLDatasetNames, DatasetFormats


class Event:
    RESOURCE_TYPE = "CCDLDataset"
    ENDPOINT_ROOT = "/ccdl-datasets/"

    class Client:
        REQUEST_HEADERS = {
            "ScPCA-Button_Name": "Download Now",
            "ScPCA-Page-Name": "Browse",
        }

        class DatasetProject:
            class SingleCellExperiment:
                INSTANCE_DIMENSION = {
                    ("Format", DatasetFormats.SINGLE_CELL_EXPERIMENT.value),
                    ("CcdlName", CCDLDatasetNames.SINGLE_CELL_SINGLE_CELL_EXPERIMENT.value),
                    ("IsMerged", "false"),
                    ("IsPortalWide", "false"),
                    ("ProjectId", "SCPCP999990"),
                    ("HasPublications", "true"),
                }
                REQUEST_DIMENSION_KEYS = {("ButtonName", "Download Now"), ("PageName", "Browse")}
                ALL_DIMENSIONS = INSTANCE_DIMENSION | REQUEST_DIMENSION_KEYS

            class SingleCellExperimentMerged:
                INSTANCE_DIMENSION = {
                    ("Format", DatasetFormats.SINGLE_CELL_EXPERIMENT.value),
                    ("CcdlName", CCDLDatasetNames.SINGLE_CELL_SINGLE_CELL_EXPERIMENT_MERGED.value),
                    ("IsMerged", "true"),
                    ("IsPortalWide", "false"),
                    ("ProjectId", "SCPCP999990"),
                    ("HasPublications", "true"),
                }
                REQUEST_DIMENSION_KEYS = {("ButtonName", "Download Now"), ("PageName", "Browse")}
                ALL_DIMENSIONS = INSTANCE_DIMENSION | REQUEST_DIMENSION_KEYS

            class AnnData:
                INSTANCE_DIMENSION = {
                    ("Format", DatasetFormats.ANN_DATA.value),
                    ("CcdlName", CCDLDatasetNames.SINGLE_CELL_ANN_DATA.value),
                    ("IsMerged", "false"),
                    ("IsPortalWide", "false"),
                    ("ProjectId", "SCPCP999990"),
                    ("HasPublications", "true"),
                }
                REQUEST_DIMENSION_KEYS = {("ButtonName", "Download Now"), ("PageName", "Browse")}
                ALL_DIMENSIONS = INSTANCE_DIMENSION | REQUEST_DIMENSION_KEYS

            class AnnDataMerged:
                INSTANCE_DIMENSION = {
                    ("Format", DatasetFormats.ANN_DATA.value),
                    ("CcdlName", CCDLDatasetNames.SINGLE_CELL_ANN_DATA_MERGED.value),
                    ("IsMerged", "true"),
                    ("IsPortalWide", "false"),
                    ("ProjectId", "SCPCP999990"),
                    ("HasPublications", "true"),
                }
                REQUEST_DIMENSION_KEYS = {("ButtonName", "Download Now"), ("PageName", "Browse")}
                ALL_DIMENSIONS = INSTANCE_DIMENSION | REQUEST_DIMENSION_KEYS

            class Spatial:
                INSTANCE_DIMENSION = {
                    ("Format", DatasetFormats.SINGLE_CELL_EXPERIMENT.value),
                    ("CcdlName", CCDLDatasetNames.SPATIAL_SPATIAL_SPACERANGER.value),
                    ("IsMerged", "false"),
                    ("IsPortalWide", "false"),
                    ("ProjectId", "SCPCP999990"),
                    ("HasPublications", "true"),
                }
                REQUEST_DIMENSION_KEYS = {("ButtonName", "Download Now"), ("PageName", "Browse")}
                ALL_DIMENSIONS = INSTANCE_DIMENSION | REQUEST_DIMENSION_KEYS

        class DatasetPortalWide:
            class SingleCellExperiment:
                INSTANCE_DIMENSION = {
                    ("Format", DatasetFormats.SINGLE_CELL_EXPERIMENT.value),
                    ("CcdlName", CCDLDatasetNames.SINGLE_CELL_SINGLE_CELL_EXPERIMENT.value),
                    ("IsMerged", "false"),
                    ("IsPortalWide", "true"),
                    ("HasPublications", "true"),
                }
                REQUEST_DIMENSION_KEYS = {("ButtonName", "Download Now"), ("PageName", "Browse")}
                ALL_DIMENSIONS = INSTANCE_DIMENSION | REQUEST_DIMENSION_KEYS

            class SingleCellExperimentMerged:
                INSTANCE_DIMENSION = {
                    ("Format", DatasetFormats.SINGLE_CELL_EXPERIMENT.value),
                    ("CcdlName", CCDLDatasetNames.SINGLE_CELL_SINGLE_CELL_EXPERIMENT_MERGED.value),
                    ("IsMerged", "true"),
                    ("IsPortalWide", "true"),
                    ("HasPublications", "true"),
                }
                REQUEST_DIMENSION_KEYS = {("ButtonName", "Download Now"), ("PageName", "Browse")}
                ALL_DIMENSIONS = INSTANCE_DIMENSION | REQUEST_DIMENSION_KEYS

            class AnnData:
                INSTANCE_DIMENSION = {
                    ("Format", DatasetFormats.ANN_DATA.value),
                    ("CcdlName", CCDLDatasetNames.SINGLE_CELL_ANN_DATA.value),
                    ("IsMerged", "false"),
                    ("IsPortalWide", "true"),
                    ("HasPublications", "true"),
                }
                REQUEST_DIMENSION_KEYS = {("ButtonName", "Download Now"), ("PageName", "Browse")}
                ALL_DIMENSIONS = INSTANCE_DIMENSION | REQUEST_DIMENSION_KEYS

            class AnnDataMerged:
                INSTANCE_DIMENSION = {
                    ("Format", DatasetFormats.ANN_DATA.value),
                    ("CcdlName", CCDLDatasetNames.SINGLE_CELL_ANN_DATA_MERGED.value),
                    ("IsMerged", "true"),
                    ("IsPortalWide", "true"),
                    ("HasPublications", "true"),
                }
                REQUEST_DIMENSION_KEYS = {("ButtonName", "Download Now"), ("PageName", "Browse")}
                ALL_DIMENSIONS = INSTANCE_DIMENSION | REQUEST_DIMENSION_KEYS

            class Spatial:
                INSTANCE_DIMENSION = {
                    ("Format", DatasetFormats.SINGLE_CELL_EXPERIMENT.value),
                    ("CcdlName", CCDLDatasetNames.SPATIAL_SPATIAL_SPACERANGER.value),
                    ("IsMerged", "false"),
                    ("IsPortalWide", "true"),
                    ("HasPublications", "true"),
                }
                REQUEST_DIMENSION_KEYS = {("ButtonName", "Download Now"), ("PageName", "Browse")}
                ALL_DIMENSIONS = INSTANCE_DIMENSION | REQUEST_DIMENSION_KEYS

            class AllMetadata:
                INSTANCE_DIMENSION = {
                    ("Format", DatasetFormats.METADATA.value),
                    ("CcdlName", CCDLDatasetNames.ALL_METADATA.value),
                    ("IsMerged", "false"),
                    ("IsPortalWide", "true"),
                    ("HasPublications", "true"),
                }
                REQUEST_DIMENSION_KEYS = {("ButtonName", "Download Now"), ("PageName", "Browse")}
                ALL_DIMENSIONS = INSTANCE_DIMENSION | REQUEST_DIMENSION_KEYS

    class NonClient:
        pass
