from dataclasses import dataclass
from datetime import datetime
from typing import Optional


@dataclass
class ScheduleAttribute:
    arrival_time: datetime
    departure_time: datetime
    direction_id: int
    drop_off_type: int
    pickup_type: int
    stop_headsign: Optional[str]
    stop_sequence: int
    timepoint: bool


@dataclass
class ScheduleResource:
    attributes: ScheduleAttribute
    id: str
    type: str
