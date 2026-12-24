import time
from playwright.sync_api import Page


def test_tc1(page:Page):
   page.goto("https://testautomationpractice.blogspot.com/")

   # Find all checkboxes
   allCheckboxes = page.locator("//input[@class='form-check-input' and @type='checkbox']")

   # Print total number of checkboxes
   allCheckSize=allCheckboxes.count()


   # Select all checkboxes
   for i in range(allCheckSize):      #0 t 7
       allCheckboxes.nth(i).check()
       time.sleep(1)
   time.sleep(10)

   # for i in range(5):
   #     print(i)
