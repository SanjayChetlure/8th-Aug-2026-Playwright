import time

import pytest
from playwright.sync_api import Page,expect


def test_click(page:Page):
    page.goto("https://testautomationpractice.blogspot.com")

    startEle=page.locator("button.start")

    expect(startEle).to_have_text("START")
    startEle.click()
    time.sleep(5)

    stopEle = page.locator("button.stop")

    expect(stopEle).to_have_text("STOP")
    stopEle.click()

    time.sleep(5)
    expect(startEle).to_have_text("START")
    time.sleep(10)