"""/shapes endpoints."""

from __future__ import annotations

from typing import Any, Iterator

from mbta._page import Page
from mbta.endpoints.base import Endpoint, build_params
from mbta.models.route import Shape

__all__ = ["ShapesEndpoint"]


class ShapesEndpoint(Endpoint):
    """Access vehicle path shapes (encoded polylines)."""

    path = "/shapes"

    def _params(
        self,
        *,
        page_limit: int | None = None,
        page_offset: int | None = None,
        sort: str | None = None,
        fields: dict[str, str | list[str]] | None = None,
        route: str | list[str] | None = None,
    ) -> dict[str, str]:
        return build_params(
            page_limit=page_limit,
            page_offset=page_offset,
            sort=sort,
            fields=fields,
            filters={"route": route},
        )

    def list(self, **kwargs: Any) -> Page[Shape]:
        """List shapes. The ``route`` filter is required by the API.

        Keyword Args:
            route: Route id(s) -- required.
            page_limit / page_offset / sort / fields: Standard JSON:API
                options.
        """
        return self._list(self._params(**kwargs))

    def iter(self, **kwargs: Any) -> Iterator[Shape]:
        """Like :meth:`list`, but transparently follows pagination."""
        return self._iter(self._params(**kwargs))

    def get(
        self,
        shape_id: str,
        *,
        fields: dict[str, str | list[str]] | None = None,
    ) -> Shape:
        """Fetch a single shape by id."""
        return self._get(shape_id, build_params(fields=fields))
