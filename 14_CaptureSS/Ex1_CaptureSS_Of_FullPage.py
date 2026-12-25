
import time
from playwright.sync_api import Page


def test_tc1(page:Page):

   page.goto("https://testautomationpractice.blogspot.com/")

   # Capture complete webpage screenshot
   page.screenshot(path=".\\Screenshots\\Sample1.png", full_page=True)
   time.sleep(5)
