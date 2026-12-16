import re
import time
import pytest
from playwright.sync_api import Page,expect


def test_Ex2_verifyValueOfSpecificAttribute(page:Page):
   page.goto("https://testautomationpractice.blogspot.com")

   name=page.locator("input#name")

   #3: check attr value of element
   expect(name).to_have_attribute("maxlength","15")      #PW assertion


   #get any attribute value
   length=name.get_attribute("maxlength")
   print("max length: ", length)
   assert length=="15"                      #pytest assertion


   time.sleep(5)

   # #In PW python we are not going use pytest assertion
   # #will use PW assertion
   # #in selenium -python  we prefer to use pytest assertion
   # # PW with python assertion provided only on locators, but not the value
