"""Typed models for MBTA V3 API resources."""

from mbta.models.alert import Alert
from mbta.models.base import Model, build_model
from mbta.models.common import ActivePeriod, Carriage, FacilityProperty, InformedEntity
from mbta.models.facility import Facility, LiveFacility
from mbta.models.prediction import Prediction, Schedule, StopEvent
from mbta.models.route import Line, Route, RoutePattern, Shape
from mbta.models.service import Service
from mbta.models.stop import Stop
from mbta.models.trip import Occupancy, Trip
from mbta.models.vehicle import Vehicle

__all__ = [
    "Model",
    "build_model",
    "ActivePeriod",
    "InformedEntity",
    "FacilityProperty",
    "Carriage",
    "Alert",
    "Facility",
    "LiveFacility",
    "Line",
    "Route",
    "RoutePattern",
    "Shape",
    "Prediction",
    "Schedule",
    "StopEvent",
    "Service",
    "Stop",
    "Occupancy",
    "Trip",
    "Vehicle",
]
