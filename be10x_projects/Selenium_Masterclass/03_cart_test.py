import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()
driver.maximize_window()

wait = WebDriverWait(driver, 15)

# Slow typing function
def slow_type(element, text):
    for letter in text:
        element.send_keys(letter)
        time.sleep(0.4)

# Pause function
def pause(seconds=5):
    time.sleep(seconds)

try:
    # STEP 1: Open website
    print("Opening shopping website...")
    driver.get("https://www.saucedemo.com/")
    pause(8)

    # STEP 2: Enter username
    print("Entering username...")
    username = driver.find_element(By.ID, "user-name")
    slow_type(username, "standard_user")
    pause(5)

    # STEP 3: Enter password
    print("Entering password...")
    password = driver.find_element(By.ID, "password")
    slow_type(password, "secret_sauce")
    pause(5)

    # STEP 4: Click login
    print("Clicking login...")
    driver.find_element(By.ID, "login-button").click()

    wait.until(
        EC.visibility_of_element_located(
            (By.CLASS_NAME, "inventory_list")
        )
    )
    pause(10)

    # STEP 5: Add first product
    print("Adding first product...")
    driver.find_element(
        By.ID, "add-to-cart-sauce-labs-backpack"
    ).click()
    pause(7)

    # STEP 6: Add second product
    print("Adding second product...")
    driver.find_element(
        By.ID, "add-to-cart-sauce-labs-bike-light"
    ).click()
    pause(7)

    # STEP 7: Verify cart
    print("Checking shopping cart...")
    cart = wait.until(
        EC.visibility_of_element_located(
            (By.CLASS_NAME, "shopping_cart_badge")
        )
    )

    print("Cart quantity:", cart.text)
    assert cart.text == "2"

    print("PASS: Two products added!")
    pause(8)

    # STEP 8: Open cart
    print("Opening shopping cart...")
    driver.find_element(
        By.CLASS_NAME, "shopping_cart_link"
    ).click()
    pause(10)

    # STEP 9: Verify products
    products = driver.find_elements(
        By.CLASS_NAME, "cart_item"
    )

    print("Products in cart:", len(products))
    assert len(products) == 2

    print("PASS: Two products visible in cart!")

    # STEP 10: Remove first product
    pause(5)
    print("Removing first product...")

    driver.find_element(
        By.ID, "remove-sauce-labs-backpack"
    ).click()

    pause(8)

    # STEP 11: Verify remaining product
    remaining = driver.find_elements(
        By.CLASS_NAME, "cart_item"
    )

    print("Remaining products:", len(remaining))
    assert len(remaining) == 1

    print("PASS: Product removed successfully!")

    print("ALL CART TESTS COMPLETED!")
    pause(20)

finally:
    print("Closing browser in 10 seconds...")
    pause(10)
    driver.quit()
