"""Shared value objects embedded in resource attributes."""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime
from typing import Any

from mbta.models.base import parse_datetime

__all__ = ["ActivePeriod", "InformedEntity", "FacilityProperty", "Carriage"]


@dataclass(frozen=True)
class ActivePeriod:
    """A time window during which an alert is active."""

    start: datetime | None
    end: datetime | None

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> "ActivePeriod":
        return cls(start=parse_datetime(data.get("start")), end=parse_datetime(data.get("end")))


@dataclass(frozen=True)
class InformedEntity:
    """A service, route, stop, trip, or facility affected by an alert."""

    activities: list[str]
    direction_id: int | None = None
    facility: str | None = None
    route: str | None = None
    route_type: int | None = None
    stop: str | None = None
    trip: str | None = None

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> "InformedEntity":
        return cls(
            activities=list(data.get("activities") or []),
            direction_id=data.get("direction_id"),
            facility=data.get("facility"),
            route=data.get("route"),
            route_type=data.get("route_type"),
            stop=data.get("stop"),
            trip=data.get("trip"),
        )


@dataclass(frozen=True)
class FacilityProperty:
    """A name/value pair describing a facility."""

    name: str
    value: str | int | None

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> "FacilityProperty":
        return cls(name=data.get("name", ""), value=data.get("value"))


@dataclass(frozen=True)
class Carriage:
    """Per-carriage occupancy details for a vehicle."""

    label: str | None = None
    occupancy_status: str | None = None
    occupancy_percentage: int | None = None

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> "Carriage":
        return cls(
            label=data.get("label"),
            occupancy_status=data.get("occupancy_status"),
            occupancy_percentage=data.get("occupancy_percentage"),
        )
