import pytest
from playwright.sync_api import Page,expect


def test_verify_css_locator(page:Page):
   page.goto("https://testautomationpractice.blogspot.com")

   # sundayCheck=page.locator("input#sunday")
   sundayCheck = page.get_by_label("sunday")

   expect(sundayCheck).to_be_visible()
   expect(sundayCheck).to_be_enabled()

   expect(sundayCheck).not_to_be_checked()

   #check sunday checkbox
   sundayCheck.check()

   expect(sundayCheck).to_be_checked()