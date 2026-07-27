from dataclasses import dataclass

from mbta.models.common import Links


@dataclass
class LineAttribute:
    color: str
    long_name: str
    short_name: str
    sort_order: int
    text_color: str


@dataclass
class LineResource:
    attributes: LineAttribute
    id: str
    type: str
    links: Links | None = None
