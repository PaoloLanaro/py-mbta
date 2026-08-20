"""Tests for Page and the endpoint base plumbing."""

import responses

from mbta._http import DEFAULT_BASE_URL, Transport
from mbta.endpoints.base import Endpoint, build_params


class FakeEndpoint(Endpoint):
    path = "/widgets"

    def list(self, **kwargs):
        return self._list(build_params(**kwargs))

    def iter(self, **kwargs):
        return self._iter(build_params(**kwargs))

    def get(self, resource_id, **kwargs):
        return self._get(resource_id, build_params(**kwargs))


def _widget(id):
    return {"type": "widget", "id": id, "attributes": {}}


def test_build_params_flattening():
    params = build_params(
        page_limit=5,
        page_offset=10,
        sort="-name",
        include=["route", "stop"],
        fields={"route": ["long_name", "color"]},
        filters={"route": ["Red", "Orange"], "canonical": True, "direction_id": 0, "skip": None},
    )
    assert params == {
        "page[limit]": "5",
        "page[offset]": "10",
        "sort": "-name",
        "include": "route,stop",
        "fields[route]": "long_name,color",
        "filter[route]": "Red,Orange",
        "filter[canonical]": "true",
        "filter[direction_id]": "0",
    }


def test_build_params_empty():
    assert build_params() == {}


@responses.activate
def test_list_returns_page():
    responses.get(f"{DEFAULT_BASE_URL}/widgets", json={"data": [_widget("a"), _widget("b")]})
    page = FakeEndpoint(Transport()).list()
    assert len(page) == 2
    assert [m.id for m in page] == ["a", "b"]
    assert page[0].id == "a"
    assert page.has_next is False
    assert page.next_page() is None


@responses.activate
def test_page_follows_next_link():
    next_url = f"{DEFAULT_BASE_URL}/widgets?page%5Boffset%5D=1&page%5Blimit%5D=1"
    responses.get(
        f"{DEFAULT_BASE_URL}/widgets",
        json={"data": [_widget("a")], "links": {"next": next_url}},
    )
    responses.get(next_url, json={"data": [_widget("b")], "links": {}})
    page = FakeEndpoint(Transport()).list(page_limit=1)
    assert page.has_next
    page2 = page.next_page()
    assert [m.id for m in page2] == ["b"]
    assert page2.has_next is False


@responses.activate
def test_iter_spans_pages():
    next_url = f"{DEFAULT_BASE_URL}/widgets?page%5Boffset%5D=1"
    responses.get(
        f"{DEFAULT_BASE_URL}/widgets",
        json={"data": [_widget("a")], "links": {"next": next_url}},
    )
    responses.get(next_url, json={"data": [_widget("b")]})
    ids = [m.id for m in FakeEndpoint(Transport()).iter(page_limit=1)]
    assert ids == ["a", "b"]


@responses.activate
def test_get_returns_single_model():
    responses.get(f"{DEFAULT_BASE_URL}/widgets/a", json={"data": _widget("a")})
    model = FakeEndpoint(Transport()).get("a")
    assert model.id == "a"
