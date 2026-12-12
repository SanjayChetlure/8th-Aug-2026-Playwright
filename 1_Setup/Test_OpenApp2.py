import time
from playwright.sync_api import Page

def test_openApp1_Google(page : Page):
    page.goto("https://www.google.com")
    print("Google application is opened successfully")
    time.sleep(10)                           # Wait for 5 seconds to observe the page


def test_openOpenApp2_facebook(page : Page):
    page.goto("https://www.facebook.com")
    print("Google application is opened successfully")
    time.sleep(10)                           # Wait for 5 seconds to observe the page


def test_openOpenApp3_instagram(page : Page):
    page.goto("https://www.instagram.com")
    print("Google application is opened successfully")
    time.sleep(10)                           # Wait for 5 seconds to observe the page
