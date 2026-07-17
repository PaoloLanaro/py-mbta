from dataclasses import dataclass
from enum import Enum
from typing import Optional, List
from datetime import datetime


class ACTIVITY(Enum):
    BOARD = "BOARD"
    BRINGING_BIKE = "BRINGING_BIKE"
    EXIT = "EXIT"
    PARK_CAR = "PARK_CAR"
    RIDE = "RIDE"
    STORE_BIKE = "STORE_BIKE"
    USING_ESCALATOR = "USING_ESCALATOR"
    USING_WHEELCHAIR = "USING_WHEELCHAIR"


class EFFECT(Enum):
    ACCESS_ISSUE = "ACCESS_ISSUE"
    ADDITIONAL_SERVICE = "ADDITIONAL_SERVICE"
    AMBER_ALERT = "AMBER_ALERT"
    BIKE_ISSUE = "BIKE_ISSUE"
    CANCELLATION = "CANCELLATION"
    DELAY = "DELAY"
    DETOUR = "DETOUR"
    DOCK_CLOSURE = "DOCK_CLOSURE"
    DOCK_ISSUE = "DOCK_ISSUE"
    ELEVATOR_CLOSURE = "ELEVATOR_CLOSURE"
    ESCALATOR_CLOSURE = "ESCALATOR_CLOSURE"
    EXTRA_SERVICE = "EXTRA_SERVICE"
    FACILITY_ISSUE = "FACILITY_ISSUE"
    MODIFIED_SERVICE = "MODIFIED_SERVICE"
    NOTICE = "NOTICE"
    NO_SERVICE = "NO_SERVICE"
    OTHER_EFFECT = "OTHER_EFFECT"
    PARKING_CLOSURE = "PARKING_CLOSURE"
    PARKING_ISSUE = "PARKING_ISSUE"
    POLICY_CHANGE = "POLICY_CHANGE"
    SCHEDULE_CHANGE = "SCHEDULE_CHANGE"
    SERVICE_CHANGE = "SERVICE_CHANGE"
    SHUTTLE = "SHUTTLE"
    SNOW_ROUTE = "SNOW_ROUTE"
    STATION_CLOSURE = "STATION_CLOSURE"
    STATION_ISSUE = "STATION_ISSUE"
    STOP_CLOSURE = "STOP_CLOSURE"
    STOP_MOVE = "STOP_MOVE"
    STOP_MOVED = "STOP_MOVED"
    SUMMARY = "SUMMARY"
    SUSPENSION = "SUSPENSION"
    TRACK_CHANGE = "TRACK_CHANGE"
    UNKNOWN_EFFECT = "UNKNOWN_EFFECT"


class DIRECTION_ID(Enum):
    INBOUND = 0
    OUTBOUND = 1


@dataclass
class InformedEntity:
    activites: List[ACTIVITY]
    direction_id: Optional[DIRECTION_ID]
    facility: Optional[str]
    route: Optional[str]
    route_type: Optional[int]
    stop: Optional[str]
    trip: Optional[str]


class DURATION_CERTAINTY(Enum):
    UNKNOWN = "UNKNOWN"
    KNOWN = "KNOWN"
    ESTIMATED = "ESTIMATED"


class CAUSE(Enum):
    ACCIDENT = "ACCIDENT"
    AMTRAK_TRAIN_TRAFFIC = "AMTRAK_TRAIN_TRAFFIC"
    COAST_GUARD_RESTRICTION = "COAST_GUARD_RESTRICTION"
    CONSTRUCTION = "CONSTRUCTION"
    CROSSING_ISSUE = "CROSSING_ISSUE"
    DEMONSTRATION = "DEMONSTRATION"
    DISABLED_BUS = "DISABLED_BUS"
    DISABLED_TRAIN = "DISABLED_TRAIN"
    DRAWBRIDGE_BEING_RAISED = "DRAWBRIDGE_BEING_RAISED"
    ELECTRICAL_WORK = "ELECTRICAL_WORK"
    FIRE = "FIRE"
    FIRE_DEPARTMENT_ACTIVITY = "FIRE_DEPARTMENT_ACTIVITY"
    FLOODING = "FLOODING"
    FOG = "FOG"
    FREIGHT_TRAIN_INTERFERENCE = "FREIGHT_TRAIN_INTERFERENCE"
    HAZMAT_CONDITION = "HAZMAT_CONDITION"
    HEAVY_RIDERSHIP = "HEAVY_RIDERSHIP"
    HIGH_WINDS = "HIGH_WINDS"
    HOLIDAY = "HOLIDAY"
    HURRICANE = "HURRICANE"
    ICE_IN_HARBOR = "ICE_IN_HARBOR"
    MAINTENANCE = "MAINTENANCE"
    MECHANICAL_ISSUE = "MECHANICAL_ISSUE"
    MECHANICAL_PROBLEM = "MECHANICAL_PROBLEM"
    MEDICAL_EMERGENCY = "MEDICAL_EMERGENCY"
    PARADE = "PARADE"
    POLICE_ACTION = "POLICE_ACTION"
    POLICE_ACTIVITY = "POLICE_ACTIVITY"
    POWER_PROBLEM = "POWER_PROBLEM"
    RAIL_DEFECT = "RAIL_DEFECT"
    SEVERE_WEATHER = "SEVERE_WEATHER"
    SIGNAL_ISSUE = "SIGNAL_ISSUE"
    SIGNAL_PROBLEM = "SIGNAL_PROBLEM"
    SINGLE_TRACKING = "SINGLE_TRACKING"
    SLIPPERY_RAIL = "SLIPPERY_RAIL"
    SNOW = "SNOW"
    SPECIAL_EVENT = "SPECIAL_EVENT"
    SPEED_RESTRICTION = "SPEED_RESTRICTION"
    SWITCH_ISSUE = "SWITCH_ISSUE"
    SWITCH_PROBLEM = "SWITCH_PROBLEM"
    TIE_REPLACEMENT = "TIE_REPLACEMENT"
    TRACK_PROBLEM = "TRACK_PROBLEM"
    TRACK_WORK = "TRACK_WORK"
    TRAFFIC = "TRAFFIC"
    TRAIN_TRAFFIC = "TRAIN_TRAFFIC"
    UNKNOWN_CAUSE = "UNKNOWN_CAUSE"
    UNRULY_PASSENGER = "UNRULY_PASSENGER"
    WEATHER = "WEATHER"


@dataclass
class ActivePeriod:
    end: Optional[datetime]
    start: datetime


@dataclass
class AlertAttribute:
    active_period: ActivePeriod
    banner: Optional[str]
    cause: CAUSE
    closed_timestamp: Optional[datetime]
    created_at: datetime
    description: Optional[str]
    duration_certainty: DURATION_CERTAINTY
    effect: EFFECT
    effect_name: str
    header: str
    image: Optional[str]
    image_alternative_text: Optional[str]
    informed_entity: List[InformedEntity]
    last_push_notification_timestamp: datetime
    lifecycle: str
    reminder_times: Optional[List[datetime]]
    service_effect: str
    severity: int
    short_header: str
    timeframe: Optional[str]
    updated_at: datetime
    url: Optional[str]


@dataclass
class AlertResource:
    attributes: AlertAttribute
    id: str
    type: str
