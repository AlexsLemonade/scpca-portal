from fnmatch import fnmatchcase

from django.conf import settings

from corsheaders.middleware import CorsMiddleware as BaseCorsMiddleware

REQUEST_HEADERS_KEY = "Access-Control-Request-Headers"
RESPONSE_ALLOW_HEADERS_KEY = "Access-Control-Allow-Headers"


class CorsMiddleware(BaseCorsMiddleware):
    """django-cors-headers CorsMiddleware that also allows the API's custom headers:
    API_KEY_HEADER always, and any requested header matching SCPCA_HEADERS."""

    def add_response_headers(self, request, response):
        response = super().add_response_headers(request, response)

        # The parent only sets Allow-Headers on OPTIONS requests from an allowed origin;
        # anything else (other methods, no/denied Origin) passes through untouched
        if RESPONSE_ALLOW_HEADERS_KEY not in response:
            return response

        request_headers = [
            h.strip().lower() for h in request.headers.get(REQUEST_HEADERS_KEY, "").split(",")
        ]

        scpca_headers = [h for h in request_headers if fnmatchcase(h, settings.SCPCA_HEADERS)]
        custom_headers = [settings.API_KEY_HEADER] + scpca_headers

        already_allowed_headers = [
            h.strip() for h in response[RESPONSE_ALLOW_HEADERS_KEY].split(",") if h.strip()
        ]
        response[RESPONSE_ALLOW_HEADERS_KEY] = ", ".join(
            dict.fromkeys(already_allowed_headers + custom_headers)
        )

        return response
