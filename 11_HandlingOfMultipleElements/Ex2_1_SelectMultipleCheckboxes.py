import time
from playwright.sync_api import Page

def test_tc1(page:Page):
   page.goto("https://testautomationpractice.blogspot.com/")

   # Find all checkboxes
   allCheckboxes = page.locator("//div[@class='form-check form-check-inline']//input[@type='checkbox']")

   allCheckboxesInListObj=allCheckboxes.all()     #stores all locators in list object


   # Select all checkboxes
   for i in allCheckboxesInListObj:
       i.check()
       time.sleep(1)

   time.sleep(10)


