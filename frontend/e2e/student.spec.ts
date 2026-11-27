import { test, expect } from '@playwright/test';
import { en } from '../src/en';
test('register, read, install, run, check, submit and export the earned grade', async ({
  page,
}) => {
  const student = 'learner_' + Date.now(),
    password = 'Local-test-password-30';
  await page.goto('/');
  await page.getByRole('button', { name: en.register, exact: true }).click();
  await page.getByLabel(en.name, { exact: true }).fill(student);
  await page.getByLabel(en.password, { exact: true }).fill(password);
  await page.getByRole('button', { name: en.register, exact: true }).click();
  await page.getByRole('link', { name: en.next }).click();
  await page.getByRole('button', { name: en.read, exact: true }).click();
  await expect(
    page.getByRole('button', { name: en.complete, exact: true }),
  ).toBeDisabled();
  await page.goto('/#work/01-lab');
  await page.getByRole('button', { name: en.libraries, exact: true }).click();
  await page.getByLabel(en.exact).fill('rich');
  await page.getByRole('button', { name: en.install, exact: true }).click();
  await expect(
    page.getByRole('button', { name: en.uninstall, exact: true }),
  ).toBeVisible({ timeout: 300000 });
  await page.reload();
  await page.getByRole('button', { name: en.libraries, exact: true }).click();
  await expect(page.getByRole('button', { name: en.uninstall, exact: true })).toBeVisible();
  const separateWork = await page.request.get('/api/work/01-practice');
  expect((await separateWork.json()).packages).toEqual({});
  const requirements = await page.request.get('/api/work/01-lab/requirements');
  expect(await requirements.text()).toContain('rich==13.9.4');
  const code = [
    'from rich.text import Text',
    'def kilometres(metres):',
    '    return metres / 1000',
    'def fahrenheit(celsius):',
    '    return celsius * 9 / 5 + 32',
    'def duration_label(seconds):',
    "    return f'{seconds / 60:.2f} min'",
    "if __name__ == '__main__':",
    "    import errno",
    "    try:",
    "        open('/packages/site/volume-check.txt', 'w').close()",
    "    except OSError as exc:",
    "        assert exc.errno == errno.EROFS",
    "    else:",
    "        raise AssertionError('Package volume was writable')",
    "    print(Text('Library ready').plain)",
  ].join('\n');
  await page.locator('.monaco-editor .view-lines').first().click();
  await page.keyboard.press('ControlOrMeta+a');
  await page.keyboard.insertText(code);
  await page.getByRole('button', { name: en.run, exact: true }).click();
  const consolePanel = page
    .locator('section.card')
    .filter({ has: page.getByRole('heading', { name: en.console }) });
  await expect(
    consolePanel.getByText('Library ready', { exact: true }),
  ).toBeVisible();
  await page.getByRole('button', { name: en.check, exact: true }).click();
  await expect(consolePanel.locator('details')).toHaveCount(6, {
    timeout: 120000,
  });
  await page.getByRole('button', { name: en.submit, exact: true }).click();
  await expect(
    consolePanel.getByText('20 ' + en.points, { exact: true }),
  ).toBeVisible({ timeout: 180000 });
  await page.getByRole('link', { name: en.progress }).click();
  await expect(page.getByText('20/450', { exact: true })).toBeVisible();
  await page.getByRole('button', { name: en.logout }).click();
  await page.getByLabel(en.name, { exact: true }).fill('teacher');
  await page
    .getByLabel(en.password, { exact: true })
    .fill(process.env.TEACHER_PASSWORD!);
  await page.getByRole('button', { name: en.login, exact: true }).click();
  await page.getByRole('link', { name: en.teacher }).click();
  await expect(
    page.getByRole('row').filter({ hasText: student }),
  ).toContainText('20');
  const response = await page.request.get('/api/admin/gradebook');
  expect(response.ok()).toBeTruthy();
  const record = (await response.text())
    .split(/\r?\n/)
    .find((line) => line.startsWith(student + ','));
  expect(record?.split(',')[2]).toEqual('20.0');
});
