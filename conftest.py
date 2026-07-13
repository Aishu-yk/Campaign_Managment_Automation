import pytest
from playwright.sync_api import sync_playwright
from utils.config import config


@pytest.fixture(scope="function")
def page():

    with sync_playwright() as p:

        browser = p.chromium.launch(
            headless=config.HEADLESS
        )
        #create a new tab in the browser
        page = browser.new_page()

        page.goto(config.BASE_URL)
        #sets the browser window size
        page.set_viewport_size(
            {
                "width": 1440,
                "height": 900
            }
        )
        #temporarily pauses the fixture and gives the page object to the test
        yield page 

        browser.close()