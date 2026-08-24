"""A page of results from a list endpoint."""

from __future__ import annotations

from typing import TYPE_CHECKING, Generic, Iterator, TypeVar

if TYPE_CHECKING:
    from mbta.models.base import Model

M = TypeVar("M", bound="Model")

__all__ = ["Page"]


class Page(Generic[M]):
    """One page of models plus pagination state.

    Behaves like a sequence (len, iteration, indexing) over the models
    it contains. When the request was paginated (``page_limit`` was
    given), :meth:`next_page` fetches the following page.
    """

    def __init__(self, items: list[M], links: dict[str, str], fetch):
        self._items = items
        self.links = links
        self._fetch = fetch  # callable(url) -> Page[M]

    def __iter__(self) -> Iterator[M]:
        return iter(self._items)

    def __len__(self) -> int:
        return len(self._items)

    def __getitem__(self, index):
        return self._items[index]

    def __repr__(self) -> str:
        return f"Page({self._items!r})"

    @property
    def items(self) -> list[M]:
        """The models on this page."""
        return self._items

    @property
    def has_next(self) -> bool:
        """Whether a subsequent page exists."""
        return "next" in self.links

    def next_page(self) -> "Page[M] | None":
        """Fetch the next page, or return ``None`` on the last page."""
        url = self.links.get("next")
        if url is None:
            return None
        return self._fetch(url)
