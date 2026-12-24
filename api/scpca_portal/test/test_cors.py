from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase


class TestCors(APITestCase):
    def preflight(self, requested_headers):
        return self.client.options(
            reverse("projects-list"),
            HTTP_ORIGIN="https://scpca.alexslemonade.org",
            HTTP_ACCESS_CONTROL_REQUEST_METHOD="GET",
            HTTP_ACCESS_CONTROL_REQUEST_HEADERS=requested_headers,
        )

    def get_allowed_headers(self, response):
        return [header.strip() for header in response["Access-Control-Allow-Headers"].split(",")]

    def test_preflight_allows_api_key_header(self):
        response = self.preflight("api-key")

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIn("api-key", self.get_allowed_headers(response))

    def test_preflight_allows_scpca_headers(self):
        response = self.preflight("scpca-intent, scpca-page")

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        allowed_headers = self.get_allowed_headers(response)
        self.assertIn("scpca-intent", allowed_headers)
        self.assertIn("scpca-page", allowed_headers)

    def test_preflight_does_not_allow_non_scpca_headers(self):
        response = self.preflight("not-scpca")

        # Preflights typically succeed and send 200/204 codes: the browser enforces
        # the allow list, blocking the actual request if a requested header isn't allowed
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertNotIn("not-scpca", self.get_allowed_headers(response))
