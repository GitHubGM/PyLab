import { expect, test } from '@playwright/test';
import { en } from '../src/en';

test('lecture runs show results and request errors under their own Run buttons', async ({ page }) => {
  const programs = ["print(input())", "print(2 + 2)"];
  const lecture = programs.map(code => '```python\n' + code + '\n```').join('\n\nNext example\n\n');
  await page.route('**/api/me', route => route.fulfill({
    json: { name: 'student', teacher: false, csrf: 'test' },
  }));
  await page.route('**/api/course?translations=true', route => route.fulfill({ json: [] }));
  await page.route('**/api/lecture/1?translations=true', route => route.fulfill({ json: { text: lecture } }));
  await page.route('**/api/work/01-practice/jobs', route => {
    const { files, stdin } = route.request().postDataJSON();
    if (stdin === 'simulate error') {
      return route.fulfill({ status: 429, json: { detail: 'queue_full' } });
    }
    const out = files['main.py'] === programs[0] ? stdin : '4';
    return route.fulfill({ json: { status: 'done', result: { status: 'ok', out } } });
  });

  await page.goto('/#lecture/1');
  const examples = page.locator('.lecture-example');
  const first = examples.nth(0);
  const second = examples.nth(1);
  const run = { name: en.runExample };
  const input = page.getByLabel(en.stdin);
  await input.fill('first result');
  await first.getByRole('button', run).click();
  await expect(first.locator('button ~ * pre')).toHaveText('first result');

  await second.getByRole('button', run).click();
  await expect(second.locator('button ~ * pre')).toHaveText('4');
  await expect(first.locator('button ~ * pre')).toHaveText('first result');

  await input.fill('simulate error');
  await first.getByRole('button', run).click();
  await expect(first.getByRole('alert')).toHaveText(en.queue_full);
  await expect(second.locator('button ~ * pre')).toHaveText('4');

  await input.fill('new result');
  await first.getByRole('button', run).click();
  await expect(first.locator('button ~ * pre')).toHaveText('new result');
  await expect(first.getByRole('alert')).toHaveCount(0);
  await expect(second.locator('button ~ * pre')).toHaveText('4');
});
