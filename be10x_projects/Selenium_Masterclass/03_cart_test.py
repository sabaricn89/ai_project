import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# Start Chrome and create a 15-second explicit wait for page conditions.
driver = webdriver.Chrome()
driver.maximize_window()
wait = WebDriverWait(driver, 15)

# Type text one character at a time so the demo is visible.
def slow_type(element, text):
    for letter in text:
        element.send_keys(letter)
        time.sleep(0.4)

# Add a fixed pause between demo actions.
def pause(seconds=5):
    time.sleep(seconds)

try:
    # Open the store and give its login page time to appear.
    print("Opening shopping website...")
    driver.get("https://www.saucedemo.com/")
    pause(8)

    # Locate the username field and enter the standard demo account.
    print("Entering username...")
    username = driver.find_element(By.ID, "user-name")
    slow_type(username, "standard_user")
    pause(5)

    # Locate the password field and enter the matching demo password.
    print("Entering password...")
    password = driver.find_element(By.ID, "password")
    slow_type(password, "secret_sauce")
    pause(5)

    # Submit the form and explicitly wait for the inventory page to be visible.
    print("Clicking login...")
    driver.find_element(By.ID, "login-button").click()

    wait.until(
        EC.visibility_of_element_located(
            (By.CLASS_NAME, "inventory_list")
        )
    )
    pause(10)

    # Add the backpack to the shopping cart.
    print("Adding first product...")
    driver.find_element(
        By.ID, "add-to-cart-sauce-labs-backpack"
    ).click()
    pause(7)

    # Add the bike light as a second cart item.
    print("Adding second product...")
    driver.find_element(
        By.ID, "add-to-cart-sauce-labs-bike-light"
    ).click()
    pause(7)

    # Wait for the cart badge, then assert that it shows two items.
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

    # Open the cart page using the cart link.
    print("Opening shopping cart...")
    driver.find_element(
        By.CLASS_NAME, "shopping_cart_link"
    ).click()
    pause(10)

    # Find all cart item elements and check that both products are present.
    products = driver.find_elements(
        By.CLASS_NAME, "cart_item"
    )

    print("Products in cart:", len(products))
    assert len(products) == 2

    print("PASS: Two products visible in cart!")

    # Remove the backpack from the cart.
    pause(5)
    print("Removing first product...")

    driver.find_element(
        By.ID, "remove-sauce-labs-backpack"
    ).click()

    pause(8)

    # Confirm that only the bike light remains in the cart.
    remaining = driver.find_elements(
        By.CLASS_NAME, "cart_item"
    )

    print("Remaining products:", len(remaining))
    assert len(remaining) == 1

    print("PASS: Product removed successfully!")

    print("ALL CART TESTS COMPLETED!")
    pause(20)

finally:
    # Close the browser even if a cart assertion or interaction fails.
    print("Closing browser in 10 seconds...")
    pause(10)
    driver.quit()
