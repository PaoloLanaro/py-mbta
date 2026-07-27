class Endpoint:
    # Set by each subclass: the URL segment, the model, and its JSON-API type string
    path = None
    model = None

    def __init__(self, transport):
        self.transport = transport

    # Shared by every endpoint since sort/include/fields/page are spec-wide options
    def _params(self, filters=None, sort=None, include=None, fields=None, limit=None, offset=None):
        params = {}
        for name, value in (filters or {}).items():
            if value is not None:
                params[f"filter[{name}]"] = value
        params["sort"] = sort
        params["include"] = include
        params["page[limit]"] = limit
        params["page[offset]"] = offset
        for resource_type, names in (fields or {}).items():
            params[f"fields[{resource_type}]"] = names
        return params

    def _get_many(self, **kwargs):
        return self.transport.get_many(self.path, self.model, self._params(**kwargs))

    def _get_one(self, resource_id, **kwargs):
        return self.transport.get_one(
            f"{self.path}/{resource_id}", self.model, self._params(**kwargs)
        )

    def _paginate(self, **kwargs):
        return self.transport.paginate(self.path, self.model, self._params(**kwargs))
