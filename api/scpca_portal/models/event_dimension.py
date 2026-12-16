from typing import Self

from django.db import models
from django.db.models import Q
from django.http import HttpRequest

from scpca_portal.enums import EventDimensionTypes
from scpca_portal.models.base import TimestampedModel


class EventDimensionQuerySet(models.QuerySet):
    def as_pairs(self) -> list[tuple[str, bool | int | str | None]]:
        """
        Returns dimension key-value pairs as list of tuples.
        """
        return [(dimension.key, dimension.value) for dimension in sorted(self, key=lambda d: d.key)]

    def as_grouped_values_by_key(self) -> list[dict]:
        """
        Groups dimension values by key as dict.
        """
        dimensions = {}
        for dimension in self:
            dimensions.setdefault(dimension.key, []).append(dimension.value)

        return [{"key": key, "values": value} for key, value in dimensions.items()]


# EventDimension instances are immutable after creation.
class EventDimension(TimestampedModel):
    class Meta:
        db_table = "event_dimensions"
        get_latest_by = "updated_at"
        ordering = ["updated_at"]

        constraints = [
            # Each key + typed value column pair must be unique
            models.CheckConstraint(
                condition=(
                    Q(
                        type=EventDimensionTypes.NONE,
                        int_value__isnull=True,
                        str_value__isnull=True,
                        bool_value__isnull=True,
                    )
                    | Q(
                        type=EventDimensionTypes.BOOL,
                        bool_value__isnull=False,
                        int_value__isnull=True,
                        str_value__isnull=True,
                    )
                    | Q(
                        type=EventDimensionTypes.INT,
                        int_value__isnull=False,
                        str_value__isnull=True,
                        bool_value__isnull=True,
                    )
                    | Q(
                        type=EventDimensionTypes.STR,
                        str_value__isnull=False,
                        int_value__isnull=True,
                        bool_value__isnull=True,
                    )
                ),
                name="dimension_value_matches_type",
            ),
            models.UniqueConstraint(
                # Ensure only one key + None value pair is stored
                fields=["key"],
                condition=Q(type=EventDimensionTypes.NONE),
                name="unique_dimension_type_none",
            ),
            models.UniqueConstraint(
                fields=["key", "bool_value"],
                condition=Q(type=EventDimensionTypes.BOOL),
                name="unique_dimension_type_bool",
            ),
            models.UniqueConstraint(
                fields=["key", "int_value"],
                condition=Q(type=EventDimensionTypes.INT),
                name="unique_dimension_type_int",
            ),
            models.UniqueConstraint(
                fields=["key", "str_value"],
                condition=Q(type=EventDimensionTypes.STR),
                name="unique_dimension_type_str",
            ),
        ]

    key = models.TextField()
    # The dimension value is stored in separate fields for each supported datatype
    type = models.TextField(choices=EventDimensionTypes.choices)  # Stores the datatype of the value
    bool_value = models.BooleanField(blank=True, null=True)
    int_value = models.IntegerField(blank=True, null=True)
    str_value = models.TextField(blank=True, null=True)

    # Queryset manager
    objects = EventDimensionQuerySet.as_manager()

    def __str__(self) -> str:
        return f"Event Dimension {self.key} - {self.value}"

    @property
    def value(self) -> bool | int | str | None:
        return {
            EventDimensionTypes.BOOL: self.bool_value,
            EventDimensionTypes.INT: self.int_value,
            EventDimensionTypes.STR: self.str_value,
            EventDimensionTypes.NONE: None,
        }[self.type]

    @classmethod
    def get_or_create_from_data(
        cls, dimension_pairs: list[tuple[str, bool | int | str | None]]
    ) -> list[Self]:
        """
        Get existing dimension instances or create new ones from the given dimension pairs.
        """
        dimensions = []
        for key, value in dimension_pairs:
            if value is None:
                datatype = EventDimensionTypes.NONE
                lookup = {}
            elif isinstance(value, bool):
                datatype = EventDimensionTypes.BOOL
                lookup = {"bool_value": value}
            elif isinstance(value, int):
                datatype = EventDimensionTypes.INT
                lookup = {"int_value": value}
            elif isinstance(value, str):
                datatype = EventDimensionTypes.STR
                lookup = {"str_value": value}
            else:
                raise TypeError(f"Unsupported value type: {type(value)}")

            dimension, _ = cls.objects.get_or_create(key=key, type=datatype, **lookup)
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
                pairs.append((key.lower(), value.strip()))

        return cls.get_or_create_from_data(pairs)
