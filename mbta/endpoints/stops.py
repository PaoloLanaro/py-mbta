from mbta.endpoints.base import Endpoint
from mbta.models.stop_resource import StopResource


class StopsEndpoint(Endpoint):
    path = "/stops"
    model = StopResource

    def list(
        self,
        date=None,
        direction_id=None,
        latitude=None,
        longitude=None,
        radius=None,
        id=None,
        route_type=None,
        route=None,
        service=None,
        location_type=None,
        sort=None,
        include=None,
        fields=None,
        limit=None,
        offset=None,
    ):
        return self._get_many(
            filters={
                "date": date,
                "direction_id": direction_id,
                "latitude": latitude,
                "longitude": longitude,
                "radius": radius,
                "id": id,
                "route_type": route_type,
                "route": route,
                "service": service,
                "location_type": location_type,
            },
            sort=sort,
            include=include,
            fields=fields,
            limit=limit,
            offset=offset,
        )

    def get(self, stop_id, include=None, fields=None):
        return self._get_one(stop_id, include=include, fields=fields)
