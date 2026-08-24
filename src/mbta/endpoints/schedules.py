"""/schedules endpoint."""

from __future__ import annotations

from typing import Any, Iterator

from mbta._page import Page
from mbta.endpoints.base import Endpoint, build_params
from mbta.models.prediction import Schedule

__all__ = ["SchedulesEndpoint"]


class SchedulesEndpoint(Endpoint):
    """Access scheduled stop times.

    The API requires at least one of the ``route``, ``stop``, or
    ``trip`` filters.
    """

    path = "/schedules"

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
        route_type: int | list[int] | None = None,
        min_time: str | None = None,
        max_time: str | None = None,
        route: str | list[str] | None = None,
        stop: str | list[str] | None = None,
        trip: str | list[str] | None = None,
        stop_sequence: int | str | None = None,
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
                "route_type": route_type,
                "min_time": min_time,
                "max_time": max_time,
                "route": route,
                "stop": stop,
                "trip": trip,
                "stop_sequence": stop_sequence,
            },
        )

    def list(self, **kwargs: Any) -> Page[Schedule]:
        """List schedules. Requires route, stop, or trip filter.

        Keyword Args:
            date: Service date (``YYYY-MM-DD``).
            direction_id: Direction of travel.
            route_type: GTFS route type(s).
            min_time / max_time: Time window (``HH:MM``, up to ``29:59``
                for times after midnight).
            route: Route id(s).
            stop: Stop id(s).
            trip: Trip id(s).
            stop_sequence: Position within the trip, or ``"first"``/``"last"``.
            page_limit / page_offset / sort / include / fields: Standard
                JSON:API options.
        """
        return self._list(self._params(**kwargs))

    def iter(self, **kwargs: Any) -> Iterator[Schedule]:
        """Like :meth:`list`, but transparently follows pagination."""
        return self._iter(self._params(**kwargs))
