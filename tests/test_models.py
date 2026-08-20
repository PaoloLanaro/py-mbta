"""Tests for concrete resource models, using realistic API payloads."""

from datetime import date, datetime

from mbta._jsonapi import decode_document
from mbta.models import (
    Alert,
    Facility,
    Line,
    LiveFacility,
    Prediction,
    Route,
    RoutePattern,
    Schedule,
    Service,
    Shape,
    Stop,
    StopEvent,
    Trip,
    Vehicle,
    build_model,
)


def _build(payload):
    return build_model(decode_document({"data": payload}).data)


def test_route():
    route = _build(
        {
            "type": "route",
            "id": "Red",
            "attributes": {
                "long_name": "Red Line",
                "short_name": "",
                "description": "Rapid Transit",
                "fare_class": "Rapid Transit",
                "color": "DA291C",
                "text_color": "FFFFFF",
                "type": 1,
                "sort_order": 10010,
                "direction_names": ["South", "North"],
                "direction_destinations": ["Ashmont/Braintree", "Alewife"],
            },
            "relationships": {
                "line": {"data": {"type": "line", "id": "line-Red"}},
                "route_patterns": {"data": [{"type": "route_pattern", "id": "Red-1-0"}]},
            },
        }
    )
    assert isinstance(route, Route)
    assert route.long_name == "Red Line"
    assert route.type == 1
    assert route.line_id == "line-Red"
    assert route.route_pattern_ids == ["Red-1-0"]


def test_line_and_shape_and_route_pattern():
    line = _build({"type": "line", "id": "line-Red", "attributes": {"color": "DA291C", "sort_order": 1}})
    assert isinstance(line, Line) and line.color == "DA291C"

    shape = _build({"type": "shape", "id": "s1", "attributes": {"polyline": "abc"}})
    assert isinstance(shape, Shape) and shape.polyline == "abc"

    rp = _build(
        {
            "type": "route_pattern",
            "id": "Red-1-0",
            "attributes": {"name": "Alewife - Ashmont", "typicality": 1, "canonical": True},
            "relationships": {
                "route": {"data": {"type": "route", "id": "Red"}},
                "representative_trip": {"data": {"type": "trip", "id": "t1"}},
            },
        }
    )
    assert isinstance(rp, RoutePattern)
    assert rp.canonical is True
    assert rp.route_id == "Red"
    assert rp.representative_trip_id == "t1"


def test_stop():
    stop = _build(
        {
            "type": "stop",
            "id": "place-sstat",
            "attributes": {
                "name": "South Station",
                "latitude": 42.352271,
                "longitude": -71.055242,
                "location_type": 1,
                "wheelchair_boarding": 1,
                "municipality": "Boston",
            },
            "relationships": {"parent_station": {"data": None}},
        }
    )
    assert isinstance(stop, Stop)
    assert stop.name == "South Station"
    assert stop.parent_station_id is None


def test_prediction_parses_times():
    prediction = _build(
        {
            "type": "prediction",
            "id": "p1",
            "attributes": {
                "arrival_time": "2017-08-14T15:04:00-04:00",
                "departure_time": None,
                "direction_id": 0,
                "last_trip": True,
            },
            "relationships": {
                "route": {"data": {"type": "route", "id": "Red"}},
                "stop": {"data": {"type": "stop", "id": "70061"}},
                "trip": {"data": {"type": "trip", "id": "t1"}},
                "vehicle": {"data": None},
            },
        }
    )
    assert isinstance(prediction, Prediction)
    assert prediction.arrival_time == datetime.fromisoformat("2017-08-14T15:04:00-04:00")
    assert prediction.departure_time is None
    assert prediction.last_trip is True
    assert prediction.route_id == "Red"
    assert prediction.vehicle_id is None


def test_schedule():
    schedule = _build(
        {
            "type": "schedule",
            "id": "sch1",
            "attributes": {
                "arrival_time": "2017-08-14T15:04:00-04:00",
                "departure_time": "2017-08-14T15:05:00-04:00",
                "stop_sequence": 5,
                "timepoint": True,
            },
            "relationships": {"trip": {"data": {"type": "trip", "id": "t1"}}},
        }
    )
    assert isinstance(schedule, Schedule)
    assert schedule.stop_sequence == 5
    assert schedule.trip_id == "t1"


def test_stop_event():
    ev = _build(
        {
            "type": "stop_event",
            "id": "e1",
            "attributes": {
                "arrived": "2025-01-01T10:00:00-05:00",
                "departed": None,
                "start_date": "2025-01-01",
                "route_id": "Red",
                "stop_id": "70061",
                "trip_id": "t1",
                "vehicle_id": "v1",
            },
        }
    )
    assert isinstance(ev, StopEvent)
    assert ev.start_date == date(2025, 1, 1)
    assert ev.route_id == "Red"


def test_trip():
    trip = _build(
        {
            "type": "trip",
            "id": "t1",
            "attributes": {"headsign": "Alewife", "direction_id": 1, "bikes_allowed": 1},
            "relationships": {
                "route": {"data": {"type": "route", "id": "Red"}},
                "service": {"data": {"type": "service", "id": "svc"}},
                "shape": {"data": {"type": "shape", "id": "sh"}},
            },
        }
    )
    assert isinstance(trip, Trip)
    assert trip.headsign == "Alewife"
    assert trip.shape_id == "sh"


def test_vehicle_with_carriages():
    vehicle = _build(
        {
            "type": "vehicle",
            "id": "v1",
            "attributes": {
                "label": "1877",
                "current_status": "STOPPED_AT",
                "latitude": 42.3,
                "longitude": -71.05,
                "updated_at": "2025-01-01T10:00:00-05:00",
                "carriages": [
                    {"label": "1877", "occupancy_status": "MANY_SEATS_AVAILABLE", "occupancy_percentage": 20}
                ],
            },
            "relationships": {"route": {"data": {"type": "route", "id": "Red"}}},
        }
    )
    assert isinstance(vehicle, Vehicle)
    assert vehicle.carriages[0].occupancy_status == "MANY_SEATS_AVAILABLE"
    assert vehicle.route_id == "Red"


def test_alert_with_periods_and_entities():
    alert = _build(
        {
            "type": "alert",
            "id": "a1",
            "attributes": {
                "header": "Shuttle buses replace service",
                "effect": "SHUTTLE",
                "severity": 7,
                "created_at": "2025-01-01T08:00:00-05:00",
                "active_period": [{"start": "2025-01-01T09:00:00-05:00", "end": None}],
                "informed_entity": [{"activities": ["BOARD"], "route": "Red", "route_type": 1}],
            },
        }
    )
    assert isinstance(alert, Alert)
    assert alert.severity == 7
    assert alert.active_period[0].end is None
    assert alert.informed_entity[0].route == "Red"


def test_service_dates():
    service = _build(
        {
            "type": "service",
            "id": "svc",
            "attributes": {
                "start_date": "2025-01-01",
                "end_date": "2025-03-01",
                "valid_days": [1, 2, 3, 4, 5],
                "added_dates": ["2025-01-20"],
                "removed_dates": [],
            },
        }
    )
    assert isinstance(service, Service)
    assert service.start_date == date(2025, 1, 1)
    assert service.added_dates == [date(2025, 1, 20)]
    assert service.valid_days == [1, 2, 3, 4, 5]


def test_facility_and_live_facility():
    facility = _build(
        {
            "type": "facility",
            "id": "park-1",
            "attributes": {
                "long_name": "Garage",
                "type": "PARKING_AREA",
                "properties": [{"name": "capacity", "value": 100}],
            },
            "relationships": {"stop": {"data": {"type": "stop", "id": "place-sstat"}}},
        }
    )
    assert isinstance(facility, Facility)
    assert facility.properties[0].value == 100
    assert facility.stop_id == "place-sstat"

    live = _build(
        {
            "type": "live-facility",
            "id": "park-1",
            "attributes": {
                "updated_at": "2025-01-01T10:00:00-05:00",
                "properties": [{"name": "utilization", "value": 42}],
            },
        }
    )
    assert isinstance(live, LiveFacility)
    assert live.properties[0].name == "utilization"


def test_hydrated_include_produces_typed_model():
    payload = {
        "data": {
            "type": "prediction",
            "id": "p1",
            "attributes": {"direction_id": 0},
            "relationships": {"route": {"data": {"type": "route", "id": "Red"}}},
        },
        "included": [{"type": "route", "id": "Red", "attributes": {"long_name": "Red Line"}}],
    }
    model = build_model(decode_document(payload).data)
    assert isinstance(model.related["route"], Route)
    assert model.related["route"].long_name == "Red Line"
