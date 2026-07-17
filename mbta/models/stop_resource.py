from dataclasses import dataclass
from typing import Optional


@dataclass
class StopAttribute:
    address: Optional[str]
    at_street: Optional[str]
    description: Optional[str]
    latitude: float
    location_type: int
    longitude: float
    municipality: Optional[str]
    name: str
    on_street: Optional[str]
    platform_code: Optional[str]
    platform_name: Optional[str]
    vehicle_type: Optional[int]
    wheelchair_boarding: int


@dataclass
class StopResource:
    attributes: StopAttribute
    id: str
    type: str
