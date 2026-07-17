from dataclasses import dataclass


@dataclass
class ShapeAttribute:
    polyline: str


@dataclass
class ShapeResource:
    attributes: ShapeAttribute
    id: str
    type: str
