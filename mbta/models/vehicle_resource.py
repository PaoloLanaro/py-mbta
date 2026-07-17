from dataclasses import dataclass
from datetime import datetime
from typing import List, Optional


@dataclass
class Carriage:
    label: str
    occupancy_percentage: int
    occupancy_status: str


@dataclass
class VehicleAttribute:
    bearing: int
    carriages: List[Optional[Carriage]]
    current_status: str
    current_stop_sequence: int
    direction_id: int
    label: str
    latitude: float
    longitude: float
    occupancy_status: Optional[str]
    revenue_status: str
    speed: float
    updated_at: datetime


@dataclass
class VehicleResource:
    attributes: VehicleAttribute
    id: str
    type: str
