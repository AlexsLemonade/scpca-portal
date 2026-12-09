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
    def get_or_create_from_data(cls, dimension_pairs: list[tuple[str, str | bool]]) -> list[Self]:
        """
        Get existing dimension instances or create new ones from the given dimension pairs.
        """

        if not dimension_pairs:
            return []

        dimensions = []

        for key, value in dimension_pairs:
            dimension, _ = cls.objects.get_or_create(key=key, value=cls.get_normalized_value(value))
            dimensions.append(dimension)

        return dimensions

    @classmethod
    def from_instance(cls, instance: models.Model) -> list[Self]:
        """
        Extracts the resource-related dimension pairs from the instance and
        returns them as dimension instances.
        """
        if not (dimension_pairs := getattr(instance, "dimension_pairs", None)):
            return []

        return cls.get_or_create_from_data(dimension_pairs)

    @classmethod
    def from_request(cls, request: HttpRequest, prefix: str = "HTTP_SCPCA_") -> list[Self]:
        """
        Extracts the client-related dimension pairs from the request META,
        converts them to lowercase, and returns them as dimension instances.
        """
        pairs = []

        for key, value in request.META.items():
            if key.startswith(prefix):
                pairs.append((key.lower(), value))

        if not pairs:
            return []

        return cls.get_or_create_from_data(pairs)
