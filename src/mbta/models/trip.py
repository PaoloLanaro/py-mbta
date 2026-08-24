"""Trip and Occupancy models."""

from __future__ import annotations

from dataclasses import dataclass

from mbta._jsonapi import Resource
from mbta.models.base import Model, register, rel_id

__all__ = ["Trip", "Occupancy"]


@register("trip")
@dataclass
class Trip(Model):
    """A journey of a vehicle through a set of stops on a single service day."""

    headsign: str = ""
    name: str = ""
    block_id: str = ""
    direction_id: int = 0
    bikes_allowed: int = 0
    wheelchair_accessible: int = 0
    revenue_status: str | None = None
    route_id: str | None = None
    route_pattern_id: str | None = None
    service_id: str | None = None
    shape_id: str | None = None

    @classmethod
    def _from_resource(cls, resource: Resource) -> "Trip":
        a = resource.attributes
        return cls(
            id=resource.id,
            headsign=a.get("headsign", ""),
            name=a.get("name", ""),
            block_id=a.get("block_id", ""),
            direction_id=a.get("direction_id", 0),
            bikes_allowed=a.get("bikes_allowed", 0),
            wheelchair_accessible=a.get("wheelchair_accessible", 0),
            revenue_status=a.get("revenue_status") or a.get("revenue"),
            route_id=rel_id(resource, "route"),
            route_pattern_id=rel_id(resource, "route_pattern"),
            service_id=rel_id(resource, "service"),
            shape_id=rel_id(resource, "shape"),
        )


@register("occupancy")
@dataclass
class Occupancy(Model):
    """Crowding information for a trip."""

    status: str = ""
    percentage: int | None = None

    @classmethod
    def _from_resource(cls, resource: Resource) -> "Occupancy":
        a = resource.attributes
        return cls(id=resource.id, status=a.get("status", ""), percentage=a.get("percentage"))
