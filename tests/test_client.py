"""Tests for the top-level client and public API surface."""

import responses

import mbta
from mbta import MBTAClient
from mbta._http import DEFAULT_BASE_URL


def test_client_exposes_all_endpoints():
    client = MBTAClient()
    for name in (
        "alerts",
        "facilities",
        "live_facilities",
        "lines",
        "predictions",
        "routes",
        "route_patterns",
        "schedules",
        "services",
        "shapes",
        "stops",
        "stop_events",
        "trips",
        "vehicles",
    ):
        assert hasattr(client, name), name


def test_endpoints_share_one_transport():
    client = MBTAClient()
    assert client.routes._transport is client.stops._transport


@responses.activate
def test_context_manager_usage():
    responses.get(f"{DEFAULT_BASE_URL}/routes", json={"data": []})
    with MBTAClient(api_key="k") as client:
        client.routes.list()
    assert responses.calls[0].request.headers["x-api-key"] == "k"


def test_public_api_exports_resolve():
    for name in mbta.__all__:
        assert getattr(mbta, name) is not None, name
