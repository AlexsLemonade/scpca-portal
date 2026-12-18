from django.db.models import QuerySet
from django.test import RequestFactory, TestCase

from scpca_portal.enums import CCDLDatasetNames, DatasetFormats
from scpca_portal.models.event_dimension import EventDimension
from scpca_portal.test.factories import CCDLDatasetFactory, ProjectFactory


class TestEventDimension(TestCase):
    def setUp(self):
        self.dimension_pairs = [
            ("key_a", True),
            ("key_b", None),
            ("key_c", 10),
            ("key_d", "ABC"),
        ]

    def get_as_pairs(
        self, dimensions: QuerySet[EventDimension]
    ) -> list[tuple[str, bool | int | str | None]]:
        """
        A helper to returns dimensions as list of key-value pair tuples.
        """
        return [
            (dimension.key, dimension.value)
            for dimension in sorted(dimensions, key=lambda d: d.key)
        ]

    def test_get_or_create_from_data(self):
        EventDimension.get_or_create_from_data(self.dimension_pairs)
        dimensions = EventDimension.objects.all()

        self.assertEqual(dimensions.count(), len(self.dimension_pairs))
        self.assertEqual(self.get_as_pairs(dimensions), self.dimension_pairs)

    def test_get_or_create_from_data_empty(self):
        EventDimension.get_or_create_from_data([])
        dimensions = EventDimension.objects.all()

        self.assertEqual(dimensions.count(), 0)

    def test_get_or_create_from_data_duplicates(self):
        EventDimension.get_or_create_from_data(self.dimension_pairs)
        dimensions = EventDimension.objects.all()

        self.assertEqual(dimensions.count(), len(self.dimension_pairs))
        self.assertEqual(self.get_as_pairs(dimensions), self.dimension_pairs)

        # New dimension data containing already existing pairs
        new_dimension_pairs = [*self.dimension_pairs, ("new_boolean", True)]

        # Should not create duplicate records for the existing pairs
        EventDimension.get_or_create_from_data(new_dimension_pairs)
        new_dimensions = EventDimension.objects.all()

        expected_dimensions_pairs = [*self.dimension_pairs, ("new_boolean", True)]

        self.assertEqual(new_dimensions.count(), len(expected_dimensions_pairs))
        self.assertEqual(self.get_as_pairs(new_dimensions), expected_dimensions_pairs)

    def test_from_instance_ccdl_dataset(self):
        dataset = CCDLDatasetFactory(
            format=DatasetFormats.SINGLE_CELL_EXPERIMENT,
            ccdl_project_id="SCPCP999990",
            ccdl_name=CCDLDatasetNames.SINGLE_CELL_SINGLE_CELL_EXPERIMENT.value,
            ccdl_is_merged=False,
        )

        EventDimension.from_instance(dataset)
        dimensions = EventDimension.objects.all()

        expected_dimensions_pairs = [
            ("ccdl_is_merged", dataset.ccdl_is_merged),
            ("ccdl_name", dataset.ccdl_name),
            ("ccdl_project_id", dataset.ccdl_project_id),
            ("format", dataset.format),
            ("has_publications", dataset.has_publications),
        ]

        self.assertEqual(dimensions.count(), len(expected_dimensions_pairs))
        self.assertEqual(self.get_as_pairs(dimensions), expected_dimensions_pairs)

    def test_from_instance_unsupported_resource(self):
        project = ProjectFactory(scpca_id="SCPCP999990")
        dimensions = EventDimension.from_instance(project)

        self.assertEqual(len(dimensions), 0)

    def test_from_request(self):
        request = RequestFactory().get(
            "/mock-endpoint/resource-id",
            headers={"scpca-key": "value"},
        )

        EventDimension.from_request(request)
        dimensions = EventDimension.objects.all()

        expected_dimensions_pairs = [("http_scpca_key", "value")]

        self.assertEqual(dimensions.count(), len(expected_dimensions_pairs))
        self.assertEqual(self.get_as_pairs(dimensions), expected_dimensions_pairs)

    def test_from_request_untracked_header(self):
        request = RequestFactory().get(
            "/mock-endpoint/resource-id", headers={"not-tracked": "value"}
        )

        EventDimension.from_request(request)
        dimensions = EventDimension.objects.all()

        self.assertEqual(dimensions.count(), 0)

    def test_from_request_custom_prefix(self):
        custom_prefix = "HTTP_CUSTOM_"
        request = RequestFactory().get(
            "/mock-endpoint/resource-id",
            headers={
                "Custom-Header-One": "Custom Header One",
                "Custom-Header-Two": "Custom Header Two",
            },
        )

        EventDimension.from_request(request, custom_prefix)
        dimensions = EventDimension.objects.all()

        expected_dimensions_pairs = [
            ("http_custom_header_one", "Custom Header One"),
            ("http_custom_header_two", "Custom Header Two"),
        ]

        self.assertEqual(dimensions.count(), len(expected_dimensions_pairs))
        self.assertEqual(self.get_as_pairs(dimensions), expected_dimensions_pairs)
