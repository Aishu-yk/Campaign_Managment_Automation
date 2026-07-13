from api.api_client import APIClient


class CampaignAPI(APIClient):

    def create_campaign(self, payload):

        return self.post(
            "/api/campaigns",
            json=payload
        )

    def get_campaigns(self):

        return self.get(
            "/api/campaigns"
        )

    def get_campaign(self, campaign_id):

        return self.get(
            f"/api/campaigns/{campaign_id}"
        )