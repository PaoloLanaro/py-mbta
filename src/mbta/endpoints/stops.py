"""/stops and /stop_events endpoints."""

from __future__ import annotations

from typing import Any, Iterator

from mbta._page import Page
from mbta.endpoints.base import Endpoint, build_params
from mbta.models.prediction import StopEvent
from mbta.models.stop import Stop

__all__ = ["StopsEndpoint", "StopEventsEndpoint"]


class StopsEndpoint(Endpoint):
    """Access stops, stations, and entrances."""

    path = "/stops"

    def _params(
        self,
        *,
        page_limit: int | None = None,
        page_offset: int | None = None,
        sort: str | None = None,
        include: str | list[str] | None = None,
        fields: dict[str, str | list[str]] | None = None,
        date: str | None = None,
        direction_id: int | None = None,
        latitude: float | None = None,
        longitude: float | None = None,
        radius: float | None = None,
        id: str | list[str] | None = None,
        route_type: int | list[int] | None = None,
        route: str | list[str] | None = None,
        service: str | list[str] | None = None,
        location_type: int | list[int] | None = None,
    ) -> dict[str, str]:
        return build_params(
            page_limit=page_limit,
            page_offset=page_offset,
            sort=sort,
            include=include,
            fields=fields,
            filters={
                "date": date,
                "direction_id": direction_id,
                "latitude": latitude,
                "longitude": longitude,
                "radius": radius,
                "id": id,
                "route_type": route_type,
                "route": route,
                "service": service,
                "location_type": location_type,
            },
        )

    def list(self, **kwargs: Any) -> Page[Stop]:
        """List stops.

        Keyword Args:
            date: Only stops served on this ``YYYY-MM-DD`` date.
            direction_id: Direction of travel (with ``route``).
            latitude / longitude / radius: Geographic search.
            id: Stop id(s).
            route_type: GTFS route type(s).
            route: Route id(s).
            service: Service id(s).
            location_type: GTFS location type(s).
            page_limit / page_offset / sort / include / fields: Standard
                JSON:API options.
        """
        return self._list(self._params(**kwargs))

    def iter(self, **kwargs: Any) -> Iterator[Stop]:
        """Like :meth:`list`, but transparently follows pagination."""
        return self._iter(self._params(**kwargs))

    def get(
        self,
        stop_id: str,
        *,
        include: str | list[str] | None = None,
        fields: dict[str, str | list[str]] | None = None,
    ) -> Stop:
        """Fetch a single stop by id."""
        return self._get(stop_id, build_params(include=include, fields=fields))


class StopEventsEndpoint(Endpoint):
    """Access historical stop events (actual arrivals/departures).

    Note: per the MBTA docs, this path may not yet return results. At
    least one filter is required.
    """

    path = "/stop_events"

    def _params(
        self,
        *,
        page_limit: int | None = None,
        page_offset: int | None = None,
        sort: str | None = None,
        include: str | list[str] | None = None,
        fields: dict[str, str | list[str]] | None = None,
        trip: str | list[str] | None = None,
        stop: str | list[str] | None = None,
        route: str | list[str] | None = None,
        vehicle: str | list[str] | None = None,
        direction_id: int | None = None,
    ) -> dict[str, str]:
        return build_params(
            page_limit=page_limit,
            page_offset=page_offset,
            sort=sort,
            include=include,
            fields=fields,
            filters={
                "trip": trip,
                "stop": stop,
                "route": route,
                "vehicle": vehicle,
                "direction_id": direction_id,
            },
        )

    def list(self, **kwargs: Any) -> Page[StopEvent]:
        """List stop events. At least one filter is required.

        Keyword Args:
            trip: Trip id(s).
            stop: Stop id(s).
            route: Route id(s).
            vehicle: Vehicle id(s).
            direction_id: Direction of travel.
            page_limit / page_offset / sort / include / fields: Standard
                JSON:API options.
        """
        return self._list(self._params(**kwargs))

    def iter(self, **kwargs: Any) -> Iterator[StopEvent]:
        """Like :meth:`list`, but transparently follows pagination."""
        return self._iter(self._params(**kwargs))

    def get(
        self,
        stop_event_id: str,
        *,
        include: str | list[str] | None = None,
        fields: dict[str, str | list[str]] | None = None,
    ) -> StopEvent:
        """Fetch a single stop event by id."""
        return self._get(stop_event_id, build_params(include=include, fields=fields))
