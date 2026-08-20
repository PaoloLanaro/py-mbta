"""py-mbta: a Python wrapper for the MBTA V3 API.

Quick start::

    from mbta import MBTAClient

    client = MBTAClient(api_key="...")  # api_key optional
    for route in client.routes.list(type=[0, 1]):
        print(route.long_name)
"""

from mbta._page import Page
from mbta.client import MBTAClient
from mbta.exceptions import (
    AuthenticationError,
    BadRequestError,
    MBTAAPIError,
    MBTAError,
    MBTATransportError,
    NotAcceptableError,
    NotFoundError,
    RateLimitError,
    ServerError,
)
from mbta.models import (
    ActivePeriod,
    Alert,
    Carriage,
    Facility,
    FacilityProperty,
    InformedEntity,
    Line,
    LiveFacility,
    Model,
    Occupancy,
    Prediction,
    Route,
    RoutePattern,
    Schedule,
    Service,
    Shape,
    Stop,
    StopEvent,
    Trip,
    Vehicle,
)

__version__ = "0.1.0"

__all__ = [
    "MBTAClient",
    "Page",
    # exceptions
    "MBTAError",
    "MBTATransportError",
    "MBTAAPIError",
    "BadRequestError",
    "AuthenticationError",
    "NotFoundError",
    "NotAcceptableError",
    "RateLimitError",
    "ServerError",
    # models
    "Model",
    "Alert",
    "ActivePeriod",
    "InformedEntity",
    "Facility",
    "FacilityProperty",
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
    "Carriage",
]
