from typing import Self

from django.db import models, transaction
from django.http import HttpRequest

from scpca_portal.models import Dimension
from scpca_portal.models.base import TimestampedModel


class Event(TimestampedModel):
    class Meta:
        db_table = "events"
        get_latest_by = "created_at"
        ordering = ["created_at"]

    resource_type = models.TextField()
    resource_id = models.TextField()

    dimensions = models.ManyToManyField(Dimension, related_name="events")

    def __str__(self) -> str:
        return f"Event {self.id} for {self.resource_type}"

    @classmethod
    def create_event(cls, instance: models.Model, request: HttpRequest) -> Self:
        with transaction.atomic():
            event = cls.objects.create(
                resource_type=type(instance).__name__, resource_id=instance.id
            )

            instance_dimensions = Dimension.from_instance(instance)
            request_dimensions = Dimension.from_request(request)

            event.dimensions.set([*instance_dimensions, *request_dimensions])

        return event
