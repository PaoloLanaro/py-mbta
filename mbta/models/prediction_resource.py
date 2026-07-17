from dataclasses import dataclass
from typing import Optional
from enum import Enum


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


class REVENUE_STATUS(Enum):
    REVENUE = "REVENUE"
    NON_REVENUE = "NON_REVENUE"


@dataclass
class PredictionAttribute:
    arrival_time: Optional[str]
    arrival_uncertainty: int | None
    departure_time: Optional[str]
    departure_uncertainty: int | None
    direction_id: int
    last_trip: bool
    revenue_status: REVENUE_STATUS
    schedule_relationship: Optional[SCHEDULE_RELATIONSHIP]
    status: str
    stop_sequence: Optional[int]
    trip_headsign: Optional[str]
    update_type: UPDATE_TYPE


@dataclass
class PredictionResource:
    attributes: PredictionAttribute
    id: str
    type: str
