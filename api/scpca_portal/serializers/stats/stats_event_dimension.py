from rest_framework import serializers

from scpca_portal.models import Event


class StatsEventDimensionLeafSerializer(serializers.ModelSerializer):
    class Meta:
        model = Event
        fields = (
            "key", 
            "value", # property
        ) 
        
    value = serializers.ReadOnlyField()
    
class StatsEventDimensionSerializer(StatsEventDimensionLeafSerializer):
    pass

class StatsEventDimensionDetailSerializer(StatsEventDimensionSerializer):
    class Meta:
            model = Event
            fields = (
                "id", 
                "key", 
                "type", 
                "value", # property
                "bool_value",
                "int_value",
                "str_value",
                "created_at",
                )
              
    value = serializers.ReadOnlyField()