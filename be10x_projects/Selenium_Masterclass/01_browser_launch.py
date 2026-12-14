# Import Selenium WebDriver
from selenium import webdriver

# Create Chrome browser
driver = webdriver.Chrome()

# Open website
driver.get("https://www.saucedemo.com/")

# Maximize browser
driver.maximize_window()

# Print message
print("Website opened successfully!")

# Wait for user input
input("Press Enter to close browser...")

# Close browser
driver.quit()
