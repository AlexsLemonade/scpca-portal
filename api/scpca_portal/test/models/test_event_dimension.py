from django.test import RequestFactory, TestCase

from scpca_portal.enums import CCDLDatasetNames, DatasetFormats
from scpca_portal.models.event_dimension import EventDimension
from scpca_portal.test.factories import CCDLDatasetFactory, ProjectFactory


class TestEventDimension(TestCase):
    def test_get_normalized_value(self):
        raw_values = [" Value with whitespaces ", True, False]
        expected_values = ["Value with whitespaces", "true", "false"]
        actual_values = [EventDimension.get_normalized_value(value) for value in raw_values]

        self.assertEqual(actual_values, expected_values)

    def test_get_or_create_from_data(self):
        tracked_data = [
            ("format", "SINGLE_CELL_EXPERIMENT"),
            ("is_merged", False),
            ("project_id", "SCPCP999990"),
            ("http_scpca_dimension", "Dimension"),
        ]

        dimensions = EventDimension.get_or_create_from_data(tracked_data)
        saved_dimensions = EventDimension.objects.all()

        expected_dimensions_pairs = [
            ("format", "SINGLE_CELL_EXPERIMENT"),
            ("is_merged", "false"),
            ("project_id", "SCPCP999990"),
            ("http_scpca_dimension", "Dimension"),
        ]
        expected_dimensions_count = len(expected_dimensions_pairs)

        self.assertEqual(len(dimensions), expected_dimensions_count)
        self.assertEqual(saved_dimensions.count(), expected_dimensions_count)
        self.assertEqual(
            list(saved_dimensions.values_list("key", "value")), expected_dimensions_pairs
        )

    def test_get_or_create_from_data_empty(self):
        dimensions = EventDimension.get_or_create_from_data([])
        self.assertEqual(len(dimensions), 0)
        self.assertEqual(dimensions, [])

    def test_get_or_create_from_data_duplicates(self):
        tracked_data = [("project_id", "SCPCP999990"), ("http_scpca_dimension", "Dimension")]

        dimensions = EventDimension.get_or_create_from_data(tracked_data)
        saved_dimensions = EventDimension.objects.all()

        expected_dimensions_pairs = [
            ("project_id", "SCPCP999990"),
            ("http_scpca_dimension", "Dimension"),
        ]
        expected_dimensions_count = len(expected_dimensions_pairs)

        self.assertEqual(len(dimensions), expected_dimensions_count)
        self.assertEqual(saved_dimensions.count(), expected_dimensions_count)
        self.assertEqual(
            list(saved_dimensions.values_list("key", "value")), expected_dimensions_pairs
        )

        # New tracked data containing already existing pairs
        new_tracked_data = [
            ("project_id", "SCPCP999990"),  # Already exists
            ("is_merged", True),
            ("http_scpca_dimension", "Dimension"),  # Already exists
        ]

        # Should not create duplicate records
        dimensions = EventDimension.get_or_create_from_data(new_tracked_data)
        saved_dimensions = EventDimension.objects.all()

        new_expected_dimensions_pairs = [
            ("project_id", "SCPCP999990"),
            ("http_scpca_dimension", "Dimension"),
            ("is_merged", "true"),
        ]
        new_expected_dimensions_count = len(new_expected_dimensions_pairs)

        self.assertEqual(len(dimensions), new_expected_dimensions_count)
        self.assertEqual(saved_dimensions.count(), new_expected_dimensions_count)

        self.assertEqual(
            list(saved_dimensions.values_list("key", "value")), new_expected_dimensions_pairs
        )

    def test_from_instance_ccdl_dataset(self):
        dataset = CCDLDatasetFactory(
            format=DatasetFormats.SINGLE_CELL_EXPERIMENT,
            ccdl_project_id="SCPCP999990",
            ccdl_name=CCDLDatasetNames.SINGLE_CELL_SINGLE_CELL_EXPERIMENT.value,
            ccdl_is_merged=False,
        )

        expected_dimensions_pairs = [
            ("format", dataset.format),
            ("ccdl_name", dataset.ccdl_name),
            ("is_merged", "false"),
            ("is_portal_wide", "false"),
            ("has_publications", "false"),
            ("project_id", dataset.ccdl_project_id),
        ]
        expected_dimensions_count = len(expected_dimensions_pairs)

        dimensions = EventDimension.from_instance(dataset)
        saved_dimensions = EventDimension.objects.all()

        self.assertEqual(len(dimensions), expected_dimensions_count)
        self.assertEqual(saved_dimensions.count(), expected_dimensions_count)
        self.assertEqual(
            list(saved_dimensions.values_list("key", "value")), expected_dimensions_pairs
        )

    def test_from_instance_untracked_resource(self):
        project = ProjectFactory(scpca_id="SCPCP999990")

        dimensions = EventDimension.from_instance(project)

        self.assertEqual(len(dimensions), 0)
        self.assertEqual(dimensions, [])

    def test_from_request(self):
        request = RequestFactory().get(
            "/mock-endpoint/resource-id",
            headers={
                "ScPCA-Dimension-One": "Dimension One",
                "ScPCA-Dimension-Two": "Dimension Two",
            },
        )

        expected_dimensions_pairs = [
            ("http_scpca_dimension_one", "Dimension One"),
            ("http_scpca_dimension_two", "Dimension Two"),
        ]
        expected_dimensions_count = len(expected_dimensions_pairs)

        dimensions = EventDimension.from_request(request)
        saved_dimensions = EventDimension.objects.all()

        self.assertEqual(len(dimensions), expected_dimensions_count)
        self.assertEqual(saved_dimensions.count(), expected_dimensions_count)
        self.assertEqual(
            list(saved_dimensions.values_list("key", "value")), expected_dimensions_pairs
        )

    def test_from_request_untracked_header(self):
        request = RequestFactory().get(
            "/mock-endpoint/resource-id", headers={"Not-Tracked": "Not Tracked"}
        )

        dimensions = EventDimension.from_request(request)

        self.assertEqual(len(dimensions), 0)
        self.assertEqual(dimensions, [])

    def test_from_request_custom_prefix(self):
        custom_prefix = "HTTP_CUSTOM_"
        request = RequestFactory().get(
            "/mock-endpoint/resource-id",
            headers={
                "Custom-Header-One": "Custom Header One",
                "Custom-Header-Two": "Custom Header Two",
            },
        )

        expected_dimensions_pairs = [
            ("http_custom_header_one", "Custom Header One"),
            ("http_custom_header_two", "Custom Header Two"),
        ]
        expected_dimensions_count = len(expected_dimensions_pairs)

        dimensions = EventDimension.from_request(request, custom_prefix)
        saved_dimensions = EventDimension.objects.all()

        self.assertEqual(len(dimensions), expected_dimensions_count)
        self.assertEqual(saved_dimensions.count(), expected_dimensions_count)
        self.assertEqual(
            list(saved_dimensions.values_list("key", "value")), expected_dimensions_pairs
        )
