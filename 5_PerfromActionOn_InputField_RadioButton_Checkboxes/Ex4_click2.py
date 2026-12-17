import time

import pytest
from playwright.sync_api import Page,expect


def test_click(page:Page):
    page.goto("https://testautomationpractice.blogspot.com")

    startStopEle = page.locator("//button[text()='START' or text()='STOP']")

    expect(startStopEle).to_have_text("START")
    startStopEle.click()
    time.sleep(5)

    expect(startStopEle).to_have_text("STOP")
    startStopEle.click()

    time.sleep(5)
    expect(startStopEle).to_have_text("START")
    time.sleep(10)