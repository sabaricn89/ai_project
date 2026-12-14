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
    print("Opening shopping website...")
    driver.get("https://www.saucedemo.com/")
    pause(8)

    print("Entering username...")
    slow_type(driver.find_element(By.ID, "user-name"), "standard_user")
    pause(4)

    print("Entering password...")
    slow_type(driver.find_element(By.ID, "password"), "secret_sauce")
    pause(4)

    print("Clicking login...")
    driver.find_element(By.ID, "login-button").click()

    wait.until(EC.visibility_of_element_located(
        (By.CLASS_NAME, "inventory_list")
    ))
    pause(8)

    print("Adding product to cart...")
    driver.find_element(
        By.ID, "add-to-cart-sauce-labs-backpack"
    ).click()
    pause(7)

    print("Opening shopping cart...")
    driver.find_element(
        By.CLASS_NAME, "shopping_cart_link"
    ).click()
    pause(8)

    print("Starting checkout...")
    driver.find_element(By.ID, "checkout").click()
    pause(6)

    print("Entering first name...")
    slow_type(driver.find_element(By.ID, "first-name"), "Test")
    pause(3)

    print("Entering last name...")
    slow_type(driver.find_element(By.ID, "last-name"), "Student")
    pause(3)

    print("Entering postal code...")
    slow_type(driver.find_element(By.ID, "postal-code"), "452001")
    pause(5)

    print("Clicking continue...")
    driver.find_element(By.ID, "continue").click()

    wait.until(EC.visibility_of_element_located(
        (By.ID, "checkout_summary_container")
    ))
    pause(8)

    print("Reviewing order...")
    driver.find_element(By.ID, "finish").click()

    confirmation = wait.until(
        EC.visibility_of_element_located(
            (By.CLASS_NAME, "complete-header")
        )
    )

    assert confirmation.text == "Thank you for your order!"

    print("PASS: Order completed successfully!")

    pause(20)

finally:
    print("Closing browser in 10 seconds...")
    pause(10)
    driver.quit()
