from mbta.endpoints.base import Endpoint
from mbta.models.shape_resource import ShapeResource


class ShapesEndpoint(Endpoint):
    path = "/shapes"
    model = ShapeResource

    # NOTE: filter[route] is required here, and shapes take no include
    def list(self, route=None, sort=None, fields=None, limit=None, offset=None):
        return self._get_many(
            filters={"route": route},
            sort=sort,
            fields=fields,
            limit=limit,
            offset=offset,
        )

    def get(self, shape_id, fields=None):
        return self._get_one(shape_id, fields=fields)
