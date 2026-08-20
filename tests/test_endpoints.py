"""Tests for concrete endpoints (query param construction + decoding)."""

from urllib.parse import parse_qs, urlparse

import pytest
import responses

from mbta._http import DEFAULT_BASE_URL, Transport
from mbta.endpoints import (
    AlertsEndpoint,
    FacilitiesEndpoint,
    LinesEndpoint,
    LiveFacilitiesEndpoint,
    PredictionsEndpoint,
    RoutePatternsEndpoint,
    RoutesEndpoint,
    SchedulesEndpoint,
    ServicesEndpoint,
    ShapesEndpoint,
    StopEventsEndpoint,
    StopsEndpoint,
    TripsEndpoint,
    VehiclesEndpoint,
)
from mbta.models import Prediction, Route, Stop


def _query(call):
    return parse_qs(urlparse(call.request.url).query)


@responses.activate
def test_routes_list_builds_filters():
    responses.get(f"{DEFAULT_BASE_URL}/routes", json={"data": []})
    RoutesEndpoint(Transport()).list(type=[0, 1], stop="place-sstat", listed_route=True)
    q = _query(responses.calls[0])
    assert q["filter[type]"] == ["0,1"]
    assert q["filter[stop]"] == ["place-sstat"]
    assert q["filter[listed_route]"] == ["true"]


@responses.activate
def test_routes_get_returns_route_model():
    responses.get(
        f"{DEFAULT_BASE_URL}/routes/Red",
        json={"data": {"type": "route", "id": "Red", "attributes": {"long_name": "Red Line"}}},
    )
    route = RoutesEndpoint(Transport()).get("Red")
    assert isinstance(route, Route)
    assert route.long_name == "Red Line"


@responses.activate
def test_predictions_list_with_include():
    responses.get(
        f"{DEFAULT_BASE_URL}/predictions",
        json={
            "data": [
                {
                    "type": "prediction",
                    "id": "p1",
                    "attributes": {"direction_id": 0},
                    "relationships": {"route": {"data": {"type": "route", "id": "Red"}}},
                }
            ],
            "included": [{"type": "route", "id": "Red", "attributes": {"long_name": "Red Line"}}],
        },
    )
    page = PredictionsEndpoint(Transport()).list(stop="70061", include=["route"])
    q = _query(responses.calls[0])
    assert q["filter[stop]"] == ["70061"]
    assert q["include"] == ["route"]
    prediction = page[0]
    assert isinstance(prediction, Prediction)
    assert prediction.related["route"].long_name == "Red Line"


@responses.activate
def test_stops_geographic_filters():
    responses.get(f"{DEFAULT_BASE_URL}/stops", json={"data": []})
    StopsEndpoint(Transport()).list(latitude=42.35, longitude=-71.06, radius=0.01)
    q = _query(responses.calls[0])
    assert q["filter[latitude]"] == ["42.35"]
    assert q["filter[radius]"] == ["0.01"]


@responses.activate
def test_stops_get():
    responses.get(
        f"{DEFAULT_BASE_URL}/stops/place-sstat",
        json={"data": {"type": "stop", "id": "place-sstat", "attributes": {"name": "South Station"}}},
    )
    stop = StopsEndpoint(Transport()).get("place-sstat")
    assert isinstance(stop, Stop)
    assert stop.name == "South Station"


@responses.activate
def test_schedules_time_window():
    responses.get(f"{DEFAULT_BASE_URL}/schedules", json={"data": []})
    SchedulesEndpoint(Transport()).list(route="Red", min_time="07:00", max_time="09:00")
    q = _query(responses.calls[0])
    assert q["filter[min_time]"] == ["07:00"]
    assert q["filter[max_time]"] == ["09:00"]


@responses.activate
def test_alerts_filters():
    responses.get(f"{DEFAULT_BASE_URL}/alerts", json={"data": []})
    AlertsEndpoint(Transport()).list(activity=["BOARD", "EXIT"], severity=[7, 8], datetime="NOW")
    q = _query(responses.calls[0])
    assert q["filter[activity]"] == ["BOARD,EXIT"]
    assert q["filter[severity]"] == ["7,8"]
    assert q["filter[datetime]"] == ["NOW"]


@pytest.mark.parametrize(
    ("endpoint_cls", "path", "kwargs"),
    [
        (FacilitiesEndpoint, "/facilities", {"type": "ELEVATOR"}),
        (LiveFacilitiesEndpoint, "/live_facilities", {"id": "park-1"}),
        (LinesEndpoint, "/lines", {"id": "line-Red"}),
        (RoutePatternsEndpoint, "/route_patterns", {"route": "Red", "canonical": True}),
        (ServicesEndpoint, "/services", {"route": "Red"}),
        (ShapesEndpoint, "/shapes", {"route": "Red"}),
        (StopEventsEndpoint, "/stop_events", {"route": "Red"}),
        (TripsEndpoint, "/trips", {"route": "Red"}),
        (VehiclesEndpoint, "/vehicles", {"route": "Red"}),
    ],
)
@responses.activate
def test_each_endpoint_hits_its_path(endpoint_cls, path, kwargs):
    responses.get(f"{DEFAULT_BASE_URL}{path}", json={"data": []})
    page = endpoint_cls(Transport()).list(**kwargs)
    assert len(page) == 0
    assert len(responses.calls) == 1


@responses.activate
def test_endpoint_iter_paginates():
    next_url = f"{DEFAULT_BASE_URL}/vehicles?page%5Boffset%5D=1"
    responses.get(
        f"{DEFAULT_BASE_URL}/vehicles",
        json={
            "data": [{"type": "vehicle", "id": "v1", "attributes": {}}],
            "links": {"next": next_url},
        },
    )
    responses.get(next_url, json={"data": [{"type": "vehicle", "id": "v2", "attributes": {}}]})
    ids = [v.id for v in VehiclesEndpoint(Transport()).iter(route="Red", page_limit=1)]
    assert ids == ["v1", "v2"]
