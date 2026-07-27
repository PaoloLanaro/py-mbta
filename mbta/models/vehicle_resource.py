from dataclasses import dataclass
from datetime import datetime
from enum import Enum

from mbta.models.common import (
    DIRECTION_ID,
    OCCUPANCY_STATUS,
    REVENUE_STATUS,
    Links,
    Relationship,
)


# NOTE: vehicle-level occupancy only reports these four of the full OCCUPANCY_STATUS set
class VEHICLE_OCCUPANCY_STATUS(Enum):
    MANY_SEATS_AVAILABLE = "MANY_SEATS_AVAILABLE"
    FEW_SEATS_AVAILABLE = "FEW_SEATS_AVAILABLE"
    FULL = "FULL"
    NO_DATA_AVAILABLE = "NO_DATA_AVAILABLE"


class CURRENT_STATUS(Enum):
    INCOMING_AT = "INCOMING_AT"
    STOPPED_AT = "STOPPED_AT"
    IN_TRANSIT_TO = "IN_TRANSIT_TO"


@dataclass
class Carriage:
    label: str
    # NOTE: null on most carriages, sent only when the feed reports a load figure
    occupancy_percentage: int | None
    occupancy_status: OCCUPANCY_STATUS


@dataclass
class VehicleAttribute:
    # NOTE: null for most buses. Undocumented in swagger
    bearing: int | None
    carriages: list[Carriage] | None
    current_status: CURRENT_STATUS
    # NOTE: null when the realtime feed omits it. Undocumented in swagger
    current_stop_sequence: int | None
    # NOTE: null when the realtime feed omits it. Undocumented in swagger
    direction_id: DIRECTION_ID | None
    label: str
    latitude: float
    longitude: float
    occupancy_status: VEHICLE_OCCUPANCY_STATUS | None
    # NOTE: swagger says revenue_status but the API returns revenue
    revenue: REVENUE_STATUS
    # NOTE: buses always have null speed. Undocumented in swagger
    speed: float | None
    updated_at: datetime


@dataclass
class VehicleRelationships:
    route: Relationship | None = None
    stop: Relationship | None = None
    trip: Relationship | None = None


@dataclass
class VehicleResource:
    attributes: VehicleAttribute
    id: str
    type: str
    relationships: VehicleRelationships | None = None
    links: Links | None = None
