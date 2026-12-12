import time
from playwright.sync_api import Page


def test_openApp1_Google(page : Page):
    page.goto("https://www.google.com")
    print("Google application is opened successfully")
    time.sleep(10)