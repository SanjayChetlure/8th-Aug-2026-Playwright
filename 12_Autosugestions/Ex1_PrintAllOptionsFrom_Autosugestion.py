
import time
from playwright.sync_api import Page

def test_tc1(page:Page):
   page.goto("https://www.google.com/")

   # Enter mobile
   page.locator("//textarea[@class='gLFyf']").fill("redmi")
   time.sleep(2)

   allOptionAddressInList = page.locator("(//ul[@class='G43f7e'])[1]/li").all()

   for eachOptionAddress in allOptionAddressInList:
       textValue = eachOptionAddress.inner_text()
       print(textValue)

   time.sleep(10)
