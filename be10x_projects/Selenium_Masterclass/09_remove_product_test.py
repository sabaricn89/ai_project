
import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# Start Chrome and set up an explicit wait for page elements.
driver = webdriver.Chrome()
driver.maximize_window()
wait = WebDriverWait(driver, 15)

# Pause between actions so each step is visible in the demo.
def pause(seconds=5):
    time.sleep(seconds)

# Type text character by character for demonstration purposes.
def slow_type(element, text):
    for letter in text:
        element.send_keys(letter)
        time.sleep(0.4)

try:
    # Open SauceDemo's login page.
    print("Opening website...")
    driver.get("https://www.saucedemo.com/")
    pause(8)

    # Sign in with the standard demo credentials.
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

    # Submit the form and wait for the inventory list to appear.
    print("Logging in...")
    driver.find_element(By.ID, "login-button").click()

    wait.until(EC.visibility_of_element_located(
        (By.CLASS_NAME, "inventory_list")
    ))
    pause(8)

    # Add the backpack to the cart and open the cart page.
    print("Adding backpack to cart...")
    driver.find_element(
        By.ID, "add-to-cart-sauce-labs-backpack"
    ).click()
    pause(8)

    print("Opening shopping cart...")
    driver.find_element(
        By.CLASS_NAME, "shopping_cart_link"
    ).click()
    pause(10)

    # Find the cart's product rows and confirm one item is present.
    print("Checking cart...")
    products = driver.find_elements(
        By.CLASS_NAME, "cart_item"
    )

    print("Products before removal:", len(products))

    assert len(products) == 1

    pause(5)

    # Remove the backpack using its item-specific button.
    print("Removing backpack...")

    driver.find_element(
        By.ID, "remove-sauce-labs-backpack"
    ).click()

    pause(10)

    # Confirm that no cart item rows remain.
    remaining = driver.find_elements(
        By.CLASS_NAME, "cart_item"
    )

    print("Products after removal:", len(remaining))

    assert len(remaining) == 0

    print("PASS: Product removed successfully!")

    pause(20)

finally:
    # Ensure Chrome is closed regardless of the test outcome.
    print("Closing browser in 10 seconds...")
    pause(10)
    driver.quit()
