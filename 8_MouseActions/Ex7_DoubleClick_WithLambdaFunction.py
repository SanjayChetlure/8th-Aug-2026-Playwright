from playwright.sync_api import Page
def test_mouseDoubleClick(page: Page):
   # Open application
   page.goto("https://demo.guru99.com/test/simple_context_menu.html")
   page.wait_for_timeout(3000)

   # Playwright automatically dismisses JavaScript alerts when no dialog handler is registered.
   # That's why you may not see the alert.

   # Handle alert before performing double click
   page.on("dialog", lambda dialog: print(dialog.message))
   page.on("dialog", lambda dialog: dialog.accept())

   # Identify Double Click button
   element = page.locator("//button[text()='Double-Click Me To See Alert']")

   # Perform double click
   element.dblclick()
   page.wait_for_timeout(3000)
