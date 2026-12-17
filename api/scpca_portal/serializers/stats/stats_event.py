from rest_framework import serializers

from scpca_portal.models import Event

from scpca_portal.serializers.stats import StatsEventDimensionLeafSerializer


class StatsEventLeafSerializer(serializers.ModelSerializer):
    class Meta:
        model = Event
        # resource_id should be excluded
        fields = (
            "id",  
            "resource_type", 
            "dimensions",
             "created_at",
            )

    dimensions = StatsEventDimensionLeafSerializer(many=True, read_only=True)
    
    
class StatsEventSerializer(StatsEventLeafSerializer):
    pass

class StatsEventDetailSerializer(StatsEventSerializer):
    pass