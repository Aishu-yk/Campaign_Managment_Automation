import pytest
from pages.execution_page import ExecutionPage
from utils.config import Config


class TestLaunchCampaign:

    @pytest.fixture(autouse=True)
    def setup(self, page):
        self.page = page
        self.execution = ExecutionPage(page)

        page.goto(Config.BASE_URL)
        self.execution.open_execution_tab()

    def test_launch_first_available_campaign(self):

        buttons = self.execution.launch_buttons() #Gets all Launch buttons

        assert buttons.count() > 0, "No launch buttons found"

        launched = False

        for i in range(buttons.count()):

            button = buttons.nth(i) #Gets one Launch button from the list

            # Skip disabled buttons (cannot be clicked)
            if button.is_disabled():
                continue

            button.click()

            launched = True

            break

        assert launched, "No enabled Launch button found"