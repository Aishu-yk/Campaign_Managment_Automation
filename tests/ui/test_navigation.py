import pytest
from utils.config import Config


class TestNavigation:

    @pytest.fixture(autouse=True)
    def setup(self, page):
        self.page = page
        page.goto(Config.BASE_URL)

    def test_navigation_between_tabs(self):

        # Analytics
        self.page.get_by_test_id("tab-analytics").click()
        assert self.page.get_by_test_id("panel-analytics").is_visible()

        # Execution
        self.page.get_by_test_id("tab-execution").click()
        assert self.page.get_by_test_id("panel-execution").is_visible()

        # API
        self.page.get_by_test_id("tab-api").click()
        assert self.page.get_by_test_id("panel-api").is_visible()

        # Assignment
        self.page.get_by_test_id("tab-assignment").click()
        assert self.page.get_by_test_id("panel-assignment").is_visible()