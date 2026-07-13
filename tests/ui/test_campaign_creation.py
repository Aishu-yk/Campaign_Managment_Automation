import pytest

from pages.execution_page import ExecutionPage
from utils.config import Config
from utils.random_data import RandomData
from utils.date_helper import DateHelper


class TestCampaignCreation:

    @pytest.fixture(autouse=True)
    def setup(self, page):
        self.page = page
        self.execution = ExecutionPage(page)

        page.goto(Config.BASE_URL)
        self.execution.open_execution_tab()

    def test_create_send_now_campaign(self):

        self.execution.enter_campaign_name(
            RandomData.random_campaign_name()
        )

        self.execution.select_channel("Email")

        self.execution.select_audience("Trial users")

        self.execution.select_send_mode("Send now")

        self.execution.enter_message(
            RandomData.random_message()
        )

        self.execution.estimate_reach()

        self.execution.create_campaign()
        #Checks whether at least one campaign card exists
        assert self.execution.campaign_cards().count() > 0
        
    def test_create_scheduled_campaign(self):

        self.execution.enter_campaign_name(
            RandomData.random_campaign_name()
        )

        self.execution.select_channel("Email")

        self.execution.select_audience("Trial users")

        self.execution.select_send_mode("Schedule")

        self.execution.enter_schedule(
            DateHelper.datetime_for_input()
        )

        self.execution.enter_message(
            RandomData.random_message()
        )

        self.execution.create_campaign()
        #Checks that there is no form validation error
        assert self.execution.form_error().text_content() in ("", None)