
import time
from playwright.sync_api import Page

def test_tc1(page:Page):
   page.goto("https://www.facebook.com/")
   # Find all links on the webpage
   allLinks = page.locator("//a")

   # Count total links
   print("Total Links in a webpage:", allLinks.count())

   allText=allLinks.all_text_contents()

   # Print text of each link
   for eachText in allText:
       print(eachText)

   time.sleep(10)


