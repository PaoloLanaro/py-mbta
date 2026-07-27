import os

from mbta.endpoints.alerts import AlertsEndpoint
from mbta.endpoints.facilities import FacilitiesEndpoint
from mbta.endpoints.lines import LinesEndpoint
from mbta.endpoints.live_facilities import LiveFacilitiesEndpoint
from mbta.endpoints.predictions import PredictionsEndpoint
from mbta.endpoints.route_patterns import RoutePatternsEndpoint
from mbta.endpoints.routes import RoutesEndpoint
from mbta.endpoints.schedules import SchedulesEndpoint
from mbta.endpoints.services import ServicesEndpoint
from mbta.endpoints.shapes import ShapesEndpoint
from mbta.endpoints.stops import StopsEndpoint
from mbta.endpoints.trips import TripsEndpoint
from mbta.endpoints.vehicles import VehiclesEndpoint
from mbta.transport import Transport

MBTA_API_URL = "https://api-v3.mbta.com"


class MBTAClient:
    # Falls back to MBTA_API_KEY so callers never have to hardcode a key
    def __init__(self, api_key=None, base_url=MBTA_API_URL, timeout=10, session=None):
        self.transport = Transport(
            api_key if api_key is not None else os.environ.get("MBTA_API_KEY"),
            base_url,
            timeout=timeout,
            session=session,
        )

        self.alerts = AlertsEndpoint(self.transport)
        self.facilities = FacilitiesEndpoint(self.transport)
        self.lines = LinesEndpoint(self.transport)
        self.live_facilities = LiveFacilitiesEndpoint(self.transport)
        self.predictions = PredictionsEndpoint(self.transport)
        self.route_patterns = RoutePatternsEndpoint(self.transport)
        self.routes = RoutesEndpoint(self.transport)
        self.schedules = SchedulesEndpoint(self.transport)
        self.services = ServicesEndpoint(self.transport)
        self.shapes = ShapesEndpoint(self.transport)
        self.stops = StopsEndpoint(self.transport)
        self.trips = TripsEndpoint(self.transport)
        self.vehicles = VehiclesEndpoint(self.transport)
