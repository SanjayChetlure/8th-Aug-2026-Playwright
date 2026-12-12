import time
from playwright.sync_api import Page


def test_getCurrentURL(page : Page):
    page.goto("https://www.google.com")
    currentURL=page.url
    print("Current URL of the page is: ",currentURL)
    time.sleep(5)