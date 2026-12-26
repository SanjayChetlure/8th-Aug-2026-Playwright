import time

from playwright.sync_api import Page
from PageObjectModule.home import SwagLabHomePage
from PageObjectModule.login import SwagLabLoginPage


def test_login(page: Page):
    page.goto("https://www.saucedemo.com/")

    login=SwagLabLoginPage(page)
    login.enterUsername("standard_user")
    time.sleep(2)
    login.enterPassword("secret_sauce")
    time.sleep(2)
    login.clickOnLoginBtn()

    home=SwagLabHomePage(page)
    home.verifySwagLabLogoText("Swag Labs")
    time.sleep(10)