from rest_framework import viewsets

from drf_spectacular.utils import extend_schema
from rest_framework_extensions.mixins import NestedViewSetMixin

from scpca_portal.models import Event
from scpca_portal.serializers import StatsEventDetailSerializer, StatsEventSerializer


@extend_schema(auth=False)
class StatsEventViewSet(NestedViewSetMixin, viewsets.ReadOnlyModelViewSet):
    queryset = Event.objects.prefetch_related("dimensions")
    ordering_fields = "__all__"

    def get_serializer_class(self):
        if self.action == "list":
            return StatsEventSerializer

        return StatsEventDetailSerializer
