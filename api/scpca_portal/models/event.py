from typing import Self

from django.db import models, transaction

from scpca_portal.models import Dimension
from scpca_portal.models.base import TimestampedModel

EVENTS_BY_RESOURCE = {"CCDLDataset": ["DOWNLOAD"]}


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

    @classmethod
    def create_event(cls, instance: models.Model, req: dict) -> Self:
        # Make sure the resource type is supported
        resource_type = type(instance).__name__

        if resource_type not in EVENTS_BY_RESOURCE:
            raise ValueError(f"Unsupported resource type: {resource_type}")

        # Make sure the event is supported for the resource type
        event_name = req.headers.get("ScPCA-Event-Name")

        if event_name not in EVENTS_BY_RESOURCE[resource_type]:
            raise ValueError(f"{event_name} is not supported for {resource_type}")

        # Create event and dimensions atomically
        with transaction.atomic():
            event = cls.objects.create(
                resource_type=resource_type, resource_id=instance.id, name=event_name
            )

            dimensions = Dimension.create_dimensions(instance, req)

            event.dimensions.set(dimensions)  # Establish M2M

        return event
