from rest_framework import serializers

from scpca_portal.models import EventDimension


class StatsEventDimensionLeafSerializer(serializers.ModelSerializer):
    class Meta:
        model = EventDimension
        fields = (
            "key",
            "value",  # property
        )

    value = serializers.ReadOnlyField()


class StatsEventDimensionSerializer(StatsEventDimensionLeafSerializer):
    pass


class StatsEventDimensionDetailSerializer(StatsEventDimensionSerializer):
    class Meta:
        model = EventDimension
        fields = (
            "id",
            "key",
            "type",
            "value",  # property
            "bool_value",
            "int_value",
            "str_value",
            "created_at",
        )

    value = serializers.ReadOnlyField()
