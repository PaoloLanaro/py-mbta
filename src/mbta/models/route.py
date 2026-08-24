"""Line, Route, RoutePattern, and Shape models."""

from __future__ import annotations

from dataclasses import dataclass, field

from mbta._jsonapi import Resource
from mbta.models.base import Model, register, rel_id, rel_ids

__all__ = ["Line", "Route", "RoutePattern", "Shape"]


@register("line")
@dataclass
class Line(Model):
    """A grouping of routes presented to riders as a single service."""

    long_name: str = ""
    short_name: str = ""
    color: str = ""
    text_color: str = ""
    sort_order: int = 0

    @classmethod
    def _from_resource(cls, resource: Resource) -> "Line":
        a = resource.attributes
        return cls(
            id=resource.id,
            long_name=a.get("long_name", ""),
            short_name=a.get("short_name", ""),
            color=a.get("color", ""),
            text_color=a.get("text_color", ""),
            sort_order=a.get("sort_order", 0),
        )


@register("route")
@dataclass
class Route(Model):
    """A transit route (subway line, bus route, commuter rail line...)."""

    long_name: str = ""
    short_name: str = ""
    description: str = ""
    fare_class: str = ""
    color: str = ""
    text_color: str = ""
    type: int = 0
    sort_order: int = 0
    listed_route: bool = False
    direction_names: list[str] = field(default_factory=list)
    direction_destinations: list[str] = field(default_factory=list)
    line_id: str | None = None
    route_pattern_ids: list[str] = field(default_factory=list)

    @classmethod
    def _from_resource(cls, resource: Resource) -> "Route":
        a = resource.attributes
        return cls(
            id=resource.id,
            long_name=a.get("long_name", ""),
            short_name=a.get("short_name", ""),
            description=a.get("description", ""),
            fare_class=a.get("fare_class", ""),
            color=a.get("color", ""),
            text_color=a.get("text_color", ""),
            type=a.get("type", 0),
            sort_order=a.get("sort_order", 0),
            listed_route=a.get("listed_route", False),
            direction_names=list(a.get("direction_names") or []),
            direction_destinations=list(a.get("direction_destinations") or []),
            line_id=rel_id(resource, "line"),
            route_pattern_ids=rel_ids(resource, "route_patterns"),
        )


@register("route_pattern")
@dataclass
class RoutePattern(Model):
    """A subset of a route's trips sharing a common stop sequence."""

    name: str = ""
    direction_id: int = 0
    sort_order: int = 0
    typicality: int = 0
    canonical: bool = False
    time_desc: str | None = None
    route_id: str | None = None
    representative_trip_id: str | None = None

    @classmethod
    def _from_resource(cls, resource: Resource) -> "RoutePattern":
        a = resource.attributes
        return cls(
            id=resource.id,
            name=a.get("name", ""),
            direction_id=a.get("direction_id", 0),
            sort_order=a.get("sort_order", 0),
            typicality=a.get("typicality", 0),
            canonical=a.get("canonical", False),
            time_desc=a.get("time_desc"),
            route_id=rel_id(resource, "route"),
            representative_trip_id=rel_id(resource, "representative_trip"),
        )


@register("shape")
@dataclass
class Shape(Model):
    """The path a vehicle travels, as an encoded polyline."""

    polyline: str = ""

    @classmethod
    def _from_resource(cls, resource: Resource) -> "Shape":
        return cls(id=resource.id, polyline=resource.attributes.get("polyline", ""))
