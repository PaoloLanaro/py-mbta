"""Layer 3: base endpoint plumbing.

Concrete endpoint classes (``client.routes``, ``client.stops``...)
subclass :class:`Endpoint` and translate friendly keyword arguments
into JSON:API query parameters. All HTTP and decoding concerns live in
the layers below.
"""

from __future__ import annotations

from typing import Any, Iterator

from mbta._http import Transport
from mbta._jsonapi import decode_document
from mbta._page import Page
from mbta.models.base import Model, build_model

__all__ = ["Endpoint", "build_params"]


def build_params(
    *,
    page_limit: int | None = None,
    page_offset: int | None = None,
    sort: str | None = None,
    include: str | list[str] | None = None,
    fields: dict[str, str | list[str]] | None = None,
    filters: dict[str, Any] | None = None,
) -> dict[str, str]:
    """Flatten friendly arguments into JSON:API query parameters.

    * Lists become comma-separated strings (``filter[route]=Red,Orange``).
    * Booleans are lowercased (``filter[canonical]=true``).
    * ``None`` values are dropped.
    """
    params: dict[str, str] = {}
    if page_limit is not None:
        params["page[limit]"] = str(page_limit)
    if page_offset is not None:
        params["page[offset]"] = str(page_offset)
    if sort is not None:
        params["sort"] = sort
    if include is not None:
        params["include"] = _join(include)
    for resource_type, names in (fields or {}).items():
        params[f"fields[{resource_type}]"] = _join(names)
    for name, value in (filters or {}).items():
        if value is None:
            continue
        params[f"filter[{name}]"] = _join(value)
    return params


def _join(value: Any) -> str:
    if isinstance(value, (list, tuple, set)):
        return ",".join(_scalar(v) for v in value)
    return _scalar(value)


def _scalar(value: Any) -> str:
    if isinstance(value, bool):
        return "true" if value else "false"
    return str(value)


class Endpoint:
    """Base class for resource endpoints.

    Subclasses set :attr:`path` and expose ``list()``/``get()`` methods
    with endpoint-specific keyword arguments.
    """

    path: str = ""

    def __init__(self, transport: Transport):
        self._transport = transport

    # -- internal helpers -------------------------------------------------

    def _list(self, params: dict[str, str]) -> Page[Model]:
        return self._page_from(self._transport.get(self.path, params=params))

    def _fetch_url(self, url: str) -> Page[Model]:
        return self._page_from(self._transport.get(url))

    def _page_from(self, payload: dict[str, Any]) -> Page[Model]:
        document = decode_document(payload)
        data = document.data if isinstance(document.data, list) else []
        memo: dict = {}
        items = [build_model(resource, memo) for resource in data]
        return Page(items, document.links, self._fetch_url)

    def _get(self, resource_id: str, params: dict[str, str]) -> Model:
        payload = self._transport.get(f"{self.path}/{resource_id}", params=params)
        document = decode_document(payload)
        assert document.data is not None and not isinstance(document.data, list)
        return build_model(document.data)

    def _iter(self, params: dict[str, str]) -> Iterator[Model]:
        """Iterate models across all pages, following ``next`` links."""
        page: Page[Model] | None = self._list(params)
        while page is not None:
            yield from page
            page = page.next_page()
