"""Alert model."""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime

from mbta._jsonapi import Resource
from mbta.models.base import Model, parse_datetime, register, rel_id
from mbta.models.common import ActivePeriod, InformedEntity

__all__ = ["Alert"]


@register("alert")
@dataclass
class Alert(Model):
    """A service alert affecting routes, stops, trips, or facilities."""

    header: str = ""
    short_header: str = ""
    effect: str = ""
    effect_name: str = ""
    cause: str = ""
    severity: int = 0
    lifecycle: str = ""
    service_effect: str = ""
    duration_certainty: str = ""
    description: str | None = None
    banner: str | None = None
    url: str | None = None
    image: str | None = None
    image_alternative_text: str | None = None
    timeframe: str | None = None
    created_at: datetime | None = None
    updated_at: datetime | None = None
    closed_timestamp: datetime | None = None
    last_push_notification_timestamp: datetime | None = None
    reminder_times: list[datetime] = field(default_factory=list)
    active_period: list[ActivePeriod] = field(default_factory=list)
    informed_entity: list[InformedEntity] = field(default_factory=list)
    facility_id: str | None = None

    @classmethod
    def _from_resource(cls, resource: Resource) -> "Alert":
        a = resource.attributes
        return cls(
            id=resource.id,
            header=a.get("header", ""),
            short_header=a.get("short_header", ""),
            effect=a.get("effect", ""),
            effect_name=a.get("effect_name", ""),
            cause=a.get("cause", ""),
            severity=a.get("severity", 0),
            lifecycle=a.get("lifecycle", ""),
            service_effect=a.get("service_effect", ""),
            duration_certainty=a.get("duration_certainty", ""),
            description=a.get("description"),
            banner=a.get("banner"),
            url=a.get("url"),
            image=a.get("image"),
            image_alternative_text=a.get("image_alternative_text"),
            timeframe=a.get("timeframe"),
            created_at=parse_datetime(a.get("created_at")),
            updated_at=parse_datetime(a.get("updated_at")),
            closed_timestamp=parse_datetime(a.get("closed_timestamp")),
            last_push_notification_timestamp=parse_datetime(
                a.get("last_push_notification_timestamp")
            ),
            reminder_times=[parse_datetime(t) for t in a.get("reminder_times") or []],
            active_period=[ActivePeriod.from_dict(p) for p in a.get("active_period") or []],
            informed_entity=[InformedEntity.from_dict(e) for e in a.get("informed_entity") or []],
            facility_id=rel_id(resource, "facility"),
        )
