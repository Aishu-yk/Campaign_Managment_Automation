from api.api_client import APIClient


class ResetAPI(APIClient):

    def reset_workspace(self):

        return self.post(
            "/api/test-controls/reset"
        )