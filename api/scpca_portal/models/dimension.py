from typing import Self

from django.db import models

from scpca_portal.models.base import TimestampedModel


class Dimension(TimestampedModel):
    class Meta:
        db_table = "dimensions"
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
    def create_dimensions(cls, instance: models.Model, req: dict) -> list[Self]:
        event_dimensions = cls.get_req_dimensions(req) | instance.get_event_dimensions()
        dimensions = []

        for key, value in event_dimensions.items():
            dimension, _ = cls.objects.get_or_create(key=key, value=value)
            dimensions.append(dimension)

        return dimensions

    @staticmethod
    def get_req_dimensions(req: dict, prefixes: list[str] = ["ScPCA-Dimension-"]) -> dict[str, str]:
        """
        Performs a case-insensitive comparison to extract tracked dimensions from
        the request headers and returns them as a dict.
        """
        lowercase_prefixes = [prefix.lower() for prefix in prefixes]
        dimensions = {}

        for header, value in req.headers.items():
            lowercase_header = header.lower()
            for prefix in lowercase_prefixes:
                if lowercase_header.startswith(prefix):
                    key = lowercase_header[len(prefix) :].replace("-", "_")
                    dimensions[key] = value

        return dimensions
