from dataclasses import dataclass
from enum import IntEnum

from mbta.models.common import DIRECTION_ID, Links, Relationship


class TYPICALITY(IntEnum):
    NOT_DEFINED = 0
    TYPICAL = 1
    DEVIATION = 2
    HIGHLY_ATYPICAL = 3
    DIVERSION = 4
    CANONICAL = 5


@dataclass
class RoutePatternAttribute:
    canonical: bool
    direction_id: DIRECTION_ID
    name: str
    sort_order: int
    time_desc: str | None
    typicality: TYPICALITY


@dataclass
class RoutePatternRelationships:
    representative_trip: Relationship | None = None
    route: Relationship | None = None


@dataclass
class RoutePatternResource:
    attributes: RoutePatternAttribute
    id: str
    type: str
    relationships: RoutePatternRelationships | None = None
    links: Links | None = None
