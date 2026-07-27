from mbta.endpoints.base import Endpoint
from mbta.models.prediction_resource import PredictionResource


class PredictionsEndpoint(Endpoint):
    path = "/predictions"
    model = PredictionResource

    # NOTE: the API rejects this call unless at least one filter is set
    def list(
        self,
        latitude=None,
        longitude=None,
        radius=None,
        direction_id=None,
        route_type=None,
        stop=None,
        route=None,
        trip=None,
        revenue=None,
        route_pattern=None,
        sort=None,
        include=None,
        fields=None,
        limit=None,
        offset=None,
    ):
        return self._get_many(
            filters={
                "latitude": latitude,
                "longitude": longitude,
                "radius": radius,
                "direction_id": direction_id,
                "route_type": route_type,
                "stop": stop,
                "route": route,
                "trip": trip,
                "revenue": revenue,
                "route_pattern": route_pattern,
            },
            sort=sort,
            include=include,
            fields=fields,
            limit=limit,
            offset=offset,
        )
