from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# WebDriver controls the browser; explicit waits pause until page elements are ready.
driver = webdriver.Chrome()
wait = WebDriverWait(driver, 10)

try:
    # Navigate to the SauceDemo practice store.
    driver.get("https://www.saucedemo.com/")

    # Wait until the username field is visible, then enter the demo account name.
    username = wait.until(
        EC.visibility_of_element_located(
            (By.ID, "user-name")
        )
    )
    username.send_keys("standard_user")

    # Locate the password field by its HTML id and enter the demo password.
    driver.find_element(
        By.ID, "password"
    ).send_keys("secret_sauce")

    # Submit the login form.
    driver.find_element(
        By.ID, "login-button"
    ).click()

    # The inventory list appears after a successful login.
    wait.until(
        EC.visibility_of_element_located(
            (By.CLASS_NAME, "inventory_list")
        )
    )

    print("PASS: Login successful")

    # Add the backpack using its unique button id.
    driver.find_element(
        By.ID, "add-to-cart-sauce-labs-backpack"
    ).click()

    # Wait for the cart badge and assert it reports exactly one item.
    cart = wait.until(
        EC.visibility_of_element_located(
            (By.CLASS_NAME, "shopping_cart_badge")
        )
    )

    assert cart.text == "1"

    print("PASS: Product added to cart")

    # Save a screenshot of the current browser window in the working directory.
    driver.save_screenshot("test_result.png")

    print("All tests completed successfully!")

finally:
    # Always close Chrome, including when a wait or assertion fails.
    driver.quit()
