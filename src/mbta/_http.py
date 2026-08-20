"""Layer 1: HTTP transport.

This module knows how to talk HTTP to the MBTA API -- base URL, API key
header, timeouts, and mapping error responses to typed exceptions. It
knows nothing about MBTA resources or JSON:API structure beyond pulling
the ``errors`` array out of failed responses.

The transport is deliberately small and behind an interface-like
surface (a single ``get`` method returning parsed JSON) so an async
implementation can be added later without touching upper layers.
"""

from __future__ import annotations

from typing import Any

import requests

from mbta.exceptions import MBTATransportError, error_for_status

DEFAULT_BASE_URL = "https://api-v3.mbta.com"
DEFAULT_TIMEOUT = 30.0


class Transport:
    """Synchronous HTTP transport backed by a persistent requests session.

    Args:
        api_key: MBTA API key. Optional -- the API allows anonymous
            access with lower rate limits.
        base_url: Root URL of the API.
        timeout: Per-request timeout in seconds.
        session: Optionally inject a pre-configured session (useful for
            testing or custom retry adapters).
    """

    def __init__(
        self,
        api_key: str | None = None,
        *,
        base_url: str = DEFAULT_BASE_URL,
        timeout: float = DEFAULT_TIMEOUT,
        session: requests.Session | None = None,
    ):
        self.base_url = base_url.rstrip("/")
        self.timeout = timeout
        self._session = session or requests.Session()
        self._session.headers["Accept"] = "application/vnd.api+json"
        if api_key:
            self._session.headers["x-api-key"] = api_key

    def get(self, path: str, params: dict[str, Any] | None = None) -> dict[str, Any]:
        """Issue a GET request and return the parsed JSON body.

        Args:
            path: Path relative to the base URL (e.g. ``/routes``), or a
                fully-qualified URL (used to follow pagination links).
            params: Query parameters, already flattened to strings.

        Raises:
            MBTATransportError: If the request could not complete.
            MBTAAPIError: If the API responded with an error status.
        """
        url = path if path.startswith("http") else f"{self.base_url}/{path.lstrip('/')}"
        try:
            response = self._session.get(url, params=params, timeout=self.timeout)
        except requests.RequestException as exc:
            raise MBTATransportError(f"Request to {url} failed: {exc}") from exc

        if response.status_code >= 400:
            raise error_for_status(
                response.status_code,
                errors=_extract_errors(response),
                retry_after=_extract_retry_after(response),
            )

        try:
            return response.json()
        except ValueError as exc:
            raise MBTATransportError(f"Response from {url} was not valid JSON") from exc

    def close(self) -> None:
        """Release the underlying HTTP session."""
        self._session.close()


def _extract_errors(response: requests.Response) -> list[dict] | None:
    """Pull the JSON:API ``errors`` array out of an error response, if any."""
    try:
        body = response.json()
    except ValueError:
        return None
    errors = body.get("errors") if isinstance(body, dict) else None
    return errors if isinstance(errors, list) else None


def _extract_retry_after(response: requests.Response) -> float | None:
    """Parse a retry hint from 429 responses (Retry-After or reset header)."""
    for header in ("Retry-After", "x-ratelimit-reset"):
        value = response.headers.get(header)
        if value is not None:
            try:
                return float(value)
            except ValueError:
                continue
    return None
