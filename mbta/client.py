from mbta.transport import Transport
from mbta.resources.alert import AlertResource

MBTA_API_URL = "https://api-v3.mbta.com/"


class MBTAClient:
    def __init__(self, api_key):
        assert api_key is not None
        self.api_key = api_key
        transport = Transport(api_key, MBTA_API_URL)

        self.alert = AlertResource(transport)
