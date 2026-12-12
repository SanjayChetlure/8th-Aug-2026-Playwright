import time
from playwright.sync_api import Page


def test_getTitle(page : Page):
    page.goto("https://www.google.com")
    title=page.title()
    print("Title of the app: ",title)
    time.sleep(5)