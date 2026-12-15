import time

from playwright.sync_api import Page,expect

def test_getByTitle(page : Page):
    page.goto("https://testautomationpractice.blogspot.com/p/playwrightpractice.html")
    page.wait_for_timeout(2000)

    #Enter name
    page.get_by_label("email").fill("abc")

    page.wait_for_timeout(9000)
    page.close()
