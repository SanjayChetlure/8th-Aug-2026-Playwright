import time

from playwright.sync_api import Page


def test_switchToFrame(page:Page):
   page.goto("https://www.w3schools.com/js/tryit.asp?filename=tryjs_myfirst")

   # Locate frame address/ switch to frame
   framePage = page.frame_locator("//iframe[@id='iframeResult']")

   # click on frame element- click me to display date & time button
   framePage.locator("//button[contains(text(),'Click me')]").click()
   time.sleep(8)
