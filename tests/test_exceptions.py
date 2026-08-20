"""Tests for the exception hierarchy."""

import pytest

from mbta.exceptions import (
    AuthenticationError,
    BadRequestError,
    MBTAAPIError,
    MBTAError,
    NotAcceptableError,
    NotFoundError,
    RateLimitError,
    ServerError,
    error_for_status,
)


@pytest.mark.parametrize(
    ("status", "expected"),
    [
        (400, BadRequestError),
        (401, AuthenticationError),
        (403, AuthenticationError),
        (404, NotFoundError),
        (406, NotAcceptableError),
        (429, RateLimitError),
        (500, ServerError),
        (503, ServerError),
        (418, MBTAAPIError),
    ],
)
def test_error_for_status_maps_to_specific_class(status, expected):
    err = error_for_status(status)
    assert type(err) is expected
    assert err.status_code == status
    assert isinstance(err, MBTAError)


def test_error_message_includes_jsonapi_detail():
    err = error_for_status(400, errors=[{"detail": "Invalid filter", "code": "bad_request"}])
    assert "400" in str(err)
    assert "Invalid filter" in str(err)
    assert err.errors[0]["code"] == "bad_request"


def test_rate_limit_error_carries_retry_after():
    err = error_for_status(429, retry_after=12.5)
    assert isinstance(err, RateLimitError)
    assert err.retry_after == 12.5


def test_errors_default_to_empty_list():
    err = MBTAAPIError("boom", status_code=500)
    assert err.errors == []
