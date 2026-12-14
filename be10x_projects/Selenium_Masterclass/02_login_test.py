import time
from selenium import webdriver
from selenium.webdriver.common.by import By

# Create browser
driver = webdriver.Chrome()
driver.maximize_window()

# Helper function for slow demonstration
def slow(seconds=5):
    time.sleep(seconds)

# Step 1: Open website
print("Opening website...")
driver.get("https://www.saucedemo.com/")
slow(8)

# Step 2: Enter username slowly
print("Entering username...")
username = driver.find_element(By.ID, "user-name")

for letter in "standard_user":
    username.send_keys(letter)
    time.sleep(0.4)

slow(5)

# Step 3: Enter password slowly
print("Entering password...")
password = driver.find_element(By.ID, "password")

for letter in "secret_sauce":
    password.send_keys(letter)
    time.sleep(0.4)

slow(5)

# Step 4: Click login
print("Clicking login...")
driver.find_element(By.ID, "login-button").click()
slow(10)

# Step 5: Keep browser open
print("Login completed. Showing dashboard...")
slow(15)

# Step 6: Close browser
print("Closing browser...")
slow(5)
driver.quit()
