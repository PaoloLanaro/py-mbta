"""Vehicle model."""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime

from mbta._jsonapi import Resource
from mbta.models.base import Model, parse_datetime, register, rel_id
from mbta.models.common import Carriage

__all__ = ["Vehicle"]


@register("vehicle")
@dataclass
class Vehicle(Model):
    """The current real-time state of a vehicle."""

    label: str = ""
    current_status: str = ""
    current_stop_sequence: int | None = None
    direction_id: int = 0
    latitude: float | None = None
    longitude: float | None = None
    bearing: int | None = None
    speed: float | None = None
    occupancy_status: str | None = None
    revenue_status: str | None = None
    updated_at: datetime | None = None
    carriages: list[Carriage] = field(default_factory=list)
    route_id: str | None = None
    stop_id: str | None = None
    trip_id: str | None = None

    @classmethod
    def _from_resource(cls, resource: Resource) -> "Vehicle":
        a = resource.attributes
        return cls(
            id=resource.id,
            label=a.get("label", ""),
            current_status=a.get("current_status", ""),
            current_stop_sequence=a.get("current_stop_sequence"),
            direction_id=a.get("direction_id", 0),
            latitude=a.get("latitude"),
            longitude=a.get("longitude"),
            bearing=a.get("bearing"),
            speed=a.get("speed"),
            occupancy_status=a.get("occupancy_status"),
            revenue_status=a.get("revenue_status") or a.get("revenue"),
            updated_at=parse_datetime(a.get("updated_at")),
            carriages=[Carriage.from_dict(c) for c in a.get("carriages") or []],
            route_id=rel_id(resource, "route"),
            stop_id=rel_id(resource, "stop"),
            trip_id=rel_id(resource, "trip"),
        )
