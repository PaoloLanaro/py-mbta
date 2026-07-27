from dataclasses import dataclass

from mbta.models.common import Links


@dataclass
class ShapeAttribute:
    polyline: str


@dataclass
class ShapeResource:
    attributes: ShapeAttribute
    id: str
    type: str
    links: Links | None = None
