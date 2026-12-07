from typing import Self

from django.db import models
from django.http import HttpRequest

from scpca_portal.models.base import TimestampedModel


class EventDimension(TimestampedModel):
    class Meta:
        db_table = "event_dimensions"
        get_latest_by = "updated_at"
        ordering = ["updated_at"]

        constraints = [
            # Each key-value pair must be unique
            models.UniqueConstraint(
                fields=["key", "value"],
                name="unique_dimension",
            )
        ]

    key = models.TextField()
    value = models.TextField()

    def __str__(self) -> str:
        return f"Event Dimension {self.key} - {self.value}"

    @classmethod
    def get_or_create_from_data(
        cls, tracked_data: tuple[tuple[str, str | bool], ...]
    ) -> list[Self]:
        dimensions = []

        for key, value in tracked_data:
            dimension, _ = cls.objects.get_or_create(key=key, value=value)
            dimensions.append(dimension)

        return dimensions

    @classmethod
    def from_instance(cls, instance: models.Model) -> list[Self]:
        """
        Extracts the tracked model attributes from the instance and
        returns them as dimensions.
        """
        tracked_attributes = instance.get_analytic_attributes()

        return cls.get_or_create_from_data(tracked_attributes)

    @classmethod
    def from_request(cls, request: HttpRequest, prefix: str = "ScPCA-") -> list[Self]:
        """
        Extracts the tracked headers from the request and returns them as dimensions.
        Transforms the header keys by removing the prefix and converts them into snake_case.
        """
        lower_prefix = prefix.lower()
        tracked_headers = []

        for header, value in request.headers.items():
            lower_header = header.lower()
            if lower_header.startswith(lower_prefix):
                key = lower_header[len(lower_prefix) :].replace("-", "_")
                tracked_headers.append((key, value))

        return cls.get_or_create_from_data(tuple(tracked_headers))
