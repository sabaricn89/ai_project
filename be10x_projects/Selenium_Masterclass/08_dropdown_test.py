import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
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
    pause(8)

    print("Finding product sorting dropdown...")

    dropdown_element = driver.find_element(
        By.CLASS_NAME, "product_sort_container"
    )

    dropdown = Select(dropdown_element)

    pause(5)

    print("Selecting Price: Low to High...")

    dropdown.select_by_value("lohi")

    pause(10)

    print("Checking product prices...")

    prices = driver.find_elements(
        By.CLASS_NAME, "inventory_item_price"
    )

    price_list = [
        float(price.text.replace("$", ""))
        for price in prices
    ]

    print("Product prices:", price_list)

    assert price_list == sorted(price_list)

    print("PASS: Products sorted correctly!")

    pause(20)

finally:
    print("Closing browser in 10 seconds...")
    pause(10)
    driver.quit()

