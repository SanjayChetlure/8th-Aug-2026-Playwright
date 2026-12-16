import time

from playwright.sync_api import Page

def test_xpath(page: Page):
    page.goto("https://testautomationpractice.blogspot.com/")
    time.sleep(2)

    #Enter Name
    page.locator("//input[@id='name']").fill("abc")
    time.sleep(2)

    # Enter Name
    page.locator("//input[@id='email']").fill("abc123@gmail.com")
    time.sleep(2)

    # Enter Name
    page.locator("//input[@id='phone']").fill("123456789")
    time.sleep(2)