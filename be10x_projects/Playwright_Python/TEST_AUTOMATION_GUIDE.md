# Python test automation with Playwright

This guide explains the files in this project and the steps to install, run, and
adapt the automated browser tests. The example uses Sauce Demo, a public demo
shopping site, and its test accounts.

## What the tests cover

The suite in `tests/test_saucedemo.py` contains two independent scenarios:

1. **Successful purchase**: signs in as `standard_user`, adds the Sauce Labs
   Backpack to the cart, completes checkout, and verifies the confirmation.
2. **Locked-out login**: signs in as `locked_out_user` and verifies the error
   message and that the browser remains on the login page.

`tests/linkedin_jobs.py` is a separate demo that searches LinkedIn for
Data Engineer roles and prints the title, company, and location for up to five
results. It loads a local Playwright storage-state file.

## Project files

- `requirements.txt` lists pytest and the pytest integration for Playwright.
- `pytest.ini` selects the `tests` folder, sets the base URL, and configures
  diagnostics for failed tests.
- `tests/test_saucedemo.py` contains the login helper and test scenarios.
- `.gitignore` excludes the virtual environment, Python caches, and test output.

## How the test code works

### Playwright page fixture

Each test accepts a `page: Page` parameter. pytest-playwright creates a fresh
browser page for the test and closes it afterward. The browser defaults to
Chromium and runs headlessly unless `--headed` is specified.

### Shared login helper

`login(page, username)` opens the configured base URL, fills the username and
password fields, and presses the Login button. The default username is
`standard_user`; the negative test passes `locked_out_user`. The demo password
is `secret_sauce`.

### Successful checkout test

`test_customer_can_checkout_a_product` performs these actions:

1. Log in and assert that the inventory page and Products heading appear.
2. Click the Backpack's `data-test` locator and verify the cart count is `1`.
3. Open the cart, confirm the Backpack is present, and start checkout.
4. Enter checkout details and continue to the order overview.
5. Finish the order and verify the thank-you confirmation.

### Negative login test

`test_locked_out_customer_cannot_login` calls the same login helper with the
locked-out demo account. It checks for the expected error text and confirms the
URL is still the login page.

### Locators and assertions

The tests use placeholders, accessible button names, and a stable `data-test`
attribute to find controls. Playwright's `expect` assertions wait for the
expected page state, reducing the need for fixed sleeps.

## Setup on Windows

Open PowerShell in the `Playwright_Python` folder and create a virtual
environment:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Install the Python dependencies and the Chromium browser used by Playwright:

```powershell
python -m pip install -r requirements.txt
python -m playwright install chromium
```

If PowerShell prevents environment activation, run commands using the
environment's interpreter directly:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m playwright install chromium
.\.venv\Scripts\python.exe -m pytest -v
```

## Run the tests

Run all tests:

```powershell
python -m pytest -v
```

Run with a visible browser:

```powershell
python -m pytest --headed --slowmo 1000 -v
```

The `--slowmo 1000` option pauses one second between browser actions. It is
included only in the headed command so normal headless runs stay fast.

Run only the checkout test:

```powershell
python -m pytest -k checkout -v
```

The expected result is two passing tests. The tests need network access to
`https://www.saucedemo.com`.

Run the LinkedIn job-search demo separately:

```powershell
python -m pytest -s -v tests/linkedin_jobs.py
```

The demo reads job listings and does not apply for jobs. It uses
`linkedin-state.json` in the project folder by default. To create or refresh
this file, run the following command and sign in manually in the browser that
opens:

```powershell
python -m playwright codegen --save-storage=linkedin-state.json https://www.linkedin.com/
```

Set `LINKEDIN_STORAGE_STATE` to use a different local state file. These files
can contain authentication cookies; keep them private and do not commit them.
LinkedIn may change its page markup, so selectors may need updating if the site
changes.

## Failure diagnostics

The options in `pytest.ini` retain a trace and video after a failure and capture
a screenshot. pytest-playwright writes these under `test-results`. Open a trace
with:

```powershell
python -m playwright show-trace <path-to-trace.zip>
```

## Adapting the example

For another application, change `base_url` in `pytest.ini`, then update the
locators, test account, and expected page states in `tests/test_saucedemo.py`.
Use test accounts and environments that you are authorized to access. For
private applications, load credentials from environment variables or a
dedicated secret manager rather than committing them to the test file.
