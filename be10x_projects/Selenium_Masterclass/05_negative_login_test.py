import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()
driver.maximize_window()
wait = WebDriverWait(driver, 15)

def pause(seconds=5):
    time.sleep(seconds)

def slow_type(element, text):
    for letter in text:
        element.send_keys(letter)
        time.sleep(0.5)

try:
    print("Opening website...")
    driver.get("https://www.saucedemo.com/")
    pause(8)

    print("Entering username...")
    slow_type(
        driver.find_element(By.ID, "user-name"),
        "standard_user"
    )
    pause(5)

    print("Entering incorrect password...")
    slow_type(
        driver.find_element(By.ID, "password"),
        "wrong123"
    )
    pause(5)

    print("Clicking login...")
    driver.find_element(By.ID, "login-button").click()
    pause(5)

    print("Checking error message...")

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
    print("Closing browser in 10 seconds...")
    pause(10)
    driver.quit()
