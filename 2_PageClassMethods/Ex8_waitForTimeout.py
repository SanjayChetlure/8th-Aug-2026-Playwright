import time
from playwright.sync_api import Page


def test_WaitFroTimeout(page : Page):
    page.goto("https://www.google.com")
    page.wait_for_timeout(3000)
    page.goto("https://www.facebook.com")
    page.wait_for_timeout(5000)

