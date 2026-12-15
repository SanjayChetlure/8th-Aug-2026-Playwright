import time

from playwright.sync_api import Page,expect

def test_getByTitle(page : Page):
    page.goto("https://testautomationpractice.blogspot.com/")
    page.wait_for_timeout(2000)
    #Enter name
    page.get_by_placeholder("Enter Name").fill("abc")
    page.wait_for_timeout(2000)

    #Enter Email
    page.get_by_placeholder("Enter EMail").fill("xyz")
    page.wait_for_timeout(2000)

    #Enter phone
    page.get_by_placeholder("Enter Phone").fill("999999999")
    page.wait_for_timeout(5000)
    page.close()
