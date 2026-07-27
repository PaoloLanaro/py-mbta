from dataclasses import dataclass
from datetime import date
from enum import IntEnum

from mbta.models.common import Links


class SCHEDULE_TYPICALITY(IntEnum):
    NOT_DEFINED = 0
    TYPICAL = 1
    EXTRA_SERVICE = 2
    REDUCED_HOLIDAY = 3
    PLANNED_DISRUPTION = 4
    ATYPICAL_REDUCTION = 5
    CANONICAL = 6


@dataclass
class ServiceAttribute:
    added_dates: list[date]
    # NOTE: entries are null when a date has no note. Undocumented in swagger
    added_dates_notes: list[str | None]
    description: str | None
    end_date: date
    rating_description: str | None
    rating_end_date: date | None
    rating_start_date: date | None
    removed_dates: list[date]
    # NOTE: entries are null when a date has no note. Undocumented in swagger
    removed_dates_notes: list[str | None]
    schedule_name: str | None
    schedule_type: str | None
    schedule_typicality: SCHEDULE_TYPICALITY
    start_date: date
    # NOTE: day of week, Monday as 1 through Sunday as 7
    valid_days: list[int]


@dataclass
class ServiceResource:
    attributes: ServiceAttribute
    id: str
    type: str
    links: Links | None = None
