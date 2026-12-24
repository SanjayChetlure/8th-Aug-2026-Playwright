import time
from playwright.sync_api import Page

def test_tc1(page:Page):
   page.goto("https://testautomationpractice.blogspot.com/")

   allCheckboxes = page.locator("//input[@class='form-check-input' and @type='checkbox']")
   allCheckboxesInListObj=allCheckboxes.all()

   # for checkbox in allCheckboxesInListObj:
   #         checkbox.check()
   #         time.sleep(1)

   count = 1   #4
   for checkbox in allCheckboxesInListObj:
       if count != 5:
           checkbox.check()
           time.sleep(1)
       count += 1

   time.sleep(10)
