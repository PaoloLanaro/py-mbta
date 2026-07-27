from dotenv import load_dotenv

from mbta import MBTAClient

load_dotenv()

# Reads MBTA_API_KEY from the environment, or goes keyless at 20 requests a minute
client = MBTAClient()

alerts = client.alerts.list(route="Red", limit=5)

print(f"{len(alerts)} alerts on the Red Line\n")
for alert in alerts:
    attributes = alert.attributes
    print(f"{attributes.effect.name} ({attributes.severity}) {attributes.service_effect}")
    print(f"  cause:     {attributes.cause.name}")
    print(f"  lifecycle: {attributes.lifecycle}")
    print(f"  updated:   {attributes.updated_at:%Y-%m-%d %H:%M}")
    for period in attributes.active_period[:1]:
        print(f"  active:    {period.start:%Y-%m-%d %H:%M} to {period.end or 'unknown'}")
    print()
