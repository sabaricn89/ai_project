import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# Start Chrome and configure a wait for the login error to appear.
driver = webdriver.Chrome()
driver.maximize_window()
wait = WebDriverWait(driver, 15)

# Keep the browser actions visible during the demonstration.
def pause(seconds=5):
    time.sleep(seconds)

# Enter each character with a delay to show the typing interaction.
def slow_type(element, text):
    for letter in text:
        element.send_keys(letter)
        time.sleep(0.5)

try:
    # Open the login page.
    print("Opening website...")
    driver.get("https://www.saucedemo.com/")
    pause(8)

    # Enter the standard username.
    print("Entering username...")
    slow_type(
        driver.find_element(By.ID, "user-name"),
        "standard_user"
    )
    pause(5)

    # Enter an intentionally incorrect password for this negative test.
    print("Entering incorrect password...")
    slow_type(
        driver.find_element(By.ID, "password"),
        "wrong123"
    )
    pause(5)

    # Attempt to log in and allow the page to show its response.
    print("Clicking login...")
    driver.find_element(By.ID, "login-button").click()
    pause(5)

    print("Checking error message...")

    # Wait until the error container is visible, then inspect its message.
    error = wait.until(
        EC.visibility_of_element_located(
            (By.CLASS_NAME, "error-message-container")
        )
    )

    print("Website error:", error.text)

    assert "Username and password do not match" in error.text

    print("PASS: Invalid login correctly rejected!")

    pause(20)

finally:
    # Close Chrome whether the expected error was found or not.
    print("Closing browser in 10 seconds...")
    pause(10)
    driver.quit()
