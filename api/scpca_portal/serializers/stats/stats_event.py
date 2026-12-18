from rest_framework import serializers

from scpca_portal.models import Event

from .stats_event_dimension import (
    StatsEventDimensionDetailSerializer,
    StatsEventDimensionLeafSerializer,
)


class StatsEventLeafSerializer(serializers.ModelSerializer):
    class Meta:
        model = Event
        # resource_id should be excluded
        fields = (
            "id",
            "created_at",  # treated as the event identifier, alongside id
            "resource_type",
            "dimensions",
        )

    dimensions = StatsEventDimensionLeafSerializer(many=True, read_only=True)


class StatsEventSerializer(StatsEventLeafSerializer):
    pass


class StatsEventDetailSerializer(StatsEventSerializer):
    dimensions = StatsEventDimensionDetailSerializer(many=True, read_only=True)
