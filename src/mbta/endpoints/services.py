"""/services endpoints."""

from __future__ import annotations

from typing import Any, Iterator

from mbta._page import Page
from mbta.endpoints.base import Endpoint, build_params
from mbta.models.service import Service

__all__ = ["ServicesEndpoint"]


class ServicesEndpoint(Endpoint):
    """Access service calendars."""

    path = "/services"

    def _params(
        self,
        *,
        page_limit: int | None = None,
        page_offset: int | None = None,
        sort: str | None = None,
        fields: dict[str, str | list[str]] | None = None,
        id: str | list[str] | None = None,
        route: str | list[str] | None = None,
    ) -> dict[str, str]:
        return build_params(
            page_limit=page_limit,
            page_offset=page_offset,
            sort=sort,
            fields=fields,
            filters={"id": id, "route": route},
        )

    def list(self, **kwargs: Any) -> Page[Service]:
        """List services.

        Keyword Args:
            id: Service id(s).
            route: Route id(s).
            page_limit / page_offset / sort / fields: Standard JSON:API
                options.
        """
        return self._list(self._params(**kwargs))

    def iter(self, **kwargs: Any) -> Iterator[Service]:
        """Like :meth:`list`, but transparently follows pagination."""
        return self._iter(self._params(**kwargs))

    def get(
        self,
        service_id: str,
        *,
        fields: dict[str, str | list[str]] | None = None,
    ) -> Service:
        """Fetch a single service by id."""
        return self._get(service_id, build_params(fields=fields))
