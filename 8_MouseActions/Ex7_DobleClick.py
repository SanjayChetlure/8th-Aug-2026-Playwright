from playwright.sync_api import Page


def f1(dialog):
    print("Alert message:", dialog.message)
    dialog.accept()



def test_mouseDoubleClick(page: Page):
   page.goto("https://demo.guru99.com/test/simple_context_menu.html")
   page.wait_for_timeout(3000)

   # Register/monitor alert handler
   page.on("dialog", f1)
   page.wait_for_timeout(2000)

   # Identify Double Click button
   element = page.locator("//button[text()='Double-Click Me To See Alert']")

   # Perform double click
   element.dblclick()
   page.wait_for_timeout(3000)

# f1() – User-defined function.
# dialog – Receives the alert object.
# dialog.accept() – Clicks OK on the alert.
# dialog.message - gettext from alert popup
