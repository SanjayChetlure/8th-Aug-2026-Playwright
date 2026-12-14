import time
from playwright.sync_api import Page


def test_goBack(page : Page):
    page.goto("https://www.google.com")
    time.sleep(5)
    page.goto("https://www.facebook.com")
    time.sleep(3)
    page.go_back()
    time.sleep(3)
    page.go_forward()
    time.sleep(5)

