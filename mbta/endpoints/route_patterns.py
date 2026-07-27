from mbta.endpoints.base import Endpoint
from mbta.models.route_pattern_resource import RoutePatternResource


class RoutePatternsEndpoint(Endpoint):
    path = "/route_patterns"
    model = RoutePatternResource

    def list(
        self,
        id=None,
        route=None,
        direction_id=None,
        stop=None,
        canonical=None,
        date=None,
        sort=None,
        include=None,
        fields=None,
        limit=None,
        offset=None,
    ):
        return self._get_many(
            filters={
                "id": id,
                "route": route,
                "direction_id": direction_id,
                "stop": stop,
                "canonical": canonical,
                "date": date,
            },
            sort=sort,
            include=include,
            fields=fields,
            limit=limit,
            offset=offset,
        )

    def get(self, route_pattern_id, include=None, fields=None):
        return self._get_one(route_pattern_id, include=include, fields=fields)
