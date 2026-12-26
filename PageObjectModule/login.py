from playwright.sync_api import expect


class SwagLabLoginPage:

    # 1: declare webelements as a class variable
    __UN="input#user-name"
    __PWD="input#password"
    __loginBtn="input#login-button"


    #2: Initialize Page class Object
    def __init__(self, page):
        self.page = page


    #3: Perform actions

    #Enter username
    def enterUsername(self,unValue):
        # self.page.locator(self.__UN).fill(unValue)
        unLocator=self.page.locator(self.__UN)
        expect(unLocator).to_be_visible()
        expect(unLocator).to_be_enabled()
        unLocator.fill(unValue)


    def enterPassword(self, pwdValue):
        # self.page.locator(self.__PWD).fill(pwdValue)
        pwdLocator=self.page.locator(self.__PWD)
        expect(pwdLocator).to_be_visible()
        expect(pwdLocator).to_be_enabled()
        pwdLocator.fill(pwdValue)

        self.page.locator(self.__PWD).fill(pwdValue)

    def clickOnLoginBtn(self):
        # self.page.locator(self.__loginBtn).click()
        loginLocator=self.page.locator(self.__loginBtn)
        expect(loginLocator).to_be_visible()
        expect(loginLocator).to_be_enabled()
        loginLocator.click()



