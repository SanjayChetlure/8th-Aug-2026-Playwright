import time

from playwright.sync_api import Page,expect

def test_getByTitle(page : Page):
    page.goto("https://testautomationpractice.blogspot.com/p/playwrightpractice.html")
    page.wait_for_timeout(2000)

    name=page.get_by_test_id("profile-name")
    expect(name).to_have_text("John Doe")

    email=page.get_by_test_id("profile-email")
    expect(email).to_have_text("john.doe@example.com")

    page.wait_for_timeout(5000)
    page.close()
