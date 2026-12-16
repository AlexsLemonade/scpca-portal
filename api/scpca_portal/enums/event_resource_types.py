from django.db.models import TextChoices


class EventResourceTypes(TextChoices):
    CCDL_DATASET = "ccdl-datasets", "CCDLDataset"
    USER_DATASET = "datasets", "UserDataset"
