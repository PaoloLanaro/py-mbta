"""Layer 2: JSON:API decoding.

The MBTA V3 API speaks `JSON:API <https://jsonapi.org>`_: responses look
like ``{"data": ..., "included": [...], "links": {...}}`` where each
resource object has ``type``, ``id``, ``attributes``, and
``relationships``. This module flattens that structure into plain
:class:`Resource` objects and resolves sideloaded ``included``
resources, so upper layers never touch raw JSON:API documents.

This layer knows nothing about HTTP and nothing about specific MBTA
resource types.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

__all__ = ["Resource", "Document", "decode_document"]


@dataclass
class Resource:
    """A single decoded JSON:API resource object.

    Attributes:
        type: JSON:API resource type (e.g. ``"route"``).
        id: Resource identifier.
        attributes: Flattened attributes dict.
        relationships: Mapping of relationship name to related
            :class:`Resource` (to-one), list of :class:`Resource`
            (to-many), or ``None``. Related resources are fully
            hydrated when present in the document's ``included`` array;
            otherwise they are stubs carrying only ``type`` and ``id``.
    """

    type: str
    id: str
    attributes: dict[str, Any] = field(default_factory=dict)
    relationships: dict[str, "Resource | list[Resource] | None"] = field(default_factory=dict)


@dataclass
class Document:
    """A decoded JSON:API document.

    Attributes:
        data: The primary resource(s). A list for collection endpoints,
            a single :class:`Resource` for detail endpoints, or ``None``.
        links: Pagination links (``first``/``prev``/``next``/``last``)
            when the request was paginated.
    """

    data: Resource | list[Resource] | None
    links: dict[str, str] = field(default_factory=dict)


def decode_document(payload: dict[str, Any]) -> Document:
    """Decode a raw JSON:API response body into a :class:`Document`.

    Relationship linkage is resolved against the ``included`` array:
    any relationship whose target is sideloaded becomes a fully
    hydrated :class:`Resource`; otherwise a type/id stub is used.
    """
    index: dict[tuple[str, str], Resource] = {}

    # First pass: create Resource shells for primary data and includes so
    # circular relationships resolve to the same objects.
    raw_primary = payload.get("data")
    raw_objects: list[dict[str, Any]] = []
    if isinstance(raw_primary, list):
        raw_objects.extend(raw_primary)
    elif isinstance(raw_primary, dict):
        raw_objects.append(raw_primary)
    raw_objects.extend(payload.get("included") or [])

    for raw in raw_objects:
        key = (raw["type"], raw["id"])
        if key not in index:
            index[key] = Resource(type=raw["type"], id=raw["id"], attributes=raw.get("attributes") or {})

    # Second pass: wire relationships.
    for raw in raw_objects:
        resource = index[(raw["type"], raw["id"])]
        for name, rel in (raw.get("relationships") or {}).items():
            resource.relationships[name] = _resolve_linkage(rel.get("data"), index)

    if isinstance(raw_primary, list):
        data: Resource | list[Resource] | None = [index[(r["type"], r["id"])] for r in raw_primary]
    elif isinstance(raw_primary, dict):
        data = index[(raw_primary["type"], raw_primary["id"])]
    else:
        data = None

    links = {k: v for k, v in (payload.get("links") or {}).items() if isinstance(v, str)}
    return Document(data=data, links=links)


def _resolve_linkage(
    linkage: Any,
    index: dict[tuple[str, str], Resource],
) -> Resource | list[Resource] | None:
    """Turn raw relationship linkage into Resource objects or stubs."""
    if linkage is None:
        return None
    if isinstance(linkage, list):
        return [_resolve_one(item, index) for item in linkage]
    return _resolve_one(linkage, index)


def _resolve_one(identifier: dict[str, Any], index: dict[tuple[str, str], Resource]) -> Resource:
    key = (identifier["type"], identifier["id"])
    existing = index.get(key)
    if existing is not None:
        return existing
    return Resource(type=identifier["type"], id=identifier["id"])
