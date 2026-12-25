
import time
from playwright.sync_api import Page


def test_tc1(page:Page):

   page.goto("https://testautomationpractice.blogspot.com/")

   # Capture complete webpage screenshot
   page.screenshot(path=".\\Screenshots\\Sample2.png")   #by default , full_page=False
   page.screenshot(path=".\\Screenshots\\Sample3.png", full_page=False)
   time.sleep(5)
