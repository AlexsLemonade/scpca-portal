from django.conf import settings
from django.core.management import call_command
from django.test import RequestFactory, TestCase

from scpca_portal import loader, metadata_parser
from scpca_portal.models import CCDLDataset, Event
from scpca_portal.test import expected_values as test_data
from scpca_portal.test.expected_values import EventCCDLDataset as test_event_data


class TestEvent(TestCase):
    @classmethod
    def setUpTestData(cls):
        bucket = settings.AWS_S3_INPUT_BUCKET_NAME
        call_command("sync_original_files", bucket=bucket)

        loader.download_projects_metadata()
        project_ids = metadata_parser.get_projects_metadata_ids(bucket=bucket)

        loader.download_projects_related_metadata(project_ids)
        for project_metadata in metadata_parser.load_projects_metadata(project_ids):
            loader.create_project(
                project_metadata,
                submitter_whitelist={"scpca"},
                input_bucket_name=bucket,
                reload_existing=True,
            )

    def setUp(self):
        self.resource_type = test_event_data.RESOURCE_TYPE
        self.factory = RequestFactory()

    def get_request(
        self,
        dataset_id: str,
        *,
        endpoint: str = test_event_data.RESOURCE_TYPE,
        headers: dict = test_event_data.Client.REQUEST_HEADERS,
    ):
        """
        A helper method to create a HTTP request object.
        """
        return self.factory.get(f"{endpoint}{dataset_id}/", headers={**headers})

    def test_create_client_event_ccdl_dataset_single_cell_experiment_project(self):
        dataset_data = test_data.CCDLDatasetSingleCellSingleCellExperimentSCPCP999990
        dataset, _ = CCDLDataset.get_or_find(dataset_data.CCDL_NAME, dataset_data.PROJECT_ID)
        dataset.save()

        request = self.get_request(dataset.id)
        event = Event.create_event(dataset, request)

        self.assertEqual(event.resource_type, self.resource_type)
        self.assertEqual(event.resource_id, dataset.id)
        # Verify all dimension key-value
        expected_dimensions = (
            test_event_data.Client.DatasetProject.SingleCellExperiment.ALL_DIMENSIONS
        )
        actual_dimensions = set(event.dimensions.values_list("key", "value"))
        self.assertEqual(actual_dimensions, expected_dimensions)

    def test_create_client_event_ccdl_dataset_single_cell_experiment_project_merged(self):
        dataset_data = test_data.CCDLDatasetSingleCellSingleCellExperimentMergedSCPCP999990
        dataset, _ = CCDLDataset.get_or_find(dataset_data.CCDL_NAME, dataset_data.PROJECT_ID)
        dataset.save()

        request = self.get_request(dataset.id)
        event = Event.create_event(dataset, request)

        self.assertEqual(event.resource_type, self.resource_type)
        self.assertEqual(event.resource_id, dataset.id)
        # Verify all dimension key-value
        expected_dimensions = (
            test_event_data.Client.DatasetProject.SingleCellExperiment.ALL_DIMENSIONS
        )
        actual_dimensions = set(event.dimensions.values_list("key", "value"))
        self.assertEqual(actual_dimensions, expected_dimensions)

    def test_create_client_event_ccdl_dataset_ann_data_project(self):
        dataset_data = test_data.CCDLDatasetSingleCellAnndataSCPCP999990
        dataset, _ = CCDLDataset.get_or_find(dataset_data.CCDL_NAME, dataset_data.PROJECT_ID)
        dataset.save()

        request = self.get_request(dataset.id)
        event = Event.create_event(dataset, request)

        self.assertEqual(event.resource_type, self.resource_type)
        self.assertEqual(event.resource_id, dataset.id)
        # Verify all dimension key-value
        expected_dimensions = test_event_data.Client.DatasetProject.AnnData.ALL_DIMENSIONS
        actual_dimensions = set(event.dimensions.values_list("key", "value"))
        self.assertEqual(actual_dimensions, expected_dimensions)

    def test_create_client_event_ccdl_dataset_ann_data_project_merged(self):
        dataset_data = test_data.CCDLDatasetSingleCellAnndataMergedSCPCP999990
        dataset, _ = CCDLDataset.get_or_find(dataset_data.CCDL_NAME, dataset_data.PROJECT_ID)
        dataset.save()

        request = self.get_request(dataset.id)
        event = Event.create_event(dataset, request)

        self.assertEqual(event.resource_type, self.resource_type)
        self.assertEqual(event.resource_id, dataset.id)
        # Verify all dimension key-value
        expected_dimensions = test_event_data.Client.DatasetProject.AnnDataMerged.ALL_DIMENSIONS
        actual_dimensions = set(event.dimensions.values_list("key", "value"))
        self.assertEqual(actual_dimensions, expected_dimensions)

    def test_create_client_event_ccdl_dataset_spatial_project(self):
        dataset_data = test_data.CCDLDatasetSpatialSpatialSpacerangerSCPCP999990
        dataset, _ = CCDLDataset.get_or_find(dataset_data.CCDL_NAME, dataset_data.PROJECT_ID)
        dataset.save()

        request = self.get_request(dataset.id)
        event = Event.create_event(dataset, request)

        self.assertEqual(event.resource_type, self.resource_type)
        self.assertEqual(event.resource_id, dataset.id)
        # Verify all dimension key-value
        expected_dimensions = test_event_data.Client.DatasetProject.Spatial.ALL_DIMENSIONS
        actual_dimensions = set(event.dimensions.values_list("key", "value"))
        self.assertEqual(actual_dimensions, expected_dimensions)

    def test_create_client_event_ccdl_dataset_single_cell_experiment_portal_wide(self):
        dataset_data = test_data.CCDLDatasetSingleCellSingleCellExperiment
        dataset, _ = CCDLDataset.get_or_find(dataset_data.CCDL_NAME)
        dataset.save()

        request = self.get_request(dataset.id)
        event = Event.create_event(dataset, request)

        self.assertEqual(event.resource_type, self.resource_type)
        self.assertEqual(event.resource_id, dataset.id)
        # Verify all dimension key-value
        expected_dimensions = (
            test_event_data.Client.DatasetPortalWide.SingleCellExperiment.ALL_DIMENSIONS
        )
        actual_dimensions = set(event.dimensions.values_list("key", "value"))
        self.assertEqual(actual_dimensions, expected_dimensions)

    def test_create_client_event_ccdl_dataset_single_cell_experiment_merged_portal_wide(self):
        dataset_data = test_data.CCDLDatasetSingleCellSingleCellExperimentMerged
        dataset, _ = CCDLDataset.get_or_find(dataset_data.CCDL_NAME)
        dataset.save()

        request = self.get_request(dataset.id)
        event = Event.create_event(dataset, request)

        self.assertEqual(event.resource_type, self.resource_type)
        self.assertEqual(event.resource_id, dataset.id)
        # Verify all dimension key-value
        expected_dimensions = (
            test_event_data.Client.DatasetPortalWide.SingleCellExperimentMerged.ALL_DIMENSIONS
        )
        actual_dimensions = set(event.dimensions.values_list("key", "value"))
        self.assertEqual(actual_dimensions, expected_dimensions)

    def test_create_client_event_ccdl_dataset_ann_data_portal_wide(self):
        dataset_data = test_data.CCDLDatasetSingleCellAnndata
        dataset, _ = CCDLDataset.get_or_find(dataset_data.CCDL_NAME)
        dataset.save()

        request = self.get_request(dataset.id)
        event = Event.create_event(dataset, request)

        self.assertEqual(event.resource_type, self.resource_type)
        self.assertEqual(event.resource_id, dataset.id)
        # Verify all dimension key-value
        expected_dimensions = test_event_data.Client.DatasetPortalWide.AnnData.ALL_DIMENSIONS
        actual_dimensions = set(event.dimensions.values_list("key", "value"))
        self.assertEqual(actual_dimensions, expected_dimensions)

    def test_create_client_event_ccdl_dataset_ann_data_merged_portal_wide(self):
        dataset_data = test_data.CCDLDatasetSingleCellAnndataMerged
        dataset, _ = CCDLDataset.get_or_find(dataset_data.CCDL_NAME)
        dataset.save()

        request = self.get_request(dataset.id)
        event = Event.create_event(dataset, request)

        self.assertEqual(event.resource_type, self.resource_type)
        self.assertEqual(event.resource_id, dataset.id)
        # Verify all dimension key-value
        expected_dimensions = test_event_data.Client.DatasetPortalWide.AnnDataMerged.ALL_DIMENSIONS
        actual_dimensions = set(event.dimensions.values_list("key", "value"))
        self.assertEqual(actual_dimensions, expected_dimensions)

    def test_create_client_event_ccdl_dataset_spatial_portal_wide(self):
        dataset_data = test_data.CCDLDatasetSpatialSpatialSpaceranger
        dataset, _ = CCDLDataset.get_or_find(dataset_data.CCDL_NAME)
        dataset.save()

        request = self.get_request(dataset.id)
        event = Event.create_event(dataset, request)

        self.assertEqual(event.resource_type, self.resource_type)
        self.assertEqual(event.resource_id, dataset.id)
        # Verify all dimension key-value
        expected_dimensions = test_event_data.Client.DatasetPortalWide.Spatial.ALL_DIMENSIONS
        actual_dimensions = set(event.dimensions.values_list("key", "value"))
        self.assertEqual(actual_dimensions, expected_dimensions)

    def test_create_client_event_ccdl_dataset_all_metadata_portal_wide(self):
        dataset_data = test_data.CCDLDatasetAllMetadata
        dataset, _ = CCDLDataset.get_or_find(dataset_data.CCDL_NAME)
        dataset.save()

        request = self.get_request(dataset.id)
        event = Event.create_event(dataset, request)

        self.assertEqual(event.resource_type, self.resource_type)
        self.assertEqual(event.resource_id, dataset.id)
        # Verify all dimension key-value
        expected_dimensions = test_event_data.Client.DatasetPortalWide.AllMetadata.ALL_DIMENSIONS
        actual_dimensions = set(event.dimensions.values_list("key", "value"))
        self.assertEqual(actual_dimensions, expected_dimensions)
