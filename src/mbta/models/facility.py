"""Facility and LiveFacility models."""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime

from mbta._jsonapi import Resource
from mbta.models.base import Model, parse_datetime, register, rel_id
from mbta.models.common import FacilityProperty

__all__ = ["Facility", "LiveFacility"]


@register("facility")
@dataclass
class Facility(Model):
    """A station amenity such as an elevator, escalator, or parking lot."""

    long_name: str = ""
    short_name: str = ""
    type: str = ""
    latitude: float | None = None
    longitude: float | None = None
    properties: list[FacilityProperty] = field(default_factory=list)
    stop_id: str | None = None

    @classmethod
    def _from_resource(cls, resource: Resource) -> "Facility":
        a = resource.attributes
        return cls(
            id=resource.id,
            long_name=a.get("long_name", ""),
            short_name=a.get("short_name", ""),
            type=a.get("type", ""),
            latitude=a.get("latitude"),
            longitude=a.get("longitude"),
            properties=[FacilityProperty.from_dict(p) for p in a.get("properties") or []],
            stop_id=rel_id(resource, "stop"),
        )


@register("live_facility")
@register("live-facility")
@dataclass
class LiveFacility(Model):
    """Live status (e.g. parking availability) for a facility."""

    updated_at: datetime | None = None
    properties: list[FacilityProperty] = field(default_factory=list)

    @classmethod
    def _from_resource(cls, resource: Resource) -> "LiveFacility":
        a = resource.attributes
        return cls(
            id=resource.id,
            updated_at=parse_datetime(a.get("updated_at")),
            properties=[FacilityProperty.from_dict(p) for p in a.get("properties") or []],
        )
