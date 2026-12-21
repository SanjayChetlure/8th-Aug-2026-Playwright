from playwright.sync_api import Page,expect

def test_mouseHover(page:Page):
    # Open Flipkart application
    page.goto("https://www.flipkart.com/")
    page.wait_for_timeout(5000)

    # Click on close button
    page.locator("//span[@class='b3wTlE']").click()
    page.wait_for_timeout(3000)

    # Identify More element
    More = page.locator("(//span[text()='More'])[1]")

    # Right click on Cart element
    More.click(button="right")

    page.wait_for_timeout(8000)
    page.close()
