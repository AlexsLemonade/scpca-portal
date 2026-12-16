from rest_framework import serializers

from scpca_portal.models import Event


class StatsResourceEventSerializer(serializers.ModelSerializer):
    class Meta:
        model = Event
        fields = ("id", "created_at", "count", "dimensions")

    count = serializers.IntegerField(source="occurrence_count", min_value=0, read_only=True)
    dimensions = serializers.SerializerMethodField(read_only=True)

    def get_dimensions(self, obj: Event) -> list[dict]:
        return [{"key": key, "value": value} for key, value in obj.dimensions.as_pairs()]
