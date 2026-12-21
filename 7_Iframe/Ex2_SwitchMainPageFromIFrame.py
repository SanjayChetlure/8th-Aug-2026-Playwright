import time

from playwright.sync_api import Page, expect


def test_switchToNestedFrame(page:Page):
    page.goto("https://www.w3schools.com/js/tryit.asp?filename=tryjs_myfirst")

    # Locate frame address/ switch to frame
    framePage = page.frame_locator("//iframe[@id='iframeResult']")

    # perform action on frame elements
    framePage.locator("//button[contains(text(),'Click me')]").click()
    time.sleep(3)

    # #perform action on main page elements
    page.locator("#menuButton").click()
    time.sleep(8)




