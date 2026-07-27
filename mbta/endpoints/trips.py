from mbta.endpoints.base import Endpoint
from mbta.models.trip_resource import TripResource


class TripsEndpoint(Endpoint):
    path = "/trips"
    model = TripResource

    def list(
        self,
        date=None,
        direction_id=None,
        route=None,
        revenue=None,
        route_pattern=None,
        id=None,
        name=None,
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
                "route": route,
                "revenue": revenue,
                "route_pattern": route_pattern,
                "id": id,
                "name": name,
            },
            sort=sort,
            include=include,
            fields=fields,
            limit=limit,
            offset=offset,
        )

    def get(self, trip_id, include=None, fields=None):
        return self._get_one(trip_id, include=include, fields=fields)
