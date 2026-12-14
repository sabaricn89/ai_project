from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# 1. Launch Chrome
driver = webdriver.Chrome()
wait = WebDriverWait(driver, 10)

try:
    # 2. Open website
    driver.get("https://www.saucedemo.com/")

    # 3. Enter username
    username = wait.until(
        EC.visibility_of_element_located(
            (By.ID, "user-name")
        )
    )
    username.send_keys("standard_user")

    # 4. Enter password
    driver.find_element(
        By.ID, "password"
    ).send_keys("secret_sauce")

    # 5. Click login
    driver.find_element(
        By.ID, "login-button"
    ).click()

    # 6. Verify successful login
    wait.until(
        EC.visibility_of_element_located(
            (By.CLASS_NAME, "inventory_list")
        )
    )

    print("PASS: Login successful")

    # 7. Add product to cart
    driver.find_element(
        By.ID, "add-to-cart-sauce-labs-backpack"
    ).click()

    # 8. Verify cart count
    cart = wait.until(
        EC.visibility_of_element_located(
            (By.CLASS_NAME, "shopping_cart_badge")
        )
    )

    assert cart.text == "1"

    print("PASS: Product added to cart")

    # 9. Take screenshot
    driver.save_screenshot("test_result.png")

    print("All tests completed successfully!")

finally:
    driver.quit()
