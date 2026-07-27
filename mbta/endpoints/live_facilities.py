from mbta.endpoints.base import Endpoint
from mbta.models.live_facility_resource import LiveFacilityResource


class LiveFacilitiesEndpoint(Endpoint):
    path = "/live_facilities"
    model = LiveFacilityResource

    # NOTE: id is the only supported filter and the API rejects the call without it
    def list(
        self, id=None, sort=None, include=None, fields=None, limit=None, offset=None
    ):
        return self._get_many(
            filters={"id": id},
            sort=sort,
            include=include,
            fields=fields,
            limit=limit,
            offset=offset,
        )

    def get(self, facility_id, include=None, fields=None):
        return self._get_one(facility_id, include=include, fields=fields)
