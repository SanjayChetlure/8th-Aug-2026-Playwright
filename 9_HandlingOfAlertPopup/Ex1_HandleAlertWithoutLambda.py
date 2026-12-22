import time
from playwright.sync_api import Page, expect


def getMsgFromALert(dialog):
   print("Alert message:", dialog.message)


def clickOnCancelFromAlertPopup(dialog):
   dialog.dismiss()


def clickOnOkFromAlertPopup(dialog):
   dialog.accept()


def test_handle_alerts(page: Page):
   # Open application
   page.goto("https://demo.guru99.com/test/delete_customer.php")
   page.wait_for_timeout(2000)

   # Enter customer ID
   page.locator("//input[@name='cusid']").fill("123")

   # 1: Get text from first alert popup
   page.once("dialog", getMsgFromALert)

    # 2: Click on Cancel button (Dismiss first alert)
   # page.once("dialog", clickOnCancelFromAlertPopup)

   # 3: Click on OK button from first alert popup
   page.once("dialog", clickOnOkFromAlertPopup)

   # Click on Submit button
   page.locator("//input[@name='submit']").click()
   page.wait_for_timeout(20000)
