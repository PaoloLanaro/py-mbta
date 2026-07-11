import requests


class AlertResource:
    def __init__(self, transport):
        self.transport = transport

    def get(self, alert_id=None):
        path = f"/alerts{alert_id}" if alert_id else "/alerts"
        request = requests.get(
            self.transport.base_url + path, headers=self.transport.custom_header
        )
        if request.status_code != 200:
            raise InterruptedError("PLACEHOLDER ERROR")
        return request
