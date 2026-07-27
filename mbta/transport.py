import requests

from mbta.decode import decode_resource
from mbta.errors import MBTAError, error_for_status
from mbta.models.page import Page
from mbta.models.registry import MODELS_BY_TYPE


class Transport:
    def __init__(self, api_key, base_url, timeout=10, session=None):
        self.base_url = base_url.rstrip("/")
        self.timeout = timeout
        self.session = session or requests.Session()
        # Keyless requests work but are capped at 20/min, so only send the header if set
        if api_key:
            self.session.headers["x-api-key"] = api_key

    def get(self, path, params=None):
        url = self.base_url + path
        try:
            response = self.session.get(
                url, params=_clean_params(params), timeout=self.timeout
            )
        except requests.RequestException as exception:
            raise MBTAError(f"request to {url} failed: {exception}") from exception

        if response.status_code != 200:
            raise error_for_status(
                response.status_code,
                _errors_from(response),
                response.headers.get("x-ratelimit-reset"),
            )
        return response.json()

    # Single-resource endpoints, whose envelope has no links
    def get_one(self, path, model, params=None):
        body = self.get(path, params)
        return decode_resource(body["data"], model)

    def get_many(self, path, model, params=None):
        body = self.get(path, params)
        return _page_from(body, model)

    # Follows the envelope's next link so callers can walk past one page of results
    def paginate(self, path, model, params=None):
        page = self.get_many(path, model, params)
        while True:
            yield from page
            next_url = (page.links or {}).get("next")
            if not next_url:
                return
            page = _page_from(self.get_absolute(next_url), model)

    # Pagination links come back absolute, so they bypass base_url
    def get_absolute(self, url):
        try:
            response = self.session.get(url, timeout=self.timeout)
        except requests.RequestException as exception:
            raise MBTAError(f"request to {url} failed: {exception}") from exception
        if response.status_code != 200:
            raise error_for_status(
                response.status_code,
                _errors_from(response),
                response.headers.get("x-ratelimit-reset"),
            )
        return response.json()


def _page_from(body, model):
    included = {}
    for raw in body.get("included") or []:
        included_model = MODELS_BY_TYPE.get(raw.get("type"))
        # Skip types we have no model for rather than failing the whole call
        if included_model is not None:
            resource = decode_resource(raw, included_model)
            included[(raw["type"], raw["id"])] = resource
    return Page(
        data=[decode_resource(raw, model) for raw in body.get("data") or []],
        links=body.get("links"),
        included=included,
    )


def _errors_from(response):
    try:
        return response.json().get("errors", [])
    except ValueError:
        return []


# Drops unset options so callers can pass keyword defaults through untouched
def _clean_params(params):
    if not params:
        return None
    return {key: _format(value) for key, value in params.items() if value is not None}


def _format(value):
    if isinstance(value, bool):
        return "true" if value else "false"
    if isinstance(value, (list, tuple, set)):
        return ",".join(_format(item) for item in value)
    if hasattr(value, "value"):
        return str(value.value)
    if hasattr(value, "isoformat"):
        return value.isoformat()
    return str(value)
