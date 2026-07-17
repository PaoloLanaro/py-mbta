from dataclasses import dataclass
from typing import Optional, List


@dataclass
class RouteAttribute:
    color: str
    description: str
    direction_destinations: List[Optional[str]]
    direction_names: List[Optional[str]]
    fare_class: str
    listed_route: bool
    long_name: str
    short_name: str
    sort_order: int
    text_color: str
    type: int


@dataclass
class RouteResource:
    attributes: RouteAttribute
    id: str
    type: str
