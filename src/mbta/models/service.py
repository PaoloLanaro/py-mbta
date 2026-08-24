"""Service model."""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import date

from mbta._jsonapi import Resource
from mbta.models.base import Model, parse_date, register

__all__ = ["Service"]


@register("service")
@dataclass
class Service(Model):
    """A set of dates on which trips run."""

    start_date: date | None = None
    end_date: date | None = None
    description: str | None = None
    schedule_name: str | None = None
    schedule_type: str | None = None
    schedule_typicality: int = 0
    rating_description: str | None = None
    rating_start_date: date | None = None
    rating_end_date: date | None = None
    valid_days: list[int] = field(default_factory=list)
    added_dates: list[date] = field(default_factory=list)
    added_dates_notes: list[str | None] = field(default_factory=list)
    removed_dates: list[date] = field(default_factory=list)
    removed_dates_notes: list[str | None] = field(default_factory=list)

    @classmethod
    def _from_resource(cls, resource: Resource) -> "Service":
        a = resource.attributes
        return cls(
            id=resource.id,
            start_date=parse_date(a.get("start_date")),
            end_date=parse_date(a.get("end_date")),
            description=a.get("description"),
            schedule_name=a.get("schedule_name"),
            schedule_type=a.get("schedule_type"),
            schedule_typicality=a.get("schedule_typicality", 0),
            rating_description=a.get("rating_description"),
            rating_start_date=parse_date(a.get("rating_start_date")),
            rating_end_date=parse_date(a.get("rating_end_date")),
            valid_days=list(a.get("valid_days") or []),
            added_dates=[parse_date(d) for d in a.get("added_dates") or []],
            added_dates_notes=list(a.get("added_dates_notes") or []),
            removed_dates=[parse_date(d) for d in a.get("removed_dates") or []],
            removed_dates_notes=list(a.get("removed_dates_notes") or []),
        )
