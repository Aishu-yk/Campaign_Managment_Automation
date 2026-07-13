from playwright.sync_api import expect


class Waits:
    
    @staticmethod
    # Waits until the element is visible
    def visible(locator):
        expect(locator).to_be_visible()

    @staticmethod
    # Waits until the element is hidden
    def hidden(locator):
        expect(locator).not_to_be_visible()

    @staticmethod
    # Waits until the element is enabled
    def enabled(locator):
        expect(locator).to_be_enabled()

    @staticmethod
    # Waits until the element is disabled
    def disabled(locator):
        expect(locator).to_be_disabled()