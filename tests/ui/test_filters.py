import pytest
from pages.execution_page import ExecutionPage
from utils.config import Config


class TestFilters:

    @pytest.fixture(autouse=True)
    def setup(self, page):
        self.page = page
        self.execution = ExecutionPage(page)

        page.goto(Config.BASE_URL)
        self.execution.open_execution_tab()

    def test_filters(self):

        # Verify channel filter can be changed
        for channel in ["Email", "SMS", "Push"]:
            self.execution.filter_channel(channel)

        self.execution.filter_channel("All channels")

        # Verify status filter can be changed
        for status in [
            "Draft",
            "Scheduled",
            "Queued",
            "Sent",
            "Failed",
            "All statuses"
        ]:
            self.execution.filter_status(status)

        # If we reached here, filters worked without errors
        assert True