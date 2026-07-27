from dataclasses import dataclass
from datetime import datetime

from mbta.models.common import Links
from mbta.models.facility_resource import FacilityProperty


@dataclass
class LiveFacilityAttribute:
    properties: list[FacilityProperty]
    updated_at: datetime


@dataclass
class LiveFacilityResource:
    attributes: LiveFacilityAttribute
    id: str
    type: str
    links: Links | None = None
