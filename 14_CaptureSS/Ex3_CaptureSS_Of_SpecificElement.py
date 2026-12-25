

import time
from playwright.sync_api import Page

def test_tc1(page:Page):
   page.goto("https://testautomationpractice.blogspot.com/")

   # Capture screenshot of a specific element
   startEle = page.locator("//button[text()='START']")

   startEle.screenshot(path=".\\Screenshots\\Sample4.png")
   time.sleep(5)


