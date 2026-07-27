from mbta.endpoints.base import Endpoint
from mbta.models.facility_resource import FacilityResource


class FacilitiesEndpoint(Endpoint):
    path = "/facilities"
    model = FacilityResource

    def list(
        self,
        stop=None,
        type=None,
        sort=None,
        include=None,
        fields=None,
        limit=None,
        offset=None,
    ):
        return self._get_many(
            filters={"stop": stop, "type": type},
            sort=sort,
            include=include,
            fields=fields,
            limit=limit,
            offset=offset,
        )

    def get(self, facility_id, include=None, fields=None):
        return self._get_one(facility_id, include=include, fields=fields)
