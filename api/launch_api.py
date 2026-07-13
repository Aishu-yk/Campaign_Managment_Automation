from api.api_client import APIClient


class LaunchAPI(APIClient):

    def launch_campaign(self, campaign_id):

        return self.post(
            f"/api/campaigns/{campaign_id}/launch"
        )

    def get_campaign_status(self, campaign_id):

        return self.get(
            f"/api/campaigns/{campaign_id}"
        )