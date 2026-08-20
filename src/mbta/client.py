"""The public client: the only object consumers need to construct."""

from __future__ import annotations

import requests

from mbta._http import DEFAULT_BASE_URL, DEFAULT_TIMEOUT, Transport
from mbta.endpoints import (
    AlertsEndpoint,
    FacilitiesEndpoint,
    LinesEndpoint,
    LiveFacilitiesEndpoint,
    PredictionsEndpoint,
    RoutePatternsEndpoint,
    RoutesEndpoint,
    SchedulesEndpoint,
    ServicesEndpoint,
    ShapesEndpoint,
    StopEventsEndpoint,
    StopsEndpoint,
    TripsEndpoint,
    VehiclesEndpoint,
)

__all__ = ["MBTAClient"]


class MBTAClient:
    """Synchronous client for the MBTA V3 API.

    Usage::

        from mbta import MBTAClient

        client = MBTAClient(api_key="...")  # api_key optional
        red_line = client.routes.get("Red")
        for prediction in client.predictions.list(stop="place-sstat"):
            print(prediction.arrival_time)

    The client can also be used as a context manager to release the
    underlying HTTP session deterministically::

        with MBTAClient() as client:
            stops = client.stops.list(route="Red")

    Args:
        api_key: MBTA API key. Optional; anonymous access is allowed
            with lower rate limits. Get a key at https://api-v3.mbta.com.
        base_url: Override the API root (rarely needed).
        timeout: Per-request timeout in seconds.
        session: Inject a pre-configured requests session (custom
            retries, proxies, etc.).
    """

    def __init__(
        self,
        api_key: str | None = None,
        *,
        base_url: str = DEFAULT_BASE_URL,
        timeout: float = DEFAULT_TIMEOUT,
        session: requests.Session | None = None,
    ):
        self._transport = Transport(
            api_key, base_url=base_url, timeout=timeout, session=session
        )

        self.alerts = AlertsEndpoint(self._transport)
        self.facilities = FacilitiesEndpoint(self._transport)
        self.live_facilities = LiveFacilitiesEndpoint(self._transport)
        self.lines = LinesEndpoint(self._transport)
        self.predictions = PredictionsEndpoint(self._transport)
        self.routes = RoutesEndpoint(self._transport)
        self.route_patterns = RoutePatternsEndpoint(self._transport)
        self.schedules = SchedulesEndpoint(self._transport)
        self.services = ServicesEndpoint(self._transport)
        self.shapes = ShapesEndpoint(self._transport)
        self.stops = StopsEndpoint(self._transport)
        self.stop_events = StopEventsEndpoint(self._transport)
        self.trips = TripsEndpoint(self._transport)
        self.vehicles = VehiclesEndpoint(self._transport)

    def close(self) -> None:
        """Release the underlying HTTP session."""
        self._transport.close()

    def __enter__(self) -> "MBTAClient":
        return self

    def __exit__(self, *exc_info) -> None:
        self.close()
