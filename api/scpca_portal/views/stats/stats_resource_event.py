from datetime import date

from django.core.exceptions import ValidationError
from django.utils.dateparse import parse_date
from rest_framework import viewsets
from rest_framework.exceptions import NotFound

from drf_spectacular.utils import OpenApiResponse, extend_schema

from scpca_portal.enums import EventResourceTypes
from scpca_portal.models import Event
from scpca_portal.serializers import StatsResourceEventSerializer


@extend_schema(
    auth=False,
    responses={
        200: OpenApiResponse(response=StatsResourceEventSerializer),
    },
)
class StatsResourceEventViewSet(viewsets.ReadOnlyModelViewSet):
    serializer_class = StatsResourceEventSerializer

    def get_parsed_date(self, key: str) -> date | None:
        # Ensure that the value present and not an empty string
        if not (value := self.request.query_params.get(key)):
            return None

        if (parsed_data := parse_date(value)) is None:
            raise ValidationError(f"Expect a date in YYY-MM-DD format: {parsed_data}")

        return parsed_data

    def get_queryset(self):
        resource_type = self.kwargs["resource_type"]
        # Ensure that the resource_type is supported
        try:
            mapped_resource_type = EventResourceTypes(resource_type).label
        except ValueError:
            raise NotFound(f"Unsupported resource type: {resource_type}")

        return (
            Event.objects.filter(resource_type=mapped_resource_type)
            .between(
                start_date=self.get_parsed_date("start"),
                end_date=self.get_parsed_date("end"),
            )
            .unique_occurrence()
            .prefetch_related("dimensions")
        )
