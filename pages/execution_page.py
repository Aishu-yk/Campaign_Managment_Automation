from playwright.sync_api import Page


class ExecutionPage:

    def __init__(self, page: Page):
        self.page = page

    # -----------------------------
    # Navigation
    # -----------------------------

    def open_execution_tab(self):
        self.page.get_by_test_id("tab-execution").click()

        self.page.wait_for_selector(
        "[data-testid='campaign-list']",
        timeout=10000
        )

        self.page.wait_for_timeout(1000)
    
    def open_analytics_tab(self):
        self.page.get_by_test_id("tab-analytics").click()


    def open_api_tab(self):
        self.page.get_by_test_id("tab-api").click()


    def open_assignment_tab(self):
        self.page.get_by_test_id("tab-assignment").click()

    # -----------------------------
    # Campaign Form
    # -----------------------------
    
    def enter_campaign_name(self, campaign_name):
        self.page.get_by_test_id(
            "campaign-name-input"
        ).fill(campaign_name)

    def select_channel(self, channel):

        self.page.get_by_test_id(
            "channel-select"
        ).select_option(label=channel)

    def select_audience(self, audience):

        self.page.get_by_test_id(
            "audience-select"
        ).select_option(label=audience)

    def select_send_mode(self, mode):

        self.page.get_by_test_id(
            "send-mode-select"
        ).select_option(label=mode)

    def enter_schedule(self, schedule):

        self.page.get_by_test_id(
            "schedule-input"
        ).fill(schedule)

    def enter_message(self, message):

        self.page.get_by_test_id(
            "message-input"
        ).fill(message)

    def estimate_reach(self):

        self.page.get_by_test_id(
            "estimate-button"
        ).click()

    def create_campaign(self):
        self.page.get_by_test_id("create-campaign-button").click()

    # -----------------------------
    # Filters
    # -----------------------------

    def filter_status(self, status):
        self.page.get_by_test_id("status-filter").select_option(label=status)
        self.page.wait_for_timeout(1000)

    def filter_channel(self, channel):
        self.page.get_by_test_id("channel-filter").select_option(label=channel)
        self.page.wait_for_timeout(1000)

    # -----------------------------
    # Campaign List
    # -----------------------------

    def campaign_cards(self):
        self.page.wait_for_selector(
        "[data-testid='campaign-card']",
        timeout=10000
        ) #Wait for a maximum of 10 seconds

        return self.page.locator(
        "[data-testid='campaign-card']"
        )

    def campaign_names(self):

        return self.page.get_by_test_id(
            "campaign-name"
        )

    def launch_buttons(self):
        self.page.wait_for_selector(
        "[data-testid='launch-campaign-button']",
        timeout=10000
        )

        return self.page.locator(
        "[data-testid='launch-campaign-button']"
        )
    #to launch the first campaign in the list
    def launch_first_campaign(self):

        buttons = self.launch_buttons()

        if buttons.count() > 0:
            buttons.first.click()

    # -----------------------------
    # Validation
    # -----------------------------
    #check whether the error message is displayed
    def form_error(self):

        return self.page.get_by_test_id(
            "form-error"
        )
    #to chcek the estimated reach text is displayed
    def estimate_text(self):

        return self.page.get_by_test_id(
            "audience-estimate"
        )