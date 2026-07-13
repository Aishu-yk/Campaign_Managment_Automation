from playwright.sync_api import expect


class Assertions:

    @staticmethod
    #Check text exactly matches
    def text(locator, value):
        expect(locator).to_have_text(value)

    @staticmethod
    #Chcek text contains the expected value
    def contains(locator, value):
        expect(locator).to_contain_text(value)

    @staticmethod
    def visible(locator):
        expect(locator).to_be_visible()

    @staticmethod
    def hidden(locator):
        expect(locator).not_to_be_visible()

    @staticmethod
    def enabled(locator):
        expect(locator).to_be_enabled()

    @staticmethod
    def disabled(locator):
        expect(locator).to_be_disabled()