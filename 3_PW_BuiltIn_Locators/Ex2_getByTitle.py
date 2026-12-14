import time

from playwright.sync_api import Page,expect

def test_getByTitle(page : Page):
    page.goto("https://testautomationpractice.blogspot.com/p/playwrightpractice.html#")
    time.sleep(5)

    ele=page.get_by_title("Home page link")
    expect(ele).to_have_text("Home")

    el2=page.get_by_title("HyperText Markup Language")
    expect(el2).to_have_text("HTML")

    page.close()
