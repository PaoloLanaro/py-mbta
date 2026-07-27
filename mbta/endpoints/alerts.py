from mbta.endpoints.base import Endpoint
from mbta.models.alert_resource import AlertResource


class AlertsEndpoint(Endpoint):
    path = "/alerts"
    model = AlertResource

    def list(
        self,
        activity=None,
        route_type=None,
        direction_id=None,
        route=None,
        stop=None,
        trip=None,
        facility=None,
        id=None,
        banner=None,
        datetime=None,
        lifecycle=None,
        severity=None,
        sort=None,
        include=None,
        fields=None,
        limit=None,
        offset=None,
    ):
        return self._get_many(
            filters={
                "activity": activity,
                "route_type": route_type,
                "direction_id": direction_id,
                "route": route,
                "stop": stop,
                "trip": trip,
                "facility": facility,
                "id": id,
                "banner": banner,
                "datetime": datetime,
                "lifecycle": lifecycle,
                "severity": severity,
            },
            sort=sort,
            include=include,
            fields=fields,
            limit=limit,
            offset=offset,
        )

    def get(self, alert_id, include=None, fields=None):
        return self._get_one(alert_id, include=include, fields=fields)
