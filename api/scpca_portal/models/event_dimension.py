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

    @staticmethod
    def get_normalized_key(key: str) -> str:
        """
        Normalizes the provided key to PascalCase.
        """
        return key.replace("-", "_").title().replace("_", "")

    @staticmethod
    def get_normalized_value(value: str | bool) -> str:
        """
        Normalizes the header value by:
        - Converting a boolean into a lowercasing boolean string.
        - Trimming any leading or trailing whitespace.
        """
        if isinstance(value, bool):
            return str(value).lower()

        return value.strip()

    @classmethod
    def get_or_create_from_data(cls, tracked_data: list[tuple[str, str | bool]]) -> list[Self]:
        if not tracked_data:
            return []

        dimensions = []

        for key, value in tracked_data:
            dimension, _ = cls.objects.get_or_create(
                key=cls.get_normalized_key(key), value=cls.get_normalized_value(value)
            )
            dimensions.append(dimension)

        return dimensions

    @classmethod
    def from_instance(cls, instance: models.Model) -> list[Self]:
        """
        Extracts the tracked model attributes from the instance and
        returns them as dimensions.
        """
        if not (tracked_attributes := getattr(instance, "tracked_attributes", None)):
            return []

        return cls.get_or_create_from_data(tracked_attributes)

    @classmethod
    def from_request(cls, request: HttpRequest, prefix: str = "ScPCA-") -> list[Self]:
        """
        Extracts the tracked headers from the request without prefix and returns them as dimensions.
        """
        lower_prefix = prefix.lower()
        tracked_headers = []

        for header, value in request.headers.items():
            lower_header = header.lower()
            if lower_header.startswith(lower_prefix):
                tracked_headers.append((lower_header.removeprefix(lower_prefix), value))

        if not tracked_headers:
            return []

        return cls.get_or_create_from_data(tracked_headers)
