from django.db import models

from scpca_portal.models import Dimension
from scpca_portal.models.base import TimestampedModel


class Event(TimestampedModel):
    class Meta:
        db_table = "events"
        get_latest_by = "created_at"
        ordering = ["created_at"]

    resource_type = models.TextField()
    resource_id = models.TextField()
    name = models.TextField()

    dimensions = models.ManyToManyField(Dimension, related_name="events")

    def __str__(self) -> str:
        return f"Event {self.id} - {self.name} for {self.resource_type}"
