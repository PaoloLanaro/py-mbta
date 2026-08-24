"""/alerts endpoints."""

from __future__ import annotations

from typing import Any, Iterator

from mbta._page import Page
from mbta.endpoints.base import Endpoint, build_params
from mbta.models.alert import Alert

__all__ = ["AlertsEndpoint"]


class AlertsEndpoint(Endpoint):
    """Access service alerts."""

    path = "/alerts"

    def _params(
        self,
        *,
        page_limit: int | None = None,
        page_offset: int | None = None,
        sort: str | None = None,
        include: str | list[str] | None = None,
        fields: dict[str, str | list[str]] | None = None,
        activity: str | list[str] | None = None,
        route_type: int | list[int] | None = None,
        direction_id: int | None = None,
        route: str | list[str] | None = None,
        stop: str | list[str] | None = None,
        trip: str | list[str] | None = None,
        facility: str | list[str] | None = None,
        id: str | list[str] | None = None,
        banner: bool | None = None,
        datetime: str | None = None,
        lifecycle: str | list[str] | None = None,
        severity: int | list[int] | None = None,
    ) -> dict[str, str]:
        return build_params(
            page_limit=page_limit,
            page_offset=page_offset,
            sort=sort,
            include=include,
            fields=fields,
            filters={
                "activity": activity,
                "route_type": route_type,
                "direction_id": direction_id,
                "route": route,
                "stop": stop,
                "trip": trip,
                "facility": facility,
                "id": id,
                "banner": banner,
                "datetime": datetime,
                "lifecycle": lifecycle,
                "severity": severity,
            },
        )

    def list(self, **kwargs: Any) -> Page[Alert]:
        """List alerts. See the swagger docs for filter semantics.

        Keyword Args:
            activity: Filter to alerts affecting these activities
                (e.g. ``"BOARD"``, ``"PARK_CAR"``).
            route_type: GTFS route type(s).
            direction_id: Direction of travel.
            route: Route id(s).
            stop: Stop id(s).
            trip: Trip id(s).
            facility: Facility id(s).
            id: Alert id(s).
            banner: Only alerts with (or without) a banner.
            datetime: Alerts active at a time (ISO 8601 or ``"NOW"``).
            lifecycle: Lifecycle state(s) (e.g. ``"ONGOING"``).
            severity: Severity level(s).
            page_limit / page_offset / sort / include / fields: Standard
                JSON:API options.
        """
        return self._list(self._params(**kwargs))

    def iter(self, **kwargs: Any) -> Iterator[Alert]:
        """Like :meth:`list`, but transparently follows pagination."""
        return self._iter(self._params(**kwargs))

    def get(
        self,
        alert_id: str,
        *,
        include: str | list[str] | None = None,
        fields: dict[str, str | list[str]] | None = None,
    ) -> Alert:
        """Fetch a single alert by id."""
        return self._get(alert_id, build_params(include=include, fields=fields))
