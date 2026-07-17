from dataclasses import dataclass


@dataclass
class TripAttribute:
    bikes_allowed: int
    block_id: str
    direction_id: int
    headsign: str
    name: str
    revenue_status: str
    wheelchair_accessible: int


@dataclass
class TripResource:
    attributes: TripAttribute
    id: str
    type: str
