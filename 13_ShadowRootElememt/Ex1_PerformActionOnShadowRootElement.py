
import time
from playwright.sync_api import Page

def test_tc1(page:Page):
   page.goto("http://watir.com/examples/shadow_dom.html")
   time.sleep(2)

   # Enter Input
   page.locator("#shadow_host").locator("input[type='text']").fill("abcd")

   # Click on checkbox
   page.locator("#shadow_host").locator("input[type='checkbox']").check()
   time.sleep(50)
