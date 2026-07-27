import types
import typing
from dataclasses import MISSING, fields, is_dataclass
from datetime import date, datetime
from enum import Enum

from mbta.errors import MBTADecodeError

# Cache resolved hints since get_type_hints re-evaluates string annotations every call
_HINTS: dict[type, dict[str, type]] = {}


def _hints(cls):
    if cls not in _HINTS:
        _HINTS[cls] = typing.get_type_hints(cls)
    return _HINTS[cls]


# Unwraps `type Links = dict[str, str]` style aliases to the type they stand for
def _resolve(annotation):
    return getattr(annotation, "__value__", annotation)


def _is_optional(annotation):
    return type(None) in typing.get_args(annotation)


# Drops NoneType from a union, returning the branches that carry real values
def _value_branches(annotation):
    return [arg for arg in typing.get_args(annotation) if arg is not type(None)]


def _decode_value(value, annotation, path):
    annotation = _resolve(annotation)
    origin = typing.get_origin(annotation)

    if origin in (typing.Union, types.UnionType):
        if value is None:
            if not _is_optional(annotation):
                raise MBTADecodeError(path, "got null for a non-optional field")
            return None
        branches = _value_branches(annotation)
        if len(branches) == 1:
            return _decode_value(value, branches[0], path)
        # Ambiguous unions like `str | int` only appear for already-decoded scalars
        for branch in branches:
            if isinstance(value, _resolve(branch)):
                return value
        return value

    if value is None:
        raise MBTADecodeError(path, "got null for a non-optional field")

    if origin in (list, tuple):
        if not isinstance(value, list):
            raise MBTADecodeError(path, f"expected a list, got {type(value).__name__}")
        item_annotation = typing.get_args(annotation)[0]
        return [
            _decode_value(item, item_annotation, f"{path}[{index}]")
            for index, item in enumerate(value)
        ]

    if origin is dict:
        if not isinstance(value, dict):
            raise MBTADecodeError(path, f"expected an object, got {type(value).__name__}")
        return value

    if is_dataclass(annotation):
        return decode(value, annotation, path)

    if isinstance(annotation, type) and issubclass(annotation, Enum):
        try:
            return annotation(value)
        except ValueError:
            raise MBTADecodeError(
                path, f"{value!r} is not a known {annotation.__name__}"
            ) from None

    # datetime before date, since a datetime is also a date subclass
    if annotation is datetime:
        return _decode_datetime(value, path)
    if annotation is date:
        return _decode_date(value, path)

    if annotation is float and isinstance(value, int) and not isinstance(value, bool):
        return float(value)

    if isinstance(annotation, type) and not isinstance(value, annotation):
        raise MBTADecodeError(
            path, f"expected {annotation.__name__}, got {type(value).__name__}"
        )
    return value


def _decode_datetime(value, path):
    try:
        return datetime.fromisoformat(value)
    except (TypeError, ValueError):
        raise MBTADecodeError(path, f"{value!r} is not an ISO 8601 datetime") from None


def _decode_date(value, path):
    try:
        return date.fromisoformat(value)
    except (TypeError, ValueError):
        raise MBTADecodeError(path, f"{value!r} is not an ISO 8601 date") from None


# Builds a model from a decoded JSON dict, driven entirely by the dataclass type hints
def decode(payload, model, path="$"):
    if not isinstance(payload, dict):
        raise MBTADecodeError(path, f"expected an object, got {type(payload).__name__}")

    hints = _hints(model)
    kwargs = {}
    for field in fields(model):
        annotation = hints[field.name]
        field_path = f"{path}.{field.name}"
        if field.name not in payload:
            # Sparse fieldsets, omitted informed_entity keys and stale spec entries all
            # arrive as missing keys, so fall back to a default before treating it as null
            if field.default is not MISSING or field.default_factory is not MISSING:
                continue
            if _is_optional(annotation):
                kwargs[field.name] = None
                continue
            raise MBTADecodeError(field_path, "missing from the response")
        kwargs[field.name] = _decode_value(payload[field.name], annotation, field_path)
    return model(**kwargs)


# JSON-API splits a resource across attributes/relationships/id/type, so flatten it first
def decode_resource(payload, model, path="$"):
    if not isinstance(payload, dict):
        raise MBTADecodeError(path, f"expected an object, got {type(payload).__name__}")

    flattened = {
        "id": payload.get("id"),
        "type": payload.get("type"),
        "attributes": payload.get("attributes", {}),
    }
    for key in ("relationships", "links"):
        if payload.get(key):
            flattened[key] = payload[key]
    return decode(flattened, model, path)
