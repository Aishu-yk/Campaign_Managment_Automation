from pages.base_page import BasePage


class ApiPage(BasePage):

    def open_api_tab(self):
        self.page.get_by_role("tab", name="API").click()

    def is_loaded(self):
        return self.page.locator("body").is_visible()