from operator import index

from playwright.sync_api import Page


def test_DeSelectSpecificOptions_From_MultiSelectableListbox(page: Page):
    page.goto("https://testautomationpractice.blogspot.com")
    page.wait_for_timeout(2000)

    colors = page.locator("select#colors")

    # Select Options
    colors.select_option(index=[0, 1, 2])
    page.wait_for_timeout(5000)

    # DeSelect selected options (index 0,1)
    colors.select_option(index=[1,2])
    page.wait_for_timeout(5000)
