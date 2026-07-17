from dataclasses import dataclass
from datetime import datetime

from mbta.models.facility_resource import FacilityProperty


@dataclass
class LiveFacilityAttribute:
    properties: FacilityProperty
    update_at: datetime


@dataclass
class LiveFacilityResource:
    attributes: LiveFacilityAttribute
    id: str
    type: str
