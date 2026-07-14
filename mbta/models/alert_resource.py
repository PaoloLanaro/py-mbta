from dataclasses import dataclass
from enum import Enum


class ACTIVITY_ENUM(Enum):
    BOARD = 1
    BRINGING_BIKE = 2
    EXIT = 3
    PARK_CAR = 4
    RIDE = 5
    STORE_BIKE = 6
    USING_ESCALATOR = 7
    USING_WHEELCHAIR = 8


class EFFECT_ENUM(Enum):
    ACCESS_ISSUE = 1
    ADDITIONAL_SERVICE = 2
    AMBER_ALERT = 3
    BIKE_ISSUE = 4
    CANCELLATION = 5
    DELAY = 6
    DETOUR = 7
    DOCK_CLOSURE = 8
    DOCK_ISSUE = 9
    ELEVATOR_CLOSURE = 10
    ESCALATOR_CLOSURE = 11
    EXTRA_SERVICE = 12
    FACILITY_ISSUE = 13
    MODIFIED_SERVICE = 14
    NOTICE = 15
    NO_SERVICE = 16
    OTHER_EFFECT = 17
    PARKING_CLOSURE = 18
    PARKING_ISSUE = 19
    POLICY_CHANGE = 20
    SCHEDULE_CHANGE = 21
    SERVICE_CHANGE = 22
    SHUTTLE = 23
    SNOW_ROUTE = 24
    STATION_CLOSURE = 25
    STATION_ISSUE = 26
    STOP_CLOSURE = 27
    STOP_MOVE = 28
    STOP_MOVED = 29
    SUMMARY = 30
    SUSPENSION = 31
    TRACK_CHANGE = 32
    UNKNOWN_EFFECT = 33


class DIRECTION_ID_ENUM(Enum):
    INBOUND = 0
    OUTBOUND = 1


@dataclass
class InformedEntity:
    trip: str
    stop: str
    route_type: int
    route: str
    facility: str
    direction_id: DIRECTION_ID_ENUM
    activites: list[ACTIVITY_ENUM]


@dataclass
class Alert:
    url: str
    update_at: str
    timeframe: str
    short_header: str
    severity: int
    service_effect: str
    reminder_times: list[str]
    lifecycle: str
    last_push_notification_timestamp: str
    informed_entity: list[InformedEntity]
    image_alternative_text: str
    image: str
    header: str
    effect_name: str
    effect: EFFECT_ENUM
