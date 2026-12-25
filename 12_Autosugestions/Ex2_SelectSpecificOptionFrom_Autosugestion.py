import time
from playwright.sync_api import Page

def test_tc1(page:Page):
   page.goto("https://www.google.com/")

   # Enter mobile
   page.locator("//textarea[@class='gLFyf']").fill("redmi")
   time.sleep(2)

   allOptionAddressInListObj = page.locator("(//ul[@class='G43f7e'])[1]/li").all()
   expText = "redmi note 17"

   for eachOptionAddress in allOptionAddressInListObj:
       actText = eachOptionAddress.inner_text()
       if actText == expText:
           eachOptionAddress.click()
           break

   time.sleep(50)
