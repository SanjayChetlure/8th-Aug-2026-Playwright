import time
from playwright.sync_api import Page

def test_openBrowser(page : Page):
    page.goto("https://www.google.com")
    print("Google application is opened successfully")
    time.sleep(10)                           # Wait for 5 seconds to observe the page
