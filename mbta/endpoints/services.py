from mbta.endpoints.base import Endpoint
from mbta.models.service_resource import ServiceResource


class ServicesEndpoint(Endpoint):
    path = "/services"
    model = ServiceResource

    # NOTE: services take no include, they are not linked from the envelope
    def list(
        self, id=None, route=None, sort=None, fields=None, limit=None, offset=None
    ):
        return self._get_many(
            filters={"id": id, "route": route},
            sort=sort,
            fields=fields,
            limit=limit,
            offset=offset,
        )

    def get(self, service_id, fields=None):
        return self._get_one(service_id, fields=fields)
