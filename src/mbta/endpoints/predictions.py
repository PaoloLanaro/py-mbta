"""/predictions endpoint."""

from __future__ import annotations

from typing import Any, Iterator

from mbta._page import Page
from mbta.endpoints.base import Endpoint, build_params
from mbta.models.prediction import Prediction

__all__ = ["PredictionsEndpoint"]


class PredictionsEndpoint(Endpoint):
    """Access real-time arrival/departure predictions.

    The API requires at least one filter; unfiltered requests fail.
    """

    path = "/predictions"

    def _params(
        self,
        *,
        page_limit: int | None = None,
        page_offset: int | None = None,
        sort: str | None = None,
        include: str | list[str] | None = None,
        fields: dict[str, str | list[str]] | None = None,
        latitude: float | None = None,
        longitude: float | None = None,
        radius: float | None = None,
        direction_id: int | None = None,
        route_type: int | list[int] | None = None,
        stop: str | list[str] | None = None,
        route: str | list[str] | None = None,
        trip: str | list[str] | None = None,
        route_pattern: str | list[str] | None = None,
        revenue: str | list[str] | None = None,
    ) -> dict[str, str]:
        return build_params(
            page_limit=page_limit,
            page_offset=page_offset,
            sort=sort,
            include=include,
            fields=fields,
            filters={
                "latitude": latitude,
                "longitude": longitude,
                "radius": radius,
                "direction_id": direction_id,
                "route_type": route_type,
                "stop": stop,
                "route": route,
                "trip": trip,
                "route_pattern": route_pattern,
                "revenue": revenue,
            },
        )

    def list(self, **kwargs: Any) -> Page[Prediction]:
        """List predictions. At least one filter is required.

        Keyword Args:
            latitude / longitude / radius: Geographic search.
            direction_id: Direction of travel.
            route_type: GTFS route type(s).
            stop: Stop id(s).
            route: Route id(s).
            trip: Trip id(s).
            route_pattern: Route pattern id(s).
            revenue: Revenue status(es).
            page_limit / page_offset / sort / include / fields: Standard
                JSON:API options.
        """
        return self._list(self._params(**kwargs))

    def iter(self, **kwargs: Any) -> Iterator[Prediction]:
        """Like :meth:`list`, but transparently follows pagination."""
        return self._iter(self._params(**kwargs))
