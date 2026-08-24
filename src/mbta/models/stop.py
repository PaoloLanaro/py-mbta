"""Stop model."""

from __future__ import annotations

from dataclasses import dataclass

from mbta._jsonapi import Resource
from mbta.models.base import Model, register, rel_id

__all__ = ["Stop"]


@register("stop")
@dataclass
class Stop(Model):
    """A stop, station, entrance, or generic node in the transit network."""

    name: str = ""
    latitude: float | None = None
    longitude: float | None = None
    location_type: int = 0
    wheelchair_boarding: int = 0
    description: str | None = None
    address: str | None = None
    municipality: str | None = None
    at_street: str | None = None
    on_street: str | None = None
    platform_code: str | None = None
    platform_name: str | None = None
    vehicle_type: int | None = None
    parent_station_id: str | None = None
    zone_id: str | None = None

    @classmethod
    def _from_resource(cls, resource: Resource) -> "Stop":
        a = resource.attributes
        return cls(
            id=resource.id,
            name=a.get("name", ""),
            latitude=a.get("latitude"),
            longitude=a.get("longitude"),
            location_type=a.get("location_type", 0),
            wheelchair_boarding=a.get("wheelchair_boarding", 0),
            description=a.get("description"),
            address=a.get("address"),
            municipality=a.get("municipality"),
            at_street=a.get("at_street"),
            on_street=a.get("on_street"),
            platform_code=a.get("platform_code"),
            platform_name=a.get("platform_name"),
            vehicle_type=a.get("vehicle_type"),
            parent_station_id=rel_id(resource, "parent_station"),
            zone_id=rel_id(resource, "zone"),
        )
