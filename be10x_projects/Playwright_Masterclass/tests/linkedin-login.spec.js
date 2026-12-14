const { test } = require('@playwright/test');

test('Login to LinkedIn manually and save session', async ({ page }) => {
  await page.goto('https://www.linkedin.com/login');

  console.log('Login manually, then click Resume in Playwright Inspector.');

  await page.pause();

  await page.context().storageState({ path: 'linkedin-state.json' });
});
