import time
import pytest


from playwright.sync_api import Page,expect


def test_verify_css_locator(page:Page):
   page.goto("https://testautomationpractice.blogspot.com")
   page.wait_for_timeout(4000)

   # print("-----1: 3 diff ways to select option (Text, value, index)-------")
   #1.1 Select option -> #Text
   # page.locator("select#country").select_option("China")
   # page.locator("#country").select_option(label="Canada")
   # page.wait_for_timeout(4000)

   # 1.2 Select option -> #value
   # page.locator("select#country").select_option("india")
   # page.wait_for_timeout(2000)

   # 1.3 Select option -> Index  (starts with zero)
   page.locator("select#country").select_option(index=5)
   page.wait_for_timeout(2000)

   print("---2: Count total no of options----")
   allOptions=page.locator("#country>option")
   cnt=allOptions.count()
   print("Total options : ",cnt)
   assert cnt==10       #pytest verification

   expect(allOptions).to_have_count(10)     #PW verification


   print("---3: Print all option text----")
   allText=allOptions.all_text_contents()
   #print all options
   for eachOptionText in allText:
       print(eachOptionText.strip())

   time.sleep(3)



   #Note:- We don't any method to verify which options is selected in python/Java-PW
   # we have method in JS
   #why they have not provided this assertion - in pytest/TextNg we have seperate assertion
   # In typeScript & JS we have assertion concept their (form chai library - we can do value based assertions)
