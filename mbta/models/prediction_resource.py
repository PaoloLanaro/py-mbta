from dataclasses import dataclass
from datetime import datetime
from enum import Enum

from mbta.models.common import (
    DIRECTION_ID,
    REVENUE_STATUS,
    Links,
    Relationship,
    RelationshipList,
)


class UPDATE_TYPE(Enum):
    MID_TRIP = "MID_TRIP"
    AT_TERMINAL = "AT_TERMINAL"
    REVERSE_TRIP = "REVERSE_TRIP"


class SCHEDULE_RELATIONSHIP(Enum):
    ADDED = "ADDED"
    CANCELLED = "CANCELLED"
    NO_DATA = "NO_DATA"
    SKIPPED = "SKIPPED"
    UNSCHEDULED = "UNSCHEDULED"


@dataclass
class PredictionAttribute:
    arrival_time: datetime | None
    arrival_uncertainty: int | None
    departure_time: datetime | None
    departure_uncertainty: int | None
    direction_id: DIRECTION_ID
    last_trip: bool
    # NOTE: swagger says revenue_status but the API returns revenue
    revenue: REVENUE_STATUS
    schedule_relationship: SCHEDULE_RELATIONSHIP | None
    # NOTE: usually null; only set for human-readable statuses. Undocumented in swagger
    status: str | None
    stop_sequence: int | None
    trip_headsign: str | None
    # NOTE: null when the prediction has no realtime vehicle. Undocumented in swagger
    update_type: UPDATE_TYPE | None


@dataclass
class PredictionRelationships:
    alerts: RelationshipList | None = None
    route: Relationship | None = None
    schedule: Relationship | None = None
    stop: Relationship | None = None
    trip: Relationship | None = None
    vehicle: Relationship | None = None


@dataclass
class PredictionResource:
    attributes: PredictionAttribute
    id: str
    type: str
    relationships: PredictionRelationships | None = None
    # NOTE: predictions and schedules send a null links object
    links: Links | None = None
