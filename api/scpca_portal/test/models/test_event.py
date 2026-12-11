from django.conf import settings
from django.core.management import call_command
from django.test import RequestFactory, TestCase

from scpca_portal import loader, metadata_parser
from scpca_portal.models import CCDLDataset, Event
from scpca_portal.models.event_dimension import EventDimension
from scpca_portal.test import expected_values as test_data

# Resource CCDLDataset tests covers:
# - SINGLE_CELL_SINGLE_CELL_EXPERIMENT for SCPCP999990
# - SINGLE_CELL_ANN_DATA_MERGED for SCPCP999990
# - SINGLE_CELL_EXPERIMENT for Portal-wide Metadata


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
        self.factory = RequestFactory()

    def get_request(
        self, dataset_id: str, *, endpoint: str, headers: dict = {"scpca-key": "value"}
    ):
        """
        A helper method to create a HTTP request object.
        """
        return self.factory.get(f"{endpoint}{dataset_id}/", headers={**headers})

    def test_get_dimension_pairs(self):
        dimension_pairs = [
            ("key_one", True),
            ("key_two", 10),
            ("key_three", "ABC"),
            ("key_four", None),
        ]

        dimensions = EventDimension.get_or_create_from_data(dimension_pairs)
        event = Event.objects.create(resource_type="ResourceName", resource_id="123")
        event.dimensions.set(dimensions)

        self.assertEqual(event.get_dimension_pairs(), dimension_pairs)

    def test_create_event_ccdl_dataset_single_cell_experiment_project(self):
        dataset_data = test_data.CCDLDatasetSingleCellSingleCellExperimentSCPCP999990
        dataset, _ = CCDLDataset.get_or_find(dataset_data.CCDL_NAME, dataset_data.PROJECT_ID)
        dataset.save()

        request = self.get_request(dataset.id, endpoint="/ccdl-datasets/")
        event = Event.create_event(dataset, request)

        expected_dimensions = [
            ("format", dataset_data.VALUES["format"]),
            ("ccdl_name", dataset_data.VALUES["ccdl_name"]),
            ("ccdl_is_merged", dataset_data.VALUES["ccdl_is_merged"]),
            ("ccdl_project_id", dataset_data.VALUES["ccdl_project_id"]),
            ("has_publications", dataset.has_publications),
            ("http_scpca_key", "value"),
        ]

        self.assertEqual(event.resource_type, "CCDLDataset")
        self.assertEqual(event.resource_id, dataset.id)
        self.assertEqual(event.dimensions.as_pairs(), expected_dimensions)

    def test_create_event_ccdl_dataset_ann_data_project_merged(self):
        dataset_data = test_data.CCDLDatasetSingleCellAnndataMergedSCPCP999990
        dataset, _ = CCDLDataset.get_or_find(dataset_data.CCDL_NAME, dataset_data.PROJECT_ID)
        dataset.save()

        request = self.get_request(dataset.id, endpoint="/ccdl-datasets/")
        event = Event.create_event(dataset, request)

        expected_dimensions = [
            ("format", dataset_data.VALUES["format"]),
            ("ccdl_name", dataset_data.VALUES["ccdl_name"]),
            ("ccdl_is_merged", dataset_data.VALUES["ccdl_is_merged"]),
            ("ccdl_project_id", dataset_data.VALUES["ccdl_project_id"]),
            ("has_publications", dataset.has_publications),
            ("http_scpca_key", "value"),
        ]

        self.assertEqual(event.resource_type, "CCDLDataset")
        self.assertEqual(event.resource_id, dataset.id)
        self.assertEqual(event.dimensions.as_pairs(), expected_dimensions)

    def test_create_event_ccdl_dataset_all_metadata_portal_wide(self):
        dataset_data = test_data.CCDLDatasetAllMetadata
        dataset, _ = CCDLDataset.get_or_find(dataset_data.CCDL_NAME)
        dataset.save()

        request = self.get_request(dataset.id, endpoint="/ccdl-datasets/")
        event = Event.create_event(dataset, request)

        expected_dimensions = [
            ("format", dataset_data.VALUES["format"]),
            ("ccdl_name", dataset_data.VALUES["ccdl_name"]),
            ("ccdl_is_merged", dataset_data.VALUES["ccdl_is_merged"]),
            ("ccdl_project_id", dataset_data.VALUES["ccdl_project_id"]),
            ("has_publications", dataset.has_publications),
            ("http_scpca_key", "value"),
        ]

        self.assertEqual(event.resource_type, "CCDLDataset")
        self.assertEqual(event.resource_id, dataset.id)
        self.assertEqual(event.dimensions.as_pairs(), expected_dimensions)
