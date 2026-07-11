import requests


class LineResource:
    def __init__(self, transport):
        self.transport = transport

    def get(self, line_id=None):
        path = f"/lines{line_id}" if line_id else "/lines"
        request = requests.get(
            self.transport.base_url + path, headers=self.transport.custom_header
        )
        if request.status_code != 200:
            raise InterruptedError("PLACEHOLDER ERROR")
        return request
