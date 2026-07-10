from mbta.transport import Transport


class AlertResource:
    def __init__(self, transport):
        self.transport = transport

    def list(self, **filters):
        pass

    def get(self, route_id):
        self.transport
