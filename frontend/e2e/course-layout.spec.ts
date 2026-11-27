import { expect, test } from '@playwright/test';
import { en } from '../src/en';

for (const width of [390, 1440]) {
  test(`course layout and syllabus navigation at ${width}px`, async ({
    page,
  }) => {
    await page.setViewportSize({ width, height: 900 });
    await page.goto('/');
    const hero = page.locator('.hero-copy');
    const card = page.locator('.course-card');
    await expect(card.getByRole('img', { name: en.photoAlt })).toBeVisible();
    await expect(page.locator('.week-panel')).toHaveCount(15);
    const headingBox = (await hero.boundingBox())!;
    const cardBox = (await card.boundingBox())!;
    if (width === 390) {
      expect(cardBox.y).toBeGreaterThanOrEqual(
        headingBox.y + headingBox.height - 1,
      );
    } else {
      expect(cardBox.x).toBeGreaterThan(headingBox.x + headingBox.width);
    }
    expect(
      await page.evaluate(() => document.documentElement.scrollWidth),
    ).toBeLessThanOrEqual(width);
    await hero.getByRole('link', { name: en.viewSyllabus }).click();
    const week = page.locator('.week-panel').nth(1);
    await week.locator('summary').click();
    await expect(week.locator('a[href="#work/02-lab"]')).toBeVisible();
  });
}
