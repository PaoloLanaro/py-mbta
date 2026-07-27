from dataclasses import dataclass
from enum import IntEnum

from mbta.models.common import Links, Relationship, RelationshipList


class ROUTE_TYPE(IntEnum):
    LIGHT_RAIL = 0
    HEAVY_RAIL = 1
    COMMUTER_RAIL = 2
    BUS = 3
    FERRY = 4


@dataclass
class RouteAttribute:
    color: str
    description: str
    # NOTE: indexed by direction_id, so entry 0 is direction 0
    direction_destinations: list[str | None]
    direction_names: list[str | None]
    fare_class: str
    listed_route: bool
    long_name: str
    short_name: str
    sort_order: int
    text_color: str
    type: ROUTE_TYPE


@dataclass
class RouteRelationships:
    agency: Relationship | None = None
    line: Relationship | None = None
    route_patterns: RelationshipList | None = None


@dataclass
class RouteResource:
    attributes: RouteAttribute
    id: str
    type: str
    relationships: RouteRelationships | None = None
    links: Links | None = None
