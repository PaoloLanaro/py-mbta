from mbta.endpoints.base import Endpoint
from mbta.models.vehicle_resource import VehicleResource


class VehiclesEndpoint(Endpoint):
    path = "/vehicles"
    model = VehicleResource

    def list(
        self,
        id=None,
        trip=None,
        label=None,
        route=None,
        direction_id=None,
        route_type=None,
        revenue=None,
        sort=None,
        include=None,
        fields=None,
        limit=None,
        offset=None,
    ):
        return self._get_many(
            filters={
                "id": id,
                "trip": trip,
                "label": label,
                "route": route,
                "direction_id": direction_id,
                "route_type": route_type,
                "revenue": revenue,
            },
            sort=sort,
            include=include,
            fields=fields,
            limit=limit,
            offset=offset,
        )

    def get(self, vehicle_id, include=None, fields=None):
        return self._get_one(vehicle_id, include=include, fields=fields)
