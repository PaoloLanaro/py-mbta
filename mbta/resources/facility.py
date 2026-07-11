import requests


class FacilityResource:
    def __init__(self, transport):
        self.transport = transport

    def get(self, facility_id=None):
        path = f"/facilities{facility_id}" if facility_id else "/facilities"
        request = requests.get(
            self.transport.base_url + path, headers=self.transport.custom_header
        )
        if request.status_code != 200:
            raise InterruptedError("PLACEHOLDER ERROR")
        return request
