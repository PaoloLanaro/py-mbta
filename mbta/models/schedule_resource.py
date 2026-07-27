from dataclasses import dataclass
from datetime import datetime
from enum import IntEnum

from mbta.models.common import (
    DIRECTION_ID,
    Links,
    Relationship,
    RelationshipList,
)


# Also used for drop_off_type, which has the same GTFS meanings
class PICKUP_TYPE(IntEnum):
    REGULARLY_SCHEDULED = 0
    NOT_AVAILABLE = 1
    PHONE_AGENCY = 2
    COORDINATE_WITH_DRIVER = 3


@dataclass
class ScheduleAttribute:
    # NOTE: null at a trip's first stop. Undocumented in swagger
    arrival_time: datetime | None
    # NOTE: null at a trip's last stop. Undocumented in swagger
    departure_time: datetime | None
    direction_id: DIRECTION_ID
    drop_off_type: PICKUP_TYPE
    pickup_type: PICKUP_TYPE
    stop_headsign: str | None
    stop_sequence: int
    timepoint: bool


@dataclass
class ScheduleRelationships:
    added_routes: RelationshipList | None = None
    prediction: Relationship | None = None
    route: Relationship | None = None
    stop: Relationship | None = None
    trip: Relationship | None = None


@dataclass
class ScheduleResource:
    attributes: ScheduleAttribute
    id: str
    type: str
    relationships: ScheduleRelationships | None = None
    # NOTE: predictions and schedules send a null links object
    links: Links | None = None
