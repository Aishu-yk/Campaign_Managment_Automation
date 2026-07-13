import pytest

from api.campaign_api import CampaignAPI
from api.audience_api import AudienceAPI
from api.launch_api import LaunchAPI
from api.reset_api import ResetAPI

from utils.helpers import Helpers


class TestCampaignAPI:

    @pytest.fixture(autouse=True)
    def setup(self):

        self.campaign_api = CampaignAPI()
        self.audience_api = AudienceAPI()
        self.launch_api = LaunchAPI()
        self.reset_api = ResetAPI()

        self.payloads = Helpers.load_json(
            "test_data/api_payloads.json"
        )

    def test_create_campaign_api(self):

        response = self.campaign_api.create_campaign(
            self.payloads["create_campaign"]
        )

        assert response.status_code == 201

        body = response.json()

        assert body["name"] == self.payloads["create_campaign"]["name"]
        assert body["channel"] == self.payloads["create_campaign"]["channel"]

    def test_get_campaigns_api(self):

        response = self.campaign_api.get_campaigns()

        assert response.status_code == 200

        body = response.json()

        assert "data" in body
        assert len(body["data"]) > 0

    def test_estimate_audience_api(self):

        response = self.audience_api.estimate_audience(
            self.payloads["estimate_audience"]
        )

        assert response.status_code == 200

        body = response.json()

        assert body["estimatedAudience"] > 0

    def test_launch_campaign_api(self):

        campaign_id = self.payloads["launch_campaign"]["campaignId"]

        response = self.launch_api.launch_campaign(
            campaign_id
        )

        assert response.status_code == 200

        response = self.launch_api.get_campaign_status(
            campaign_id
        )

        assert response.status_code == 200

        body = response.json()

        assert body["status"] in [
            "Queued",
            "Sent"
        ]

    def test_reset_workspace_api(self):

        response = self.reset_api.reset_workspace()

        assert response.status_code == 200