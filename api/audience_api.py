from api.api_client import APIClient


class AudienceAPI(APIClient):

    def estimate_audience(self, payload):

        return self.post(
            "/api/audiences/estimate",
            json=payload
        )