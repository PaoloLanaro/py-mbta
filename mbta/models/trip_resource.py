from dataclasses import dataclass
from enum import IntEnum

from mbta.models.common import (
    DIRECTION_ID,
    REVENUE_STATUS,
    Links,
    Relationship,
)


class BIKES_ALLOWED(IntEnum):
    NO_INFORMATION = 0
    ALLOWED = 1
    NOT_ALLOWED = 2


class WHEELCHAIR_ACCESSIBLE(IntEnum):
    NO_INFORMATION = 0
    ACCESSIBLE = 1
    INACCESSIBLE = 2


@dataclass
class TripAttribute:
    bikes_allowed: BIKES_ALLOWED
    # NOTE: null on a small number of trips. Undocumented in swagger
    block_id: str | None
    direction_id: DIRECTION_ID
    headsign: str
    name: str
    # NOTE: swagger says revenue_status but the API returns revenue
    revenue: REVENUE_STATUS
    wheelchair_accessible: WHEELCHAIR_ACCESSIBLE


@dataclass
class TripRelationships:
    # NOTE: documented in swagger but the API never sends it
    occupancy: Relationship | None = None
    route: Relationship | None = None
    route_pattern: Relationship | None = None
    service: Relationship | None = None
    shape: Relationship | None = None


@dataclass
class TripResource:
    attributes: TripAttribute
    id: str
    type: str
    relationships: TripRelationships | None = None
    links: Links | None = None
