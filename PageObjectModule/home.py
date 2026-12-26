from playwright.sync_api import expect

class SwagLabHomePage:

    __logoText="//div[@class='app_logo']"


    def __init__(self, page):
        self.page=page


    def verifySwagLabLogoText(self,expLogoText):
        ele=self.page.locator(self.__logoText)
        expect(ele).to_be_visible()
        expect(ele).to_have_text(expLogoText)