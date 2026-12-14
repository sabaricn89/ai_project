from playwright.sync_api import Page, expect


# Page is the browser tab; expect provides assertions that wait for page changes.
# Reuse the same login steps in both test scenarios.
def login(page: Page, username: str = "standard_user") -> None:
    # The username defaults to the normal demo account; this helper returns nothing.
    # pytest.ini supplies the base URL, so "/" opens the site's home page.
    page.goto("/")
    # Find each input by its visible placeholder and enter the login details.
    page.get_by_placeholder("Username").fill(username)
    page.get_by_placeholder("Password").fill("secret_sauce")
    # Find the Login button by its accessible name and submit the form.
    page.get_by_role("button", name="Login").click()


# pytest-playwright supplies a fresh browser page through the "page" fixture.
# The test_customer... name lets pytest discover and run this function as a test.
def test_customer_can_checkout_a_product(page: Page) -> None:
    # Sign in, then verify the inventory page loaded.
    login(page)
    expect(page).to_have_url("https://www.saucedemo.com/inventory.html")
    expect(page.get_by_text("Products", exact=True)).to_be_visible()

    # Select this specific product using its data-test attribute and add it.
    page.locator('[data-test="add-to-cart-sauce-labs-backpack"]').click()
    # Confirm the cart badge shows one item.
    expect(page.locator(".shopping_cart_badge")).to_have_text("1")

    # Open the cart, check the selected item, then start checkout.
    page.locator(".shopping_cart_link").click()
    expect(page.get_by_text("Sauce Labs Backpack", exact=True)).to_be_visible()
    page.get_by_role("button", name="Checkout").click()

    # Fill in the required customer details and move to the order review.
    page.get_by_placeholder("First Name").fill("Test")
    page.get_by_placeholder("Last Name").fill("Customer")
    page.get_by_placeholder("Zip/Postal Code").fill("12345")
    page.get_by_role("button", name="Continue").click()
    # Verify the order review page appeared before placing the order.
    expect(page.get_by_text("Checkout: Overview", exact=True)).to_be_visible()

    # Place the demo order and verify the confirmation message.
    page.get_by_role("button", name="Finish").click()
    expect(page.locator(".complete-header")).to_have_text(
        "Thank you for your order!"
    )


# A second test also gets its own fresh page fixture from pytest-playwright.
def test_locked_out_customer_cannot_login(page: Page) -> None:
    # Use the locked-out demo account instead of the default account.
    login(page, username="locked_out_user")

    # Verify the error is visible and the user remains on the login page.
    expect(page.get_by_text(
        "Epic sadface: Sorry, this user has been locked out!",
        exact=True,
    )).to_be_visible()
    expect(page).to_have_url("https://www.saucedemo.com/")
