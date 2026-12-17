from rest_framework import viewsets
from rest_framework.exceptions import ValidationError
from rest_framework.response import Response

from drf_spectacular.utils import OpenApiResponse, extend_schema

from scpca_portal.enums import EventResourceTypes
from scpca_portal.models import EventDimension
from scpca_portal.serializers import StatsResourceDimensionSerializer


@extend_schema(
    auth=False,
    responses={
        200: OpenApiResponse(response=StatsResourceDimensionSerializer),
    },
)
class StatsResourceDimensionViewSet(viewsets.ViewSet):
    def list(self, request, *args, **kwargs):
        """
        Provides a list of dimensions associated with the resource type.
        Each dimension is a dict containing the dimension key and its associated values.
        """
        resource_type = self.kwargs["resource_type"]
        # Verify that the resource type is supported
        try:
            mapped_resource_type = EventResourceTypes(resource_type).label
        except ValueError:
            raise ValidationError(f"Unsupported resource type: {resource_type}")

        dimensions = (
            EventDimension.objects.filter(events__resource_type=mapped_resource_type)
            .distinct()
            .order_by("key")
            .as_grouped_values_by_key()
        )

        serializer = StatsResourceDimensionSerializer(dimensions, many=True)

        return Response(serializer.data)
