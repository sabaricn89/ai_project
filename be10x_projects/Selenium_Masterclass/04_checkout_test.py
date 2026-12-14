import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# Start the browser and configure explicit waits for pages and elements.
driver = webdriver.Chrome()
driver.maximize_window()
wait = WebDriverWait(driver, 15)

# Pause between actions for demonstration purposes.
def pause(seconds=5):
    time.sleep(seconds)

# Enter text character by character to make the interaction visible.
def slow_type(element, text):
    for letter in text:
        element.send_keys(letter)
        time.sleep(0.4)

try:
    # Open the demo store.
    print("Opening shopping website...")
    driver.get("https://www.saucedemo.com/")
    pause(8)

    # Sign in with SauceDemo's standard test credentials.
    print("Entering username...")
    slow_type(driver.find_element(By.ID, "user-name"), "standard_user")
    pause(4)

    print("Entering password...")
    slow_type(driver.find_element(By.ID, "password"), "secret_sauce")
    pause(4)

    # Submit login and wait for the product inventory to appear.
    print("Clicking login...")
    driver.find_element(By.ID, "login-button").click()

    wait.until(EC.visibility_of_element_located(
        (By.CLASS_NAME, "inventory_list")
    ))
    pause(8)

    # Add a backpack and navigate to the cart.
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

    # Start checkout from the cart page.
    print("Starting checkout...")
    driver.find_element(By.ID, "checkout").click()
    pause(6)

    # Fill in the required customer details on the checkout form.
    print("Entering first name...")
    slow_type(driver.find_element(By.ID, "first-name"), "Test")
    pause(3)

    print("Entering last name...")
    slow_type(driver.find_element(By.ID, "last-name"), "Student")
    pause(3)

    print("Entering postal code...")
    slow_type(driver.find_element(By.ID, "postal-code"), "452001")
    pause(5)

    # Continue to the order summary and wait until it is visible.
    print("Clicking continue...")
    driver.find_element(By.ID, "continue").click()

    wait.until(EC.visibility_of_element_located(
        (By.ID, "checkout_summary_container")
    ))
    pause(8)

    # Submit the reviewed demo order.
    print("Reviewing order...")
    driver.find_element(By.ID, "finish").click()

    # Verify the confirmation heading indicates that the order completed.
    confirmation = wait.until(
        EC.visibility_of_element_located(
            (By.CLASS_NAME, "complete-header")
        )
    )

    assert confirmation.text == "Thank you for your order!"

    print("PASS: Order completed successfully!")

    pause(20)

finally:
    # Ensure the browser is closed even if checkout validation fails.
    print("Closing browser in 10 seconds...")
    pause(10)
    driver.quit()
