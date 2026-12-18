from rest_framework import viewsets

from drf_spectacular.utils import extend_schema
from rest_framework_extensions.mixins import NestedViewSetMixin

from scpca_portal import filter
from scpca_portal.models import EventDimension
from scpca_portal.serializers import (
    StatsEventDimensionDetailSerializer,
    StatsEventDimensionSerializer,
)

StatsEventDimensionFilterSet = filter.build_auto_filterset(
    EventDimension,
    auto_fields=[
        "key",
        "type",
        "bool_value",
        "int_value",
        "str_value",
        "created_at",
    ],
)


@extend_schema(auth=False)
class StatsEventDimensionViewSet(NestedViewSetMixin, viewsets.ReadOnlyModelViewSet):
    queryset = EventDimension.objects.all()
    ordering_fields = "__all__"
    filterset_class = StatsEventDimensionFilterSet

    def get_serializer_class(self):
        if self.action == "list":
            return StatsEventDimensionSerializer

        return StatsEventDimensionDetailSerializer
