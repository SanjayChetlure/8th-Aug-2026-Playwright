import time
from playwright.sync_api import Page


def test_PageRefresh(page : Page):
    page.goto("https://www.google.com")
    time.sleep(5)
    print("Refreshing the page...")
    page.reload()
    print("Page refreshed successfully")
    time.sleep(5)

