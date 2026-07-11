import requests
from requests.exceptions import RequestException


class Transport:
    def __init__(self, api_key, base_url):
        self.custom_header = {"x-api-key": api_key}
        self.base_url = base_url

    # def get(self, params=None):
    #     try:
    #         response = requests.get(self.base_url + params)
    #
    #         if response.status_code == 200:
    #             data = response.json()
    #             return data
    #         else:
    #             print(f"Error: {response.status_code}")
    #             return None
    #     except RequestException as e:
    #         print(f"Error: {e}")
    #         return None
