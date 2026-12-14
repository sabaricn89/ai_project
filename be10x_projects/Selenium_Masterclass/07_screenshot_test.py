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
        time.sleep(0.4)

try:
    print("Opening website...")
    driver.get("https://www.saucedemo.com/")
    pause(8)

    print("Entering username...")
    slow_type(
        driver.find_element(By.ID, "user-name"),
        "standard_user"
    )
    pause(4)

    print("Entering password...")
    slow_type(
        driver.find_element(By.ID, "password"),
        "secret_sauce"
    )
    pause(4)

    print("Logging in...")
    driver.find_element(By.ID, "login-button").click()

    wait.until(EC.visibility_of_element_located(
        (By.CLASS_NAME, "inventory_list")
    ))
    pause(10)

    print("Finding products...")
    products = driver.find_elements(
        By.CLASS_NAME, "inventory_item"
    )

    print("Total products:", len(products))
    pause(5)

    print("Taking screenshot...")
    driver.save_screenshot("products_screenshot.png")

    print("Screenshot saved successfully!")

    assert len(products) == 6

    print("PASS: Screenshot test completed!")

    pause(20)

finally:
    print("Closing browser in 10 seconds...")
    pause(10)
    driver.quit()
