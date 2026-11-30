import os

DJANGO_CONFIGURATION = os.environ.get("DJANGO_CONFIGURATION", "Local")

if DJANGO_CONFIGURATION == "Test":
    from scpca_portal.config.test import Test  # noqa
elif DJANGO_CONFIGURATION == "Local":
    from scpca_portal.config.local import Local  # noqa
elif DJANGO_CONFIGURATION == "Cloud":
    from scpca_portal.config.cloud import Cloud  # noqa
