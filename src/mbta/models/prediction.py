"""Prediction, Schedule, and StopEvent models."""

from __future__ import annotations

from dataclasses import dataclass
from datetime import date, datetime

from mbta._jsonapi import Resource
from mbta.models.base import Model, parse_date, parse_datetime, register, rel_id

__all__ = ["Prediction", "Schedule", "StopEvent"]


@register("prediction")
@dataclass
class Prediction(Model):
    """A real-time arrival/departure prediction for a stop."""

    arrival_time: datetime | None = None
    departure_time: datetime | None = None
    arrival_uncertainty: int | None = None
    departure_uncertainty: int | None = None
    direction_id: int = 0
    stop_sequence: int | None = None
    status: str | None = None
    schedule_relationship: str | None = None
    trip_headsign: str | None = None
    last_trip: bool = False
    revenue_status: str | None = None
    update_type: str | None = None
    route_id: str | None = None
    stop_id: str | None = None
    trip_id: str | None = None
    vehicle_id: str | None = None
    schedule_id: str | None = None

    @classmethod
    def _from_resource(cls, resource: Resource) -> "Prediction":
        a = resource.attributes
        return cls(
            id=resource.id,
            arrival_time=parse_datetime(a.get("arrival_time")),
            departure_time=parse_datetime(a.get("departure_time")),
            arrival_uncertainty=a.get("arrival_uncertainty"),
            departure_uncertainty=a.get("departure_uncertainty"),
            direction_id=a.get("direction_id", 0),
            stop_sequence=a.get("stop_sequence"),
            status=a.get("status"),
            schedule_relationship=a.get("schedule_relationship"),
            trip_headsign=a.get("trip_headsign"),
            last_trip=a.get("last_trip", False),
            revenue_status=a.get("revenue_status") or a.get("revenue"),
            update_type=a.get("update_type"),
            route_id=rel_id(resource, "route"),
            stop_id=rel_id(resource, "stop"),
            trip_id=rel_id(resource, "trip"),
            vehicle_id=rel_id(resource, "vehicle"),
            schedule_id=rel_id(resource, "schedule"),
        )


@register("schedule")
@dataclass
class Schedule(Model):
    """A scheduled arrival/departure of a trip at a stop."""

    arrival_time: datetime | None = None
    departure_time: datetime | None = None
    direction_id: int = 0
    stop_sequence: int = 0
    stop_headsign: str | None = None
    pickup_type: int = 0
    drop_off_type: int = 0
    timepoint: bool = False
    route_id: str | None = None
    stop_id: str | None = None
    trip_id: str | None = None
    prediction_id: str | None = None

    @classmethod
    def _from_resource(cls, resource: Resource) -> "Schedule":
        a = resource.attributes
        return cls(
            id=resource.id,
            arrival_time=parse_datetime(a.get("arrival_time")),
            departure_time=parse_datetime(a.get("departure_time")),
            direction_id=a.get("direction_id", 0),
            stop_sequence=a.get("stop_sequence", 0),
            stop_headsign=a.get("stop_headsign"),
            pickup_type=a.get("pickup_type", 0),
            drop_off_type=a.get("drop_off_type", 0),
            timepoint=a.get("timepoint", False),
            route_id=rel_id(resource, "route"),
            stop_id=rel_id(resource, "stop"),
            trip_id=rel_id(resource, "trip"),
            prediction_id=rel_id(resource, "prediction"),
        )


@register("stop_event")
@dataclass
class StopEvent(Model):
    """An actual (historical) arrival/departure of a vehicle at a stop."""

    arrived: datetime | None = None
    departed: datetime | None = None
    direction_id: int = 0
    stop_sequence: int = 0
    revenue: str | None = None
    start_date: date | None = None
    route_id: str | None = None
    stop_id: str | None = None
    trip_id: str | None = None
    vehicle_id: str | None = None

    @classmethod
    def _from_resource(cls, resource: Resource) -> "StopEvent":
        a = resource.attributes
        return cls(
            id=resource.id,
            arrived=parse_datetime(a.get("arrived")),
            departed=parse_datetime(a.get("departed")),
            direction_id=a.get("direction_id", 0),
            stop_sequence=a.get("stop_sequence", 0),
            revenue=a.get("revenue"),
            start_date=parse_date(a.get("start_date")),
            route_id=a.get("route_id") or rel_id(resource, "route"),
            stop_id=a.get("stop_id") or rel_id(resource, "stop"),
            trip_id=a.get("trip_id") or rel_id(resource, "trip"),
            vehicle_id=a.get("vehicle_id") or rel_id(resource, "vehicle"),
        )
