from datetime import datetime
from typing import Self

from django.db import models, transaction
from django.http import HttpRequest

from scpca_portal.models.base import TimestampedModel
from scpca_portal.models.event_dimension import EventDimension

# Event instances are immutable after creation.


class EventQuerySet(models.QuerySet):
    def between(self, *, start: datetime, end: datetime) -> Self:
        """
        Returns filtered events by provided timestamps.
        The end boundary is exclusive.
        """
        filters = {}

        if start is not None:
            filters["created_at__gte"] = start
        if end is not None:
            filters["created_at__lt"] = end

        return self.filter(**filters)


class Event(TimestampedModel):
    class Meta:
        db_table = "events"
        get_latest_by = "created_at"
        ordering = ["created_at"]

    resource_type = models.TextField()
    resource_id = models.TextField()

    dimensions = models.ManyToManyField(EventDimension, related_name="events")

    # Queryset manager
    objects = EventQuerySet.as_manager()

    def __str__(self) -> str:
        return f"Event {self.id} for {self.resource_type}"

    @classmethod
    def create_event(cls, instance: models.Model, request: HttpRequest) -> Self:
        with transaction.atomic():
            event = cls.objects.create(
                resource_type=type(instance).__name__, resource_id=instance.id
            )

            instance_dimensions = EventDimension.from_instance(instance)
            request_dimensions = EventDimension.from_request(request)

            if all_dimensions := [*instance_dimensions, *request_dimensions]:
                event.dimensions.set(all_dimensions)

        return event

    def get_dimension_pairs(self) -> list[tuple[str, bool | int | str | None]]:
        """
        Returns a list of associated dimension key-value pairs.
        """
        return [(dimension.key, dimension.value) for dimension in self.dimensions.all()]
