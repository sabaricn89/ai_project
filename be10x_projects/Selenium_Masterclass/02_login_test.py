import time
from selenium import webdriver
from selenium.webdriver.common.by import By

# Start Chrome and maximize it so the login page is easy to see.
driver = webdriver.Chrome()
driver.maximize_window()

# Pause for a fixed time to make the browser actions visible in the demo.
def slow(seconds=5):
    time.sleep(seconds)

# Navigate to the practice store and allow time for the page to load.
print("Opening website...")
driver.get("https://www.saucedemo.com/")
slow(8)

# Find the username input by its HTML id.
print("Entering username...")
username = driver.find_element(By.ID, "user-name")

# Type one character at a time to demonstrate input interaction.
for letter in "standard_user":
    username.send_keys(letter)
    time.sleep(0.4)

slow(5)

# Find the password input and enter the demo password character by character.
print("Entering password...")
password = driver.find_element(By.ID, "password")

for letter in "secret_sauce":
    password.send_keys(letter)
    time.sleep(0.4)

slow(5)

# Submit the credentials and wait for the login transition.
print("Clicking login...")
driver.find_element(By.ID, "login-button").click()
slow(10)

# Leave the inventory page visible briefly after login.
print("Login completed. Showing dashboard...")
slow(15)

# Close the browser session after the demonstration.
print("Closing browser...")
slow(5)
driver.quit()
