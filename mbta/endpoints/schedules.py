from mbta.endpoints.base import Endpoint
from mbta.models.schedule_resource import ScheduleResource


class SchedulesEndpoint(Endpoint):
    path = "/schedules"
    model = ScheduleResource

    # NOTE: the API rejects this call unless at least one filter is set
    def list(
        self,
        date=None,
        direction_id=None,
        route_type=None,
        min_time=None,
        max_time=None,
        route=None,
        stop=None,
        trip=None,
        stop_sequence=None,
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
                "route_type": route_type,
                "min_time": min_time,
                "max_time": max_time,
                "route": route,
                "stop": stop,
                "trip": trip,
                "stop_sequence": stop_sequence,
            },
            sort=sort,
            include=include,
            fields=fields,
            limit=limit,
            offset=offset,
        )
