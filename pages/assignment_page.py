from pages.base_page import BasePage


class AssignmentPage(BasePage):

    def open_assignment_tab(self):
        self.page.get_by_role("tab", name="Assignment").click()

    def is_loaded(self):
        return self.page.locator("body").is_visible()