from dataclasses import dataclass
from enum import Enum, IntEnum
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from mbta.models.route_resource import RouteAttribute


# NOTE: not a fixed inbound/outbound pair, it indexes into a route's direction lists
class DIRECTION_ID(IntEnum):
    ZERO = 0
    ONE = 1

    # Red is South/North, Green-B is West/East, bus 1 is Outbound/Inbound
    def name_for(self, route: "RouteAttribute") -> str | None:
        return route.direction_names[self]

    def destination_for(self, route: "RouteAttribute") -> str | None:
        return route.direction_destinations[self]


# NOTE: swagger calls this revenue_status on predictions/trips/vehicles, but all three send revenue
class REVENUE_STATUS(Enum):
    REVENUE = "REVENUE"
    NON_REVENUE = "NON_REVENUE"


# NOTE: vehicle occupancy_status documents only a subset; carriages use the full set
class OCCUPANCY_STATUS(Enum):
    EMPTY = "EMPTY"
    MANY_SEATS_AVAILABLE = "MANY_SEATS_AVAILABLE"
    FEW_SEATS_AVAILABLE = "FEW_SEATS_AVAILABLE"
    STANDING_ROOM_ONLY = "STANDING_ROOM_ONLY"
    CRUSHED_STANDING_ROOM_ONLY = "CRUSHED_STANDING_ROOM_ONLY"
    FULL = "FULL"
    NOT_ACCEPTING_PASSENGERS = "NOT_ACCEPTING_PASSENGERS"
    NO_DATA_AVAILABLE = "NO_DATA_AVAILABLE"
    NOT_BOARDABLE = "NOT_BOARDABLE"


# Free-form in the spec; in practice a link name to URL map like {"self": "/vehicles/y1711"}
type Links = dict[str, str]


@dataclass
class ResourceIdentifier:
    id: str
    type: str


@dataclass
class Relationship:
    # NOTE: most relationships send only data, ones meant to be followed send only links
    data: ResourceIdentifier | None = None
    links: Links | None = None


@dataclass
class RelationshipList:
    data: list[ResourceIdentifier] | None = None
    links: Links | None = None
