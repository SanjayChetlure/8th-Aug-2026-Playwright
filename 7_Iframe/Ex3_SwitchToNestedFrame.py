import time

from playwright.sync_api import Page

def test_nested_iframe(page: Page):

    page.goto("https://codecaf.com/qa-playground/")

    # Locate/switchTo outer frame
    outerFramePage = page.frame_locator("iframe#outer-frame")

    #getText from outer frame
    text=outerFramePage.locator("//p[contains(text(),'This is the outer')]").inner_text()
    print("Outer frame Text- ",text)

    # Locate/switchTo inner frame
    innerFramePage = outerFramePage.frame_locator("iframe#inner-frame")


    # gettext from nested frame
    text2=innerFramePage.locator("//p[contains(text(),'This is the innermost')]").inner_text()
    print("Inner frame text- ",text2)


    # Click button inside inner frame
    innerFramePage.locator("button#nested-btn").click()

    time.sleep(10)