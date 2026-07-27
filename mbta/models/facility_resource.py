from dataclasses import dataclass
from enum import Enum

from mbta.models.common import Links, Relationship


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
    value: str | int


@dataclass
class FacilityAttribute:
    latitude: float | None
    long_name: str
    longitude: float | None
    properties: list[FacilityProperty]
    short_name: str
    type: FACILITY_TYPE


@dataclass
class FacilityRelationships:
    stop: Relationship | None = None


@dataclass
class FacilityResource:
    attributes: FacilityAttribute
    id: str
    type: str
    relationships: FacilityRelationships | None = None
    links: Links | None = None
