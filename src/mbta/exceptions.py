"""Exception hierarchy for py-mbta.

All errors raised by this library derive from :class:`MBTAError`, so
consumers can catch a single type to handle anything the wrapper raises.

Two broad families exist:

* :class:`MBTATransportError` -- the request never completed (network
  failure, timeout, DNS, etc.).
* :class:`MBTAAPIError` -- the API answered with an error response.
  Subclasses map well-known HTTP status codes so callers can handle
  specific conditions (e.g. :class:`RateLimitError`).
"""

from __future__ import annotations

__all__ = [
    "MBTAError",
    "MBTATransportError",
    "MBTAAPIError",
    "BadRequestError",
    "AuthenticationError",
    "NotFoundError",
    "NotAcceptableError",
    "RateLimitError",
    "ServerError",
]


class MBTAError(Exception):
    """Base class for every exception raised by py-mbta."""


class MBTATransportError(MBTAError):
    """The HTTP request could not be completed (network error, timeout...).

    The original exception, when available, is attached as ``__cause__``.
    """


class MBTAAPIError(MBTAError):
    """The MBTA API returned an error response.

    Attributes:
        status_code: HTTP status code of the response.
        errors: The parsed JSON:API ``errors`` array from the response
            body, if present. Each item is a dict that may contain keys
            such as ``code``, ``status``, ``detail``, and ``source``.
    """

    def __init__(self, message: str, *, status_code: int, errors: list[dict] | None = None):
        super().__init__(message)
        self.status_code = status_code
        self.errors = errors or []


class BadRequestError(MBTAAPIError):
    """400 -- the request was malformed (e.g. an invalid filter or param)."""


class AuthenticationError(MBTAAPIError):
    """401/403 -- missing, invalid, or unauthorized API key."""


class NotFoundError(MBTAAPIError):
    """404 -- the requested resource does not exist."""


class NotAcceptableError(MBTAAPIError):
    """406 -- the requested content type is not supported."""


class RateLimitError(MBTAAPIError):
    """429 -- rate limit exceeded.

    Attributes:
        retry_after: Seconds to wait before retrying, when the API
            provides a ``Retry-After``/rate-limit reset header.
    """

    def __init__(
        self,
        message: str,
        *,
        status_code: int = 429,
        errors: list[dict] | None = None,
        retry_after: float | None = None,
    ):
        super().__init__(message, status_code=status_code, errors=errors)
        self.retry_after = retry_after


class ServerError(MBTAAPIError):
    """5xx -- the MBTA API had an internal problem."""


_STATUS_TO_ERROR: dict[int, type[MBTAAPIError]] = {
    400: BadRequestError,
    401: AuthenticationError,
    403: AuthenticationError,
    404: NotFoundError,
    406: NotAcceptableError,
    429: RateLimitError,
}


def error_for_status(
    status_code: int,
    errors: list[dict] | None = None,
    retry_after: float | None = None,
) -> MBTAAPIError:
    """Build the most specific :class:`MBTAAPIError` for an HTTP status.

    Args:
        status_code: HTTP status code from the response.
        errors: Parsed JSON:API ``errors`` array, if any.
        retry_after: Parsed retry hint for 429 responses.
    """
    detail = ""
    if errors:
        detail = "; ".join(str(e.get("detail") or e.get("code") or "") for e in errors).strip("; ")
    message = f"MBTA API returned {status_code}" + (f": {detail}" if detail else "")

    if status_code == 429:
        return RateLimitError(message, errors=errors, retry_after=retry_after)
    cls = _STATUS_TO_ERROR.get(status_code)
    if cls is not None:
        return cls(message, status_code=status_code, errors=errors)
    if status_code >= 500:
        return ServerError(message, status_code=status_code, errors=errors)
    return MBTAAPIError(message, status_code=status_code, errors=errors)
