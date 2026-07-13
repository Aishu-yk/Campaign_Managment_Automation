from pages.execution_page import ExecutionPage


class TestHomePage:

    def test_homepage_loads(self, page):

        execution = ExecutionPage(page)

        assert "Campaign Management" in page.title()