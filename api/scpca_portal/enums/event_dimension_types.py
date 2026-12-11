from django.db.models import TextChoices


class EventDimensionTypes(TextChoices):
    BOOL = "bool"
    INT = "int"
    STR = "str"
    NONE = "none"
