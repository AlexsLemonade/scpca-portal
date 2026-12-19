from typing import Any

from django.contrib.postgres.fields import ArrayField
from django.db import models
from django.db.models import Exists, OuterRef, Q, QuerySet
from rest_framework.pagination import LimitOffsetPagination
from rest_framework.settings import api_settings

import django_filters
from django_filters import rest_framework as filters

# Lookup expressions per field type
FILTER_LOOKUPS = {
    models.BigIntegerField: ["exact", "gte", "lte", "gt", "lt", "in"],
    models.BooleanField: ["exact"],
    models.CharField: ["exact", "icontains", "istartswith"],
    models.DateTimeField: ["exact", "gte", "lte", "date"],
    models.EmailField: ["exact", "icontains", "istartswith"],
    models.IntegerField: ["exact", "gte", "lte", "gt", "lt", "in"],
    models.JSONField: ["exact", "in"],
    models.PositiveIntegerField: ["exact", "gte", "lte", "gt", "lt", "in"],
    models.TextField: ["exact", "icontains"],
}


# Custom filter for Postgres ArrayFields
class ArrayFieldContainsFilter(django_filters.BaseInFilter, django_filters.CharFilter):
    """
    Accepts comma-separated values and applies icontains per term (AND logic).
    e.g. ?diagnoses=Neuroblastoma,Glioma matches projects containing both.
    NOTE: Swap the loop for Q objects if you want OR logic instead.
    """

    def filter(self, qs: QuerySet, value: Any) -> QuerySet:
        if not value:
            return qs
        for term in value:
            qs = qs.filter(**{f"{self.field_name}__icontains": term.strip()})
        return qs


# Custom FilterSet mixin for dynamic key-value pairs stored on a related model
class RelatedKeyValueFilterMixin:
    """
    Treats dynamic query params as key-value pairs on a related model(e.g., ?a=abc&has_b=true)
    Each pair must match the same related record without duplicates, and multiple pairs are ANDed.
    Subclasses must define and implement:
    - key_value_relation: relation name on the filtered model
    - key_field: the field containing the dynamic param names on the relation model
    - get_value_q :to match the raw query param value against the related model's value columns

    NOTE: Must precede the FilterSet class in the bases to override filter_queryset.
    """

    key_value_relation = ""
    key_field = ""

    # Pagination and ordering params are reserved and should not be interpreted as dynamic keys.
    RESERVED_PARAMS = {
        LimitOffsetPagination.limit_query_param,
        LimitOffsetPagination.offset_query_param,
        api_settings.ORDERING_PARAM,
    }

    def get_value_q(self, value: str) -> Q:
        """
        Transform the incoming value string into a database condition.
        """
        raise NotImplementedError

    def filter_queryset(self, queryset: QuerySet) -> QuerySet:
        queryset = super().filter_queryset(queryset)
        # Retrieve the related_name defined in the filtered model's relationship field
        relation = queryset.model._meta.get_field(self.key_value_relation)
        # Reverse relationship lookup from the related model back to the filtered model
        outer_lookup = relation.remote_field.name
        # Identify dynamic params
        keys = self.data.keys() - self.filters.keys() - self.RESERVED_PARAMS
        for key in keys:
            for value in self.data.getlist(key):
                # Exists subquery keeps key and value on the same related record
                queryset = queryset.filter(
                    Exists(
                        relation.related_model.objects.filter(
                            self.get_value_q(value),
                            **{self.key_field: key, outer_lookup: OuterRef("pk")},
                        )
                    )
                )

        return queryset


# FilterSet Factory
def build_auto_filterset(
    model,
    auto_fields: list[str] = [],
    extra_fields: dict[str, list[str]] = {},
    extra_filters: dict = {},
) -> type[filters.FilterSet]:
    """
    Introspects a model and builds a FilterSet with sensible lookup expressions
    per field type. ArrayFields get icontains via ArrayFieldContainsFilter.
    Args:
        model:          The Django model class to build a FilterSet for.
        auto_fields:    Optional allowlist of field names. Use this
                        to keep your public API surface intentional.
        extra_fields:   Additional model fields included in the public API
                        e.g. {"project__scpca_id": ["exact"]}.
        extra_filters:  Optional dict of additional filter instances to mix in,
                        excluded from the public API
                        e.g. {"in_stock": MyCustomFilter(...)}.
    """
    declared_filters = {}
    meta_fields = {}

    model_name_fields = {field.name: field for field in model._meta.get_fields()}

    for field_name in auto_fields:
        try:
            field = model_name_fields[field_name]
        except KeyError:
            raise KeyError(f"{field_name} does not exit on {model}.")

        if field.is_relation and (field.one_to_many or field.many_to_many):
            # Skip reverse relations and ManyToMany
            continue

        # ArrayField: use custom filter, one filter per field
        if isinstance(field, ArrayField):
            declared_filters[field.name] = ArrayFieldContainsFilter(field_name=field.name)
            continue

        # Standard field types: use dict-style meta fields for multi-lookup support
        for field_type, lookups in FILTER_LOOKUPS.items():
            if isinstance(field, field_type):
                # create copy to accommodate mutability of the list
                meta_fields[field.name] = list(lookups)
                if field.null:
                    meta_fields[field.name].append("isnull")
                break

    if extra_fields:
        meta_fields.update(extra_fields)

    if extra_filters:
        declared_filters.update(extra_filters)

    meta = type("Meta", (), {"model": model, "fields": meta_fields})
    attrs = {"Meta": meta, **declared_filters}

    return type(f"{model.__name__}AutoFilterSet", (filters.FilterSet,), attrs)
