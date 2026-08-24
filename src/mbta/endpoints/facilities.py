"""/facilities and /live_facilities endpoints."""

from __future__ import annotations

from typing import Any, Iterator

from mbta._page import Page
from mbta.endpoints.base import Endpoint, build_params
from mbta.models.facility import Facility, LiveFacility

__all__ = ["FacilitiesEndpoint", "LiveFacilitiesEndpoint"]


class FacilitiesEndpoint(Endpoint):
    """Access station amenities (elevators, escalators, parking...)."""

    path = "/facilities"

    def _params(
        self,
        *,
        page_limit: int | None = None,
        page_offset: int | None = None,
        sort: str | None = None,
        include: str | list[str] | None = None,
        fields: dict[str, str | list[str]] | None = None,
        stop: str | list[str] | None = None,
        type: str | list[str] | None = None,
    ) -> dict[str, str]:
        return build_params(
            page_limit=page_limit,
            page_offset=page_offset,
            sort=sort,
            include=include,
            fields=fields,
            filters={"stop": stop, "type": type},
        )

    def list(self, **kwargs: Any) -> Page[Facility]:
        """List facilities.

        Keyword Args:
            stop: Stop id(s).
            type: Facility type(s) (e.g. ``"ELEVATOR"``, ``"PARKING_AREA"``).
            page_limit / page_offset / sort / include / fields: Standard
                JSON:API options.
        """
        return self._list(self._params(**kwargs))

    def iter(self, **kwargs: Any) -> Iterator[Facility]:
        """Like :meth:`list`, but transparently follows pagination."""
        return self._iter(self._params(**kwargs))

    def get(
        self,
        facility_id: str,
        *,
        include: str | list[str] | None = None,
        fields: dict[str, str | list[str]] | None = None,
    ) -> Facility:
        """Fetch a single facility by id."""
        return self._get(facility_id, build_params(include=include, fields=fields))


class LiveFacilitiesEndpoint(Endpoint):
    """Access live facility status (e.g. parking availability)."""

    path = "/live_facilities"

    def _params(
        self,
        *,
        page_limit: int | None = None,
        page_offset: int | None = None,
        sort: str | None = None,
        include: str | list[str] | None = None,
        fields: dict[str, str | list[str]] | None = None,
        id: str | list[str] | None = None,
    ) -> dict[str, str]:
        return build_params(
            page_limit=page_limit,
            page_offset=page_offset,
            sort=sort,
            include=include,
            fields=fields,
            filters={"id": id},
        )

    def list(self, **kwargs: Any) -> Page[LiveFacility]:
        """List live facility statuses. Requires the ``id`` filter.

        Keyword Args:
            id: Facility id(s) -- at least one is required by the API.
            page_limit / page_offset / sort / include / fields: Standard
                JSON:API options.
        """
        return self._list(self._params(**kwargs))

    def iter(self, **kwargs: Any) -> Iterator[LiveFacility]:
        """Like :meth:`list`, but transparently follows pagination."""
        return self._iter(self._params(**kwargs))

    def get(
        self,
        facility_id: str,
        *,
        include: str | list[str] | None = None,
        fields: dict[str, str | list[str]] | None = None,
    ) -> LiveFacility:
        """Fetch live status for a single facility by id."""
        return self._get(facility_id, build_params(include=include, fields=fields))
