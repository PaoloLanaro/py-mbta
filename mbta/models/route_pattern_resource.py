from dataclasses import dataclass
from typing import Optional


@dataclass
class RoutePatternAttribute:
    canonical: bool
    direction_id: int
    name: str
    sort_order: str
    time_desc: Optional[str]
    typicality: int


@dataclass
class RoutePattern:
    attributes: RoutePatternAttribute
    id: str
    type: str
