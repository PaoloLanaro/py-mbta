from mbta.endpoints.base import Endpoint
from mbta.models.route_resource import RouteResource


class RoutesEndpoint(Endpoint):
    path = "/routes"
    model = RouteResource

    def list(
        self,
        stop=None,
        type=None,
        direction_id=None,
        date=None,
        id=None,
        listed_route=None,
        sort=None,
        include=None,
        fields=None,
        limit=None,
        offset=None,
    ):
        return self._get_many(
            filters={
                "stop": stop,
                "type": type,
                "direction_id": direction_id,
                "date": date,
                "id": id,
                "listed_route": listed_route,
            },
            sort=sort,
            include=include,
            fields=fields,
            limit=limit,
            offset=offset,
        )

    def get(self, route_id, include=None, fields=None):
        return self._get_one(route_id, include=include, fields=fields)
