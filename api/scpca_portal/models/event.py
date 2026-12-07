from django.db import models

from scpca_portal.models.base import TimestampedModel
from scpca_portal.models.event_dimension import EventDimension


class Event(TimestampedModel):
    class Meta:
        db_table = "events"
        get_latest_by = "created_at"
        ordering = ["created_at"]

    resource_type = models.TextField()
    resource_id = models.TextField()

    dimensions = models.ManyToManyField(EventDimension, related_name="events")

    def __str__(self) -> str:
        return f"Event {self.id} for {self.resource_type}"
