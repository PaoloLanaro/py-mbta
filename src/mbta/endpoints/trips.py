"""/trips endpoints."""

from __future__ import annotations

from typing import Any, Iterator

from mbta._page import Page
from mbta.endpoints.base import Endpoint, build_params
from mbta.models.trip import Trip

__all__ = ["TripsEndpoint"]


class TripsEndpoint(Endpoint):
    """Access trips."""

    path = "/trips"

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
        route: str | list[str] | None = None,
        route_pattern: str | list[str] | None = None,
        id: str | list[str] | None = None,
        name: str | list[str] | None = None,
        revenue: str | list[str] | None = None,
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
                "route": route,
                "route_pattern": route_pattern,
                "id": id,
                "name": name,
                "revenue": revenue,
            },
        )

    def list(self, **kwargs: Any) -> Page[Trip]:
        """List trips. Requires an id, route, route_pattern, or name filter.

        Keyword Args:
            date: Only trips on this ``YYYY-MM-DD`` service date.
            direction_id: Direction of travel.
            route: Route id(s).
            route_pattern: Route pattern id(s).
            id: Trip id(s).
            name: Trip name(s).
            revenue: Revenue status(es).
            page_limit / page_offset / sort / include / fields: Standard
                JSON:API options.
        """
        return self._list(self._params(**kwargs))

    def iter(self, **kwargs: Any) -> Iterator[Trip]:
        """Like :meth:`list`, but transparently follows pagination."""
        return self._iter(self._params(**kwargs))

    def get(
        self,
        trip_id: str,
        *,
        include: str | list[str] | None = None,
        fields: dict[str, str | list[str]] | None = None,
    ) -> Trip:
        """Fetch a single trip by id."""
        return self._get(trip_id, build_params(include=include, fields=fields))
