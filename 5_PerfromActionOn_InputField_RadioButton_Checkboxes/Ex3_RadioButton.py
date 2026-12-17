import pytest
from playwright.sync_api import Page,expect


def test_verify_css_locator(page:Page):
   page.goto("https://testautomationpractice.blogspot.com")

#Male radio Button
   male=page.locator("input#male")

   #check visibility & enabled/disable
   expect(male).to_be_visible()
   expect(male).to_be_enabled()

   #check radio button by default should not check
   expect(male).not_to_be_checked()

  # #Select/check mail radio button
   male.check()
   page.wait_for_timeout(3000)

   # check radio button should be checked
   expect(male).to_be_checked()



  #Female Radio button
   female=page.locator("input#female")

   expect(female).to_be_visible()
   expect(female).to_be_enabled()
   expect(female).not_to_be_checked()

   #check female radio button
   female.check()

   expect(female).to_be_checked()
   expect(male).not_to_be_checked()
   page.wait_for_timeout(8000)
