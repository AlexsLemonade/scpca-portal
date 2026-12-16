from datetime import date, datetime, time, timedelta
from typing import Self

from django.contrib.postgres.aggregates import ArrayAgg
from django.db import models, transaction
from django.db.models import Count, Window
from django.db.models.functions import RowNumber
from django.http import HttpRequest
from django.utils import timezone

from scpca_portal.models.base import TimestampedModel
from scpca_portal.models.event_dimension import EventDimension

# Event instances are immutable after creation.


class EventQuerySet(models.QuerySet):
    def between(self, *, start_date: date | None = None, end_date: date | None = None) -> Self:
        """
        Returns filtered events by provided calendar dates. Inclusive of both boundaries.
        """
        if start_date is not None and end_date is not None and end_date < start_date:
            raise ValueError(f"end_date {end_date} cannot be earlier than start_date {start_date}")

        tz = timezone.get_current_timezone()
        filters = {}

        if start_date is not None:
            filters["created_at__gte"] = timezone.make_aware(
                datetime.combine(start_date, time.min), tz
            )
        if end_date is not None:
            filters["created_at__lt"] = timezone.make_aware(
                datetime.combine(end_date + timedelta(days=1), time.min), tz
            )

        return self.filter(**filters)

    def occurrence_count(self) -> Self:
        """
        Annotate each event with the count of events sharing the same resource type,
        timestamp, and dimensions.
        """
        return self.annotate(
            dimension_shape=ArrayAgg("dimensions__id", ordering="dimensions__id"),
        ).annotate(
            occurrence_count=Window(
                expression=Count("id"),
                partition_by=["resource_type", "created_at", "dimension_shape"],
            )
        )

    def unique_occurrence(self) -> Self:
        """
        Groups events sharing the same resource type, timestamp, and dimensions,
        and returns one representative event per group to remove duplicate entries.
        """
        return (
            self.occurrence_count()
            .annotate(
                group_rank=Window(
                    expression=RowNumber(),
                    partition_by=["resource_type", "created_at", "dimension_shape"],
                    order_by="id",
                )
            )
            .filter(group_rank=1)
        )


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
