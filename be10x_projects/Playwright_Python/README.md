# Playwright Python test automation

This project uses pytest with Playwright's synchronous Python API to exercise the
Sauce Demo shopping site. The tests cover a complete purchase and a locked-out
login.

For a detailed explanation of the generated tests and step-by-step instructions,
see [TEST_AUTOMATION_GUIDE.md](./TEST_AUTOMATION_GUIDE.md).

## Workflow

1. Create and activate a virtual environment.
2. Install the project dependencies and Chromium.
3. Keep each test independent and use Playwright locators for user actions.
4. Assert expected page state with Playwright's auto-waiting `expect` assertions.
5. Run tests headlessly; rerun headed when you want to watch the browser.
6. On failures, inspect the saved screenshot, video, or trace under
   `test-results`.

## Setup on Windows PowerShell

Run these commands from the `Playwright_Python` folder:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m playwright install chromium
```

If PowerShell blocks activation, use the venv interpreter directly instead:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m playwright install chromium
```

## Run and debug

```powershell
pytest
pytest -v
pytest --headed --slowmo 1000
pytest -k checkout -v
```

`pytest.ini` sets the base URL and keeps traces, screenshots, and videos for
failed tests. The headed command adds a one-second pause between browser actions;
normal headless runs do not use slow motion. To inspect a saved trace, run:

```powershell
python -m playwright show-trace <path-to-trace.zip>
```

The login used here is the public demo site's documented test account, not a
real account. Replace the base URL and credentials with values for an
authorized test environment when adapting this example.
