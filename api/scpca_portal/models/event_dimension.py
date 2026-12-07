from django.db import models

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
