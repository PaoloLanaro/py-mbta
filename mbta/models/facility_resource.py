from dataclasses import dataclass
from typing import Optional, List
from enum import Enum


class FACILITY_TYPE(Enum):
    BIKE_STORAGE = "BIKE_STORAGE"
    BRIDGE_PLATE = "BRIDGE_PLATE"
    ELECTRIC_CAR_CHARGERS = "ELECTRIC_CAR_CHARGERS"
    ELEVATED_SUBPLATFORM = "ELEVATED_SUBPLATFORM"
    ELEVATOR = "ELEVATOR"
    ESCALATOR = "ESCALATOR"
    FARE_MEDIA_ASSISTANCE_FACILITY = "FARE_MEDIA_ASSISTANCE_FACILITY"
    FARE_MEDIA_ASSISTANT = "FARE_MEDIA_ASSISTANT"
    FARE_VENDING_MACHINE = "FARE_VENDING_MACHINE"
    FARE_VENDING_RETAILER = "FARE_VENDING_RETAILER"
    FULLY_ELEVATED_PLATFORM = "FULLY_ELEVATED_PLATFORM"
    OTHER = "OTHER"
    PARKING_AREA = "PARKING_AREA"
    PICK_DROP = "PICK_DROP"
    PORTABLE_BOARDING_LIFT = "PORTABLE_BOARDING_LIFT"
    RAMP = "RAMP"
    TAXI_STAND = "TAXI_STAND"
    TICKET_WINDOW = "TICKET_WINDOW"


@dataclass
class FacilityProperty:
    name: str
    value: str


@dataclass
class FacilityAttribute:
    latitude: Optional[float]
    long_name: str
    longitude: Optional[float]
    properties: List[FacilityProperty]
    short_name: str
    type: FACILITY_TYPE


@dataclass
class FacilityResource:
    attributes: FacilityAttribute
    id: str
    type: str
