
import time
from playwright.sync_api import Page, expect

def test_handle_alerts(page: Page):
   # Open application
   page.goto("https://skpatro.github.io/demo/links/")
   time.sleep(2)

   # Click NewTab link from main page
   with page.expect_popup() as s1:
       page.locator("//input[@name='NewTab']").click()

   # Get child window / new tab reference
   childPage = s1.value

   childPage.wait_for_load_state()
   time.sleep(2)

   # Click on Training link from child window
   childPage.locator("(//span[text()='Training'])[1]").click()
   childPage.wait_for_timeout(20000)


# with:  waiting for a new popup.
# as: Store the popup event information in popup_info

# - page.expect_popup() – Waits for a new tab/window to open.
# - s1 – Stores information about the newly opened tab.
# - click() – Clicks the NewTab button.
# In simple words: Click NewTab and wait until the child tab opens.


# childPage.wait_for_load_state()  ->Wait until the child tab finishes loading.
# Imp Note:- Playwright does not require an explicit window switch


