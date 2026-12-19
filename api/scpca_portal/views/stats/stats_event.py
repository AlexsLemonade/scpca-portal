from django.db.models import Q
from rest_framework import viewsets

from drf_spectacular.utils import extend_schema
from rest_framework_extensions.mixins import NestedViewSetMixin

from scpca_portal import filter
from scpca_portal.enums import EventDimensionTypes
from scpca_portal.models import Event
from scpca_portal.serializers import StatsEventDetailSerializer, StatsEventSerializer


class EventDimensionFilterMixin(filter.RelatedKeyValueFilterMixin):
    """
    Filters events by EventDimension key-value pairs.
    e.g. ?resource_type=CCDLDataset&format=ANN_DATA&has_publications=true
    """

    key_value_relation = "dimensions"
    key_field = "key"

    def get_value_q(self, value: str) -> Q:
        """
        Returns a Q object matching the raw query param value against compatible typed columns.
        Value always match str_value, while "true"/"false", integers, and "null" (case-insensitive)
        additionally match bool, int, and none typed dimensions respectively.
        """
        q = Q(type=EventDimensionTypes.STR, str_value=value)

        if value.lower() in ("true", "false"):
            q |= Q(type=EventDimensionTypes.BOOL, bool_value=value.lower() == "true")

        try:
            q |= Q(type=EventDimensionTypes.INT, int_value=int(value))
        except ValueError:
            pass

        if value.lower() == "null":
            q |= Q(type=EventDimensionTypes.NONE)

        return q


# Combine auto FilterSet with dynamic dimension filtering.
# NOTE: Dynamic fields are not displayed in the DRF Browsable API's filter list.
class StatsEventFilterSet(
    EventDimensionFilterMixin,
    filter.build_auto_filterset(
        Event,
        auto_fields=[
            "resource_type",
            "created_at",
        ],
    ),
):
    pass


@extend_schema(auth=False)
class StatsEventViewSet(NestedViewSetMixin, viewsets.ReadOnlyModelViewSet):
    queryset = Event.objects.prefetch_related("dimensions")
    ordering_fields = "__all__"
    filterset_class = StatsEventFilterSet

    def get_serializer_class(self):
        if self.action == "list":
            return StatsEventSerializer

        return StatsEventDetailSerializer
