"""Tests for the HTTP transport layer."""

import pytest
import requests
import responses

from mbta._http import DEFAULT_BASE_URL, Transport
from mbta.exceptions import (
    AuthenticationError,
    MBTATransportError,
    NotFoundError,
    RateLimitError,
)


@responses.activate
def test_get_returns_parsed_json():
    responses.get(f"{DEFAULT_BASE_URL}/routes", json={"data": []})
    transport = Transport()
    assert transport.get("/routes") == {"data": []}


@responses.activate
def test_api_key_sent_as_header():
    responses.get(f"{DEFAULT_BASE_URL}/routes", json={"data": []})
    Transport(api_key="secret").get("/routes")
    assert responses.calls[0].request.headers["x-api-key"] == "secret"


@responses.activate
def test_no_api_key_header_when_anonymous():
    responses.get(f"{DEFAULT_BASE_URL}/routes", json={"data": []})
    Transport().get("/routes")
    assert "x-api-key" not in responses.calls[0].request.headers


@responses.activate
def test_params_are_passed_through():
    responses.get(f"{DEFAULT_BASE_URL}/stops", json={"data": []})
    Transport().get("/stops", params={"filter[route]": "Red"})
    assert "filter%5Broute%5D=Red" in responses.calls[0].request.url


@responses.activate
def test_absolute_url_used_verbatim():
    responses.get(f"{DEFAULT_BASE_URL}/stops?page%5Boffset%5D=10", json={"data": []})
    Transport().get(f"{DEFAULT_BASE_URL}/stops?page%5Boffset%5D=10")
    assert len(responses.calls) == 1


@responses.activate
def test_error_status_raises_typed_exception():
    responses.get(
        f"{DEFAULT_BASE_URL}/routes/nope",
        json={"errors": [{"code": "not_found", "status": "404"}]},
        status=404,
    )
    with pytest.raises(NotFoundError) as excinfo:
        Transport().get("/routes/nope")
    assert excinfo.value.status_code == 404
    assert excinfo.value.errors[0]["code"] == "not_found"


@responses.activate
def test_forbidden_raises_authentication_error():
    responses.get(f"{DEFAULT_BASE_URL}/routes", json={"errors": []}, status=403)
    with pytest.raises(AuthenticationError):
        Transport().get("/routes")


@responses.activate
def test_rate_limit_carries_retry_after():
    responses.get(
        f"{DEFAULT_BASE_URL}/routes",
        json={"errors": []},
        status=429,
        headers={"x-ratelimit-reset": "42"},
    )
    with pytest.raises(RateLimitError) as excinfo:
        Transport().get("/routes")
    assert excinfo.value.retry_after == 42.0


@responses.activate
def test_network_failure_raises_transport_error():
    responses.get(f"{DEFAULT_BASE_URL}/routes", body=requests.ConnectionError("boom"))
    with pytest.raises(MBTATransportError):
        Transport().get("/routes")


@responses.activate
def test_invalid_json_raises_transport_error():
    responses.get(f"{DEFAULT_BASE_URL}/routes", body="<html>not json</html>")
    with pytest.raises(MBTATransportError):
        Transport().get("/routes")
