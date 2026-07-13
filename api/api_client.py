import requests
from utils.config import Config


class APIClient:

    def __init__(self):
        self.base_url = Config.BASE_URL
        self.timeout = Config.TIMEOUT

    def get(self, endpoint, params=None):

        url = f"{self.base_url}{endpoint}"

        return requests.get(
            url,
            params=params,
            timeout=self.timeout
        )

    def post(self, endpoint, data=None, json=None):

        url = f"{self.base_url}{endpoint}"

        return requests.post(
            url,
            data=data,
            json=json,
            timeout=self.timeout
        )