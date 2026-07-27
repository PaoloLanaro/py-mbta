from dataclasses import dataclass
from datetime import datetime
from enum import Enum

from mbta.models.common import DIRECTION_ID, Links, Relationship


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


@dataclass
class InformedEntity:
    # NOTE: every key but activities/route/route_type is omitted rather than sent as null
    activities: list[ACTIVITY]
    direction_id: DIRECTION_ID | None
    facility: str | None
    route: str | None
    route_type: int | None
    stop: str | None
    trip: str | None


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
    end: datetime | None
    start: datetime


@dataclass
class AlertAttribute:
    active_period: list[ActivePeriod]
    banner: str | None
    cause: CAUSE
    closed_timestamp: datetime | None
    created_at: datetime
    description: str | None
    duration_certainty: DURATION_CERTAINTY
    effect: EFFECT
    # NOTE: documented in swagger but never sent by the API
    effect_name: str | None
    header: str
    image: str | None
    image_alternative_text: str | None
    informed_entity: list[InformedEntity]
    # NOTE: null when no push notification was sent
    last_push_notification_timestamp: datetime | None
    lifecycle: str
    reminder_times: list[datetime] | None
    service_effect: str
    severity: int
    short_header: str
    timeframe: str | None
    updated_at: datetime
    url: str | None


@dataclass
class AlertRelationships:
    facility: Relationship | None = None


@dataclass
class AlertResource:
    attributes: AlertAttribute
    id: str
    type: str
    # NOTE: documented in swagger but the API omits relationships on alerts
    relationships: AlertRelationships | None = None
    links: Links | None = None
