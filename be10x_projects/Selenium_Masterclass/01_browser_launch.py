# Import Selenium's browser-control interface.
from selenium import webdriver

# Start a new Chrome WebDriver session.
driver = webdriver.Chrome()

# Navigate the browser to the practice website.
driver.get("https://www.saucedemo.com/")

# Expand the window so the page is easier to view during the demo.
driver.maximize_window()

# Report that navigation has completed.
print("Website opened successfully!")

# Keep the browser open until the user is ready to close it.
input("Press Enter to close browser...")

# End the WebDriver session and close Chrome.
driver.quit()
