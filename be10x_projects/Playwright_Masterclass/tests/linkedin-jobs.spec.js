const { test } = require('@playwright/test');

test.use({
  storageState: 'linkedin-state.json',
});

test('LinkedIn job search demo', async ({ page }) => {
  await page.goto('https://www.linkedin.com/jobs');

  await page.locator('input[aria-label*="Search by title"]').fill('Frontend Engineer');
  await page.keyboard.press('Enter');
// 
  await page.waitForTimeout(5000);

  const jobs = page.locator('.job-card-container');
  const count = await jobs.count();

  const results = [];

  for (let i = 0; i < Math.min(5, count); i++) {
    await jobs.nth(i).click();
    await page.waitForTimeout(3000);

    const title = await page.locator('h1').first().textContent().catch(() => '');
    const company = await page.locator('.job-details-jobs-unified-top-card__company-name').textContent().catch(() => '');
    const description = await page.locator('.jobs-description-content__text').textContent().catch(() => '');

    results.push({
     title: title?.trim(),
      company: company?.trim(),
      description: description?.trim().slice(0, 500),
    });
  }

  console.table(results);
});
