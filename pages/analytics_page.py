from pages.base_page import BasePage


class AnalyticsPage(BasePage):

    def open_analytics_tab(self):
        self.page.get_by_role("tab", name="Analytics").click()

    def total_campaigns(self):
        return self.page.locator("text=Total").locator("..")

    def draft_campaigns(self):
        return self.page.locator("text=Draft").locator("..")

    def scheduled_campaigns(self):
        return self.page.locator("text=Scheduled").locator("..")

    def sent_campaigns(self):
        return self.page.locator("text=Sent").locator("..")

    def launch_readiness_card(self):
        return self.page.locator("text=Launch Readiness")

    def audience_coverage_card(self):
        return self.page.locator("text=Audience Coverage")

    def operating_rhythm_card(self):
        return self.page.locator("text=Operating Rhythm")