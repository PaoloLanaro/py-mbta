"""Tests for the JSON:API decoder."""

from mbta._jsonapi import Resource, decode_document


def _route(id="Red"):
    return {
        "type": "route",
        "id": id,
        "attributes": {"long_name": "Red Line", "type": 1},
        "relationships": {"line": {"data": {"type": "line", "id": "line-Red"}}},
    }


def test_decode_collection():
    doc = decode_document({"data": [_route("Red"), _route("Orange")]})
    assert isinstance(doc.data, list)
    assert [r.id for r in doc.data] == ["Red", "Orange"]
    assert doc.data[0].type == "route"
    assert doc.data[0].attributes["long_name"] == "Red Line"


def test_decode_single_resource():
    doc = decode_document({"data": _route()})
    assert isinstance(doc.data, Resource)
    assert doc.data.id == "Red"


def test_decode_null_data():
    assert decode_document({"data": None}).data is None


def test_relationship_stub_when_not_included():
    doc = decode_document({"data": _route()})
    line = doc.data.relationships["line"]
    assert line.type == "line"
    assert line.id == "line-Red"
    assert line.attributes == {}


def test_relationship_hydrated_from_included():
    payload = {
        "data": _route(),
        "included": [
            {"type": "line", "id": "line-Red", "attributes": {"color": "DA291C"}}
        ],
    }
    doc = decode_document(payload)
    line = doc.data.relationships["line"]
    assert line.attributes["color"] == "DA291C"


def test_to_many_relationship():
    payload = {
        "data": {
            "type": "route",
            "id": "Red",
            "attributes": {},
            "relationships": {
                "route_patterns": {
                    "data": [
                        {"type": "route_pattern", "id": "Red-1-0"},
                        {"type": "route_pattern", "id": "Red-1-1"},
                    ]
                }
            },
        }
    }
    doc = decode_document(payload)
    patterns = doc.data.relationships["route_patterns"]
    assert [p.id for p in patterns] == ["Red-1-0", "Red-1-1"]


def test_null_to_one_relationship():
    payload = {
        "data": {
            "type": "stop",
            "id": "70061",
            "attributes": {},
            "relationships": {"parent_station": {"data": None}},
        }
    }
    doc = decode_document(payload)
    assert doc.data.relationships["parent_station"] is None


def test_included_resources_shared_identity():
    """Two resources referencing the same include resolve to one object."""
    payload = {
        "data": [
            {
                "type": "prediction",
                "id": "p1",
                "attributes": {},
                "relationships": {"route": {"data": {"type": "route", "id": "Red"}}},
            },
            {
                "type": "prediction",
                "id": "p2",
                "attributes": {},
                "relationships": {"route": {"data": {"type": "route", "id": "Red"}}},
            },
        ],
        "included": [{"type": "route", "id": "Red", "attributes": {"long_name": "Red Line"}}],
    }
    doc = decode_document(payload)
    assert doc.data[0].relationships["route"] is doc.data[1].relationships["route"]


def test_pagination_links_extracted():
    payload = {
        "data": [],
        "links": {"next": "https://api-v3.mbta.com/stops?page[offset]=10", "self": None},
    }
    doc = decode_document(payload)
    assert doc.links == {"next": "https://api-v3.mbta.com/stops?page[offset]=10"}
