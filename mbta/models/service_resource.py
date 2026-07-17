from dataclasses import dataclass
from datetime import date
from typing import Optional, List


@dataclass
class ServiceAttribute:
    added_dates: List[date]
    added_dates_notes: List[str]
    description: Optional[str]
    end_date: date
    rating_description: Optional[str]
    rating_end_date: Optional[date]
    rating_start_date: Optional[date]
    removed_dates: List[date]
    removed_dates_notes: List[str]
    schedule_name: Optional[str]
    schedule_type: Optional[str]
    schedule_typicality: int
    start_date: date
    valid_days: List[float]


@dataclass
class ServiceResource:
    attributes: ServiceAttribute
    id: str
    type: str
