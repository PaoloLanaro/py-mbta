"""/routes and /route_patterns endpoints."""

from __future__ import annotations

from typing import Any, Iterator

from mbta._page import Page
from mbta.endpoints.base import Endpoint, build_params
from mbta.models.route import Route, RoutePattern

__all__ = ["RoutesEndpoint", "RoutePatternsEndpoint"]


class RoutesEndpoint(Endpoint):
    """Access transit routes."""

    path = "/routes"

    def _params(
        self,
        *,
        page_limit: int | None = None,
        page_offset: int | None = None,
        sort: str | None = None,
        include: str | list[str] | None = None,
        fields: dict[str, str | list[str]] | None = None,
        stop: str | list[str] | None = None,
        type: int | list[int] | None = None,
        direction_id: int | None = None,
        date: str | None = None,
        id: str | list[str] | None = None,
        listed_route: bool | None = None,
    ) -> dict[str, str]:
        return build_params(
            page_limit=page_limit,
            page_offset=page_offset,
            sort=sort,
            include=include,
            fields=fields,
            filters={
                "stop": stop,
                "type": type,
                "direction_id": direction_id,
                "date": date,
                "id": id,
                "listed_route": listed_route,
            },
        )

    def list(self, **kwargs: Any) -> Page[Route]:
        """List routes.

        Keyword Args:
            stop: Only routes serving these stop id(s).
            type: GTFS route type(s) (0 light rail ... 4 ferry).
            direction_id: Direction of travel.
            date: Only routes valid on this ``YYYY-MM-DD`` date.
            id: Route id(s).
            listed_route: Exclude/include non-listed routes.
            page_limit / page_offset / sort / include / fields: Standard
                JSON:API options.
        """
        return self._list(self._params(**kwargs))

    def iter(self, **kwargs: Any) -> Iterator[Route]:
        """Like :meth:`list`, but transparently follows pagination."""
        return self._iter(self._params(**kwargs))

    def get(
        self,
        route_id: str,
        *,
        include: str | list[str] | None = None,
        fields: dict[str, str | list[str]] | None = None,
    ) -> Route:
        """Fetch a single route by id."""
        return self._get(route_id, build_params(include=include, fields=fields))


class RoutePatternsEndpoint(Endpoint):
    """Access route patterns (stop-sequence variants of a route)."""

    path = "/route_patterns"

    def _params(
        self,
        *,
        page_limit: int | None = None,
        page_offset: int | None = None,
        sort: str | None = None,
        include: str | list[str] | None = None,
        fields: dict[str, str | list[str]] | None = None,
        id: str | list[str] | None = None,
        route: str | list[str] | None = None,
        direction_id: int | None = None,
        stop: str | list[str] | None = None,
        canonical: bool | None = None,
        date: str | None = None,
    ) -> dict[str, str]:
        return build_params(
            page_limit=page_limit,
            page_offset=page_offset,
            sort=sort,
            include=include,
            fields=fields,
            filters={
                "id": id,
                "route": route,
                "direction_id": direction_id,
                "stop": stop,
                "canonical": canonical,
                "date": date,
            },
        )

    def list(self, **kwargs: Any) -> Page[RoutePattern]:
        """List route patterns.

        Keyword Args:
            id: Route pattern id(s).
            route: Route id(s).
            direction_id: Direction of travel.
            stop: Stop id(s).
            canonical: Only canonical (or non-canonical) patterns.
            date: Only patterns valid on this ``YYYY-MM-DD`` date.
            page_limit / page_offset / sort / include / fields: Standard
                JSON:API options.
        """
        return self._list(self._params(**kwargs))

    def iter(self, **kwargs: Any) -> Iterator[RoutePattern]:
        """Like :meth:`list`, but transparently follows pagination."""
        return self._iter(self._params(**kwargs))

    def get(
        self,
        route_pattern_id: str,
        *,
        include: str | list[str] | None = None,
        fields: dict[str, str | list[str]] | None = None,
    ) -> RoutePattern:
        """Fetch a single route pattern by id."""
        return self._get(route_pattern_id, build_params(include=include, fields=fields))
