from dataclasses import dataclass
from enum import IntEnum

from mbta.models.common import Links, Relationship


class LOCATION_TYPE(IntEnum):
    STOP = 0
    STATION = 1
    ENTRANCE_EXIT = 2
    GENERIC_NODE = 3


class WHEELCHAIR_BOARDING(IntEnum):
    NO_INFORMATION = 0
    ACCESSIBLE = 1
    INACCESSIBLE = 2


@dataclass
class StopAttribute:
    address: str | None
    at_street: str | None
    description: str | None
    # NOTE: null for generic nodes (location_type 3). Undocumented in swagger
    latitude: float | None
    location_type: LOCATION_TYPE
    # NOTE: null for generic nodes (location_type 3). Undocumented in swagger
    longitude: float | None
    municipality: str | None
    name: str
    on_street: str | None
    platform_code: str | None
    platform_name: str | None
    vehicle_type: int | None
    wheelchair_boarding: WHEELCHAIR_BOARDING


@dataclass
class StopRelationships:
    # NOTE: these two are sent by the API but undocumented in swagger
    facilities: Relationship | None = None
    zone: Relationship | None = None
    parent_station: Relationship | None = None


@dataclass
class StopResource:
    attributes: StopAttribute
    id: str
    type: str
    relationships: StopRelationships | None = None
    links: Links | None = None
