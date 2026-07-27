from mbta.endpoints.base import Endpoint
from mbta.models.line_resource import LineResource


class LinesEndpoint(Endpoint):
    path = "/lines"
    model = LineResource

    def list(
        self, id=None, sort=None, include=None, fields=None, limit=None, offset=None
    ):
        return self._get_many(
            filters={"id": id},
            sort=sort,
            include=include,
            fields=fields,
            limit=limit,
            offset=offset,
        )

    def get(self, line_id, include=None, fields=None):
        return self._get_one(line_id, include=include, fields=fields)
