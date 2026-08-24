"""Layer 4: typed models for MBTA resources.

Each JSON:API resource type maps to a lightweight dataclass. Models are
built from decoded :class:`~mbta._jsonapi.Resource` objects via
:func:`build_model`, which dispatches on the resource ``type`` using a
registry that model modules populate at import time.

Design notes:

* Relationships are exposed as id fields (``route_id``,
  ``parent_station_id``...) so every model is cheap and acyclic.
* When related resources were sideloaded with ``include=``, hydrated
  models are additionally available in :attr:`Model.related`, keyed by
  relationship name.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import date, datetime
from typing import Any, Callable, TypeVar

from mbta._jsonapi import Resource

__all__ = ["Model", "build_model", "register"]


@dataclass
class Model:
    """Base class for all MBTA resource models.

    Attributes:
        id: The resource identifier.
        related: Hydrated related models, keyed by relationship name.
            Only populated for relationships that were sideloaded via
            the ``include=`` query parameter.
    """

    id: str
    related: dict[str, "Model | list[Model] | None"] = field(default_factory=dict, repr=False)


_REGISTRY: dict[str, Callable[..., Model]] = {}

M = TypeVar("M", bound=type)


def register(jsonapi_type: str) -> Callable[[M], M]:
    """Class decorator: map a JSON:API ``type`` string to a model class.

    The decorated class must define ``_from_resource(resource) -> Model``.
    """

    def decorator(cls: M) -> M:
        _REGISTRY[jsonapi_type] = cls
        return cls

    return decorator


def build_model(resource: Resource, _memo: dict[tuple[str, str], Model] | None = None) -> Model:
    """Build the typed model for a decoded resource.

    Unknown resource types fall back to a plain :class:`Model` carrying
    only the id, so new API types never break decoding.

    A memo table guarantees that a resource appearing multiple times in
    one document (e.g. a shared ``include``) maps to one model instance,
    and prevents infinite recursion on circular relationships.
    """
    memo = _memo if _memo is not None else {}
    key = (resource.type, resource.id)
    if key in memo:
        return memo[key]

    cls = _REGISTRY.get(resource.type)
    if cls is None:
        model = Model(id=resource.id)
    else:
        model = cls._from_resource(resource)  # type: ignore[attr-defined]
    memo[key] = model

    # Hydrate sideloaded relationships (stubs have empty attributes and
    # aren't worth surfacing as models).
    for name, rel in resource.relationships.items():
        if isinstance(rel, Resource) and rel.attributes:
            model.related[name] = build_model(rel, memo)
        elif isinstance(rel, list):
            hydrated = [build_model(r, memo) for r in rel if r.attributes]
            if hydrated:
                model.related[name] = hydrated
    return model


# ---------------------------------------------------------------------------
# Attribute parsing helpers used by concrete models.
# ---------------------------------------------------------------------------


def parse_datetime(value: Any) -> datetime | None:
    """Parse an ISO 8601 timestamp string, tolerating null/absent values."""
    if value is None:
        return None
    return datetime.fromisoformat(value)


def parse_date(value: Any) -> date | None:
    """Parse a ``YYYY-MM-DD`` date string, tolerating null/absent values."""
    if value is None:
        return None
    return date.fromisoformat(value)


def rel_id(resource: Resource, name: str) -> str | None:
    """Return the id of a to-one relationship, or None."""
    rel = resource.relationships.get(name)
    return rel.id if isinstance(rel, Resource) else None


def rel_ids(resource: Resource, name: str) -> list[str]:
    """Return the ids of a to-many relationship (empty when absent)."""
    rel = resource.relationships.get(name)
    if isinstance(rel, list):
        return [r.id for r in rel]
    if isinstance(rel, Resource):
        return [rel.id]
    return []
