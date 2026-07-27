from mbta.models.alert_resource import AlertResource
from mbta.models.facility_resource import FacilityResource
from mbta.models.line_resource import LineResource
from mbta.models.live_facility_resource import LiveFacilityResource
from mbta.models.prediction_resource import PredictionResource
from mbta.models.route_pattern_resource import RoutePatternResource
from mbta.models.route_resource import RouteResource
from mbta.models.schedule_resource import ScheduleResource
from mbta.models.service_resource import ServiceResource
from mbta.models.shape_resource import ShapeResource
from mbta.models.stop_resource import StopResource
from mbta.models.trip_resource import TripResource
from mbta.models.vehicle_resource import VehicleResource

# Maps the JSON-API type string on the wire to its model, used to decode `included`
MODELS_BY_TYPE = {
    "alert": AlertResource,
    "facility": FacilityResource,
    "line": LineResource,
    "live_facility": LiveFacilityResource,
    "prediction": PredictionResource,
    "route": RouteResource,
    "route_pattern": RoutePatternResource,
    "schedule": ScheduleResource,
    "service": ServiceResource,
    "shape": ShapeResource,
    "stop": StopResource,
    "trip": TripResource,
    "vehicle": VehicleResource,
}
