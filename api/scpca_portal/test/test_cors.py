from django.conf import settings
from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase


class TestCors(APITestCase):
    def test_preflight_allows_analytics_headers(self):
        response = self.client.options(
            reverse("projects-list"),
            HTTP_ORIGIN="https://scpca.alexslemonade.org",
            HTTP_ACCESS_CONTROL_REQUEST_METHOD="GET",
            HTTP_ACCESS_CONTROL_REQUEST_HEADERS=", ".join(settings.ANALYTICS_HEADERS),
        )

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        allowed_headers = {
            header.strip() for header in response["Access-Control-Allow-Headers"].split(",")
        }
        for header in settings.ANALYTICS_HEADERS:
            self.assertIn(header, allowed_headers)
