"""/vehicles endpoints."""

from __future__ import annotations

from typing import Any, Iterator

from mbta._page import Page
from mbta.endpoints.base import Endpoint, build_params
from mbta.models.vehicle import Vehicle

__all__ = ["VehiclesEndpoint"]


class VehiclesEndpoint(Endpoint):
    """Access real-time vehicle positions."""

    path = "/vehicles"

    def _params(
        self,
        *,
        page_limit: int | None = None,
        page_offset: int | None = None,
        sort: str | None = None,
        include: str | list[str] | None = None,
        fields: dict[str, str | list[str]] | None = None,
        id: str | list[str] | None = None,
        trip: str | list[str] | None = None,
        label: str | list[str] | None = None,
        route: str | list[str] | None = None,
        direction_id: int | None = None,
        route_type: int | list[int] | None = None,
        revenue: str | list[str] | None = None,
    ) -> dict[str, str]:
        return build_params(
            page_limit=page_limit,
            page_offset=page_offset,
            sort=sort,
            include=include,
            fields=fields,
            filters={
                "id": id,
                "trip": trip,
                "label": label,
                "route": route,
                "direction_id": direction_id,
                "route_type": route_type,
                "revenue": revenue,
            },
        )

    def list(self, **kwargs: Any) -> Page[Vehicle]:
        """List vehicles.

        Keyword Args:
            id: Vehicle id(s).
            trip: Trip id(s).
            label: Vehicle label(s).
            route: Route id(s).
            direction_id: Direction of travel.
            route_type: GTFS route type(s).
            revenue: Revenue status(es).
            page_limit / page_offset / sort / include / fields: Standard
                JSON:API options.
        """
        return self._list(self._params(**kwargs))

    def iter(self, **kwargs: Any) -> Iterator[Vehicle]:
        """Like :meth:`list`, but transparently follows pagination."""
        return self._iter(self._params(**kwargs))

    def get(
        self,
        vehicle_id: str,
        *,
        include: str | list[str] | None = None,
        fields: dict[str, str | list[str]] | None = None,
    ) -> Vehicle:
        """Fetch a single vehicle by id."""
        return self._get(vehicle_id, build_params(include=include, fields=fields))
