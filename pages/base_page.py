from playwright.sync_api import Page


class BasePage:

    def __init__(self, page: Page):
        self.page = page

    # ---------- Navigation ----------

    def open(self, url):
        self.page.goto(url)

    def refresh(self):
        self.page.reload()

    def back(self):
        self.page.go_back()

    # ---------- Locators ----------

    def locator(self, testid):
        return self.page.get_by_test_id(testid)

    # ---------- Actions ----------

    def click(self, testid):
        self.locator(testid).click()

    def fill(self, testid, value):
        self.locator(testid).fill(value)

    def type(self, testid, value):
        self.locator(testid).type(value)

    def select_option(self, testid, **kwargs):
        self.locator(testid).select_option(**kwargs)

    # ---------- Get Values ----------

    def text(self, testid):
        return self.locator(testid).inner_text()

    def value(self, testid):
        return self.locator(testid).input_value()

    def count(self, testid):
        return self.page.get_by_test_id(testid).count()

    # ---------- States ----------

    def is_visible(self, testid):
        return self.locator(testid).is_visible()

    def is_enabled(self, testid):
        return self.locator(testid).is_enabled()

    # ---------- Wait ----------

    def wait(self, milliseconds=1000):
        self.page.wait_for_timeout(milliseconds)

    # ---------- Screenshot ----------

    def screenshot(self, path):
        self.page.screenshot(path=path, full_page=True)