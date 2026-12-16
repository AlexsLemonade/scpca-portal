from rest_framework import serializers


class StatsResourceDimensionSerializer(serializers.Serializer):
    key = serializers.CharField()
    values = serializers.ListField(child=serializers.JSONField())
