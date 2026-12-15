import json
import os
from pathlib import Path
from urllib.parse import quote

import pytest
from playwright.sync_api import Browser, expect


# Change this term to search for a different job title.
SEARCH_QUERY = "Data Engineer"
# Store the browser session beside the tests; it can contain login cookies.
DEFAULT_STORAGE_STATE = (
    Path(__file__).resolve().parents[1] / "linkedin-state.json"
)
# Encode spaces and other special characters for use in the search URL.
JOB_SEARCH_URL = (
    "https://www.linkedin.com/jobs/search/?keywords="
    f"{quote(SEARCH_QUERY)}"
)


def test_linkedin_job_search(browser: Browser) -> None:
    # Allow a custom session file path while defaulting to the local project file.
    storage_state = Path(
        os.environ.get("LINKEDIN_STORAGE_STATE", str(DEFAULT_STORAGE_STATE))
    ).expanduser()
    # Fail early with guidance instead of launching a browser without a session.
    if not storage_state.is_file():
        raise FileNotFoundError(
            f"LinkedIn storage state not found: {storage_state}. "
            "Create it by signing in manually with Playwright codegen, or set "
            "LINKEDIN_STORAGE_STATE to an existing local state file."
        )

    # Create an isolated context that restores the saved LinkedIn session.
    context = browser.new_context(storage_state=str(storage_state))
    try:
        page = context.new_page()
        # Open the search results directly; wait for the initial HTML response.
        page.goto(JOB_SEARCH_URL, wait_until="domcontentloaded")

        # LinkedIn can redirect to its homepage when the session is no longer valid.
        if "/jobs/search" not in page.url:
            pytest.fail(
                "LinkedIn redirected the search to its homepage. The saved "
                "session may be expired, or guest search may be unavailable. "
                "Refresh linkedin-state.json by signing in manually."
            )

        # Wait for public job cards to appear before reading any results.
        job_cards = page.locator(".job-search-card")
        expect(job_cards.first).to_be_visible(timeout=15_000)

        # Read at most five cards and extract their title, company, and location.
        results = []
        #print(job_cards.count())
        for index in range(min(10, job_cards.count())):
            card = job_cards.nth(index)
            results.append(
                {
                    "title": card.locator(
                        ".base-search-card__title"
                    ).inner_text().strip(),
                    "company": card.locator(
                        ".base-search-card__subtitle"
                    ).inner_text().strip(),
                    "location": card.locator(
                        ".job-search-card__location"
                    ).inner_text().strip(),
                }
            )

        # Print structured output so the results are easy to read in the terminal.
        print(json.dumps(results, indent=2, ensure_ascii=False))
    finally:
        # Close the isolated context even if navigation or extraction fails.
        context.close()
