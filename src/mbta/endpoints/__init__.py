"""Endpoint classes, one per MBTA API resource."""

from mbta.endpoints.alerts import AlertsEndpoint
from mbta.endpoints.base import Endpoint
from mbta.endpoints.facilities import FacilitiesEndpoint, LiveFacilitiesEndpoint
from mbta.endpoints.lines import LinesEndpoint
from mbta.endpoints.predictions import PredictionsEndpoint
from mbta.endpoints.routes import RoutePatternsEndpoint, RoutesEndpoint
from mbta.endpoints.schedules import SchedulesEndpoint
from mbta.endpoints.services import ServicesEndpoint
from mbta.endpoints.shapes import ShapesEndpoint
from mbta.endpoints.stops import StopEventsEndpoint, StopsEndpoint
from mbta.endpoints.trips import TripsEndpoint
from mbta.endpoints.vehicles import VehiclesEndpoint

__all__ = [
    "Endpoint",
    "AlertsEndpoint",
    "FacilitiesEndpoint",
    "LiveFacilitiesEndpoint",
    "LinesEndpoint",
    "PredictionsEndpoint",
    "RoutesEndpoint",
    "RoutePatternsEndpoint",
    "SchedulesEndpoint",
    "ServicesEndpoint",
    "ShapesEndpoint",
    "StopsEndpoint",
    "StopEventsEndpoint",
    "TripsEndpoint",
    "VehiclesEndpoint",
]
