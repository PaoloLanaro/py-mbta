from datetime import datetime, timezone

from dotenv import load_dotenv

from mbta import MBTAClient

load_dotenv()

ROUTE = "Red"
ORIGIN = "place-davis"
DESTINATION = "place-sstat"

# MBTAClient reads MBTA_API_KEY from the environment when no key is passed
client = MBTAClient()

route = client.routes.get(ROUTE)
origin = client.stops.get(ORIGIN)
destination = client.stops.get(DESTINATION)

# Find which direction actually heads toward South Station instead of hardcoding 0 or 1
direction = next(
    (
        index
        for index, name in enumerate(route.attributes.direction_names)
        if name == "South"
    ),
    0,
)
print(
    f"{route.attributes.long_name}: {origin.attributes.name} -> "
    f"{destination.attributes.name} "
    f"({route.attributes.direction_names[direction]}bound toward "
    f"{route.attributes.direction_destinations[direction]})\n"
)

# Sorting by departure_time puts the train you would actually catch first
departures = client.predictions.list(
    stop=ORIGIN,
    route=ROUTE,
    direction_id=direction,
    include="trip",
    sort="departure_time",
)

# A cancelled prediction carries no times, so it is not a train you can board
boardable = [
    prediction
    for prediction in departures
    if prediction.attributes.departure_time is not None
]

if not boardable:
    print(f"No {ROUTE} departures predicted at {origin.attributes.name} right now.")
    alerts = client.alerts.list(stop=ORIGIN, route=ROUTE)
    for alert in alerts:
        print(f"  alert: {alert.attributes.service_effect}")
        print(f"         {alert.attributes.header}")
    if not alerts:
        print("  No alerts either, so service may just be done for the day.")
    raise SystemExit(0)

prediction = boardable[0]
trip = departures.resolve(prediction.relationships.trip)
departure = prediction.attributes.departure_time
minutes_away = (departure - datetime.now(timezone.utc)).total_seconds() / 60

print(f"Next train departs {departure:%-I:%M %p} ({minutes_away:.0f} min from now)")
if trip is not None:
    print(f"  toward {trip.attributes.headsign} (trip {trip.id})")

# A prediction filtered by origin cannot tell you the arrival at a later stop,
# so ask again for the same trip at the destination
arrivals = client.predictions.list(trip=trip.id, stop=DESTINATION)
stop_at_destination = next(iter(arrivals), None)
arrival = getattr(stop_at_destination, "attributes", None) and (
    stop_at_destination.attributes.arrival_time
)
source = "predicted"

if arrival is None:
    # Predictions thin out further along a trip, so fall back to the timetable
    scheduled = client.schedules.list(trip=trip.id, stop=DESTINATION)
    stop_at_destination = next(iter(scheduled), stop_at_destination)
    arrival = next(
        (s.attributes.arrival_time for s in scheduled if s.attributes.arrival_time),
        None,
    )
    source = "scheduled"

# stop_sequence rises along a trip, so a lower one means the train already went by
origin_sequence = prediction.attributes.stop_sequence
destination_sequence = getattr(
    getattr(stop_at_destination, "attributes", None), "stop_sequence", None
)
if (
    origin_sequence is not None
    and destination_sequence is not None
    and destination_sequence <= origin_sequence
):
    print(
        f"\n{destination.attributes.name} comes before {origin.attributes.name} "
        f"on this trip, so it is not reachable in this direction."
    )
elif arrival is None:
    print(f"\nNo arrival time available for {destination.attributes.name} on this trip.")
else:
    ride = (arrival - departure).total_seconds() / 60
    print(
        f"\nArrives {destination.attributes.name} {arrival:%-I:%M %p} "
        f"({source}, {ride:.0f} min ride)"
    )
