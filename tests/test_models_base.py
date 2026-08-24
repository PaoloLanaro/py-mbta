"""Tests for the model base infrastructure."""

from dataclasses import dataclass
from datetime import date, datetime

from mbta._jsonapi import Resource, decode_document
from mbta.models.base import (
    Model,
    build_model,
    parse_date,
    parse_datetime,
    register,
    rel_id,
    rel_ids,
)


@register("widget")
@dataclass
class Widget(Model):
    name: str = ""

    @classmethod
    def _from_resource(cls, resource):
        return cls(id=resource.id, name=resource.attributes.get("name", ""))


def test_build_model_dispatches_on_type():
    model = build_model(Resource(type="widget", id="w1", attributes={"name": "gizmo"}))
    assert isinstance(model, Widget)
    assert model.name == "gizmo"


def test_unknown_type_falls_back_to_base_model():
    model = build_model(Resource(type="mystery", id="m1", attributes={"x": 1}))
    assert type(model) is Model
    assert model.id == "m1"


def test_related_hydrated_only_for_sideloaded_resources():
    payload = {
        "data": {
            "type": "widget",
            "id": "w1",
            "attributes": {"name": "gizmo"},
            "relationships": {
                "hydrated": {"data": {"type": "widget", "id": "w2"}},
                "stub": {"data": {"type": "widget", "id": "w3"}},
            },
        },
        "included": [{"type": "widget", "id": "w2", "attributes": {"name": "inner"}}],
    }
    doc = decode_document(payload)
    model = build_model(doc.data)
    assert model.related["hydrated"].name == "inner"
    assert "stub" not in model.related


def test_shared_include_maps_to_single_model():
    payload = {
        "data": [
            {
                "type": "widget",
                "id": "a",
                "attributes": {"name": "a"},
                "relationships": {"peer": {"data": {"type": "widget", "id": "shared"}}},
            },
            {
                "type": "widget",
                "id": "b",
                "attributes": {"name": "b"},
                "relationships": {"peer": {"data": {"type": "widget", "id": "shared"}}},
            },
        ],
        "included": [{"type": "widget", "id": "shared", "attributes": {"name": "s"}}],
    }
    doc = decode_document(payload)
    memo = {}
    models = [build_model(r, memo) for r in doc.data]
    assert models[0].related["peer"] is models[1].related["peer"]


def test_parse_helpers():
    assert parse_datetime(None) is None
    dt = parse_datetime("2017-08-14T15:04:00-04:00")
    assert isinstance(dt, datetime) and dt.hour == 15
    assert parse_date(None) is None
    assert parse_date("2017-08-14") == date(2017, 8, 14)


def test_rel_helpers():
    resource = Resource(
        type="widget",
        id="w",
        relationships={
            "one": Resource(type="line", id="l1"),
            "many": [Resource(type="rp", id="r1"), Resource(type="rp", id="r2")],
            "empty": None,
        },
    )
    assert rel_id(resource, "one") == "l1"
    assert rel_id(resource, "empty") is None
    assert rel_id(resource, "missing") is None
    assert rel_ids(resource, "many") == ["r1", "r2"]
    assert rel_ids(resource, "one") == ["l1"]
    assert rel_ids(resource, "missing") == []
