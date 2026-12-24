import time
from playwright.sync_api import Page

def test_tc1(page:Page):
   page.goto("https://testautomationpractice.blogspot.com/")

   allCheckboxes = page.locator("//input[@class='form-check-input' and @type='checkbox']")
   allCheckboxesInListObj=allCheckboxes.all()

   # Select all checkboxes
   for checkbox in allCheckboxesInListObj:
       checkbox.check()
       time.sleep(1)

   allCheckboxesInListObj_ReverseOrder=reversed(allCheckboxesInListObj)

   # Deselect all checkboxes
   for checkbox in allCheckboxesInListObj_ReverseOrder:
       checkbox.uncheck()
       time.sleep(1)

   time.sleep(10)
