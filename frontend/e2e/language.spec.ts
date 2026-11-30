import { expect, test } from '@playwright/test';
import { en } from '../src/en';
import { kk } from '../src/kk';
import { ru } from '../src/ru';

test('language switches on mobile, preserves form input, and survives reload', async ({ page }) => {
  await page.setViewportSize({ width: 390, height: 844 });
  await page.route('**/api/me', route =>
    route.fulfill({ status: 401, json: { detail: 'sign_in_required' } }),
  );
  await page.route('**/api/settings?translations=true', route =>
    route.fulfill({ json: { registration: true, syllabus: [] } }),
  );
  await page.route('**/api/auth/login', route =>
    route.fulfill({ status: 401, json: { detail: 'login_failed' } }),
  );
  await page.goto('/#signin');
  await expect(page).toHaveTitle('KodDapter');
  await page.getByLabel(en.name, { exact: true }).fill('learner');
  await page.getByLabel(en.password, { exact: true }).fill('test-password');
  await page.getByRole('button', { name: en.login, exact: true }).click();
  await expect(page.getByRole('alert')).toHaveText(en.login_failed);

  await page.getByRole('combobox', { name: en.language }).selectOption('kk');
  await expect(page.locator('html')).toHaveAttribute('lang', 'kk');
  await expect(page.getByLabel(kk.name, { exact: true })).toHaveValue('learner');
  await expect(page.getByRole('alert')).toHaveText(kk.login_failed);

  await page.getByRole('combobox', { name: kk.language }).selectOption('ru');
  await page.reload();
  await expect(page).toHaveURL(/#signin$/);
  await expect(page.locator('html')).toHaveAttribute('lang', 'ru');
  await expect(page.getByRole('heading', { name: ru.login, exact: true })).toBeVisible();
  const selector = page.getByRole('combobox', { name: ru.language });
  await expect(selector).toHaveValue('ru');
  await selector.selectOption('en');
  await expect(page.getByRole('heading', { name: en.login, exact: true })).toBeVisible();
});

test('teacher can switch language while editing a student account form', async ({ page }) => {
  await page.route('**/api/me', route =>
    route.fulfill({ json: { name: 'teacher', teacher: true, csrf: 'test-token' } }),
  );
  await page.route('**/api/course?translations=true', route => route.fulfill({ json: [] }));
  await page.route('**/api/admin?*', route =>
    route.fulfill({ json: { jobs: [], students: [], registration: true } }),
  );
  await page.goto('/#teacher');
  await page.getByRole('button', { name: en.students, exact: true }).click();
  await page.getByLabel(en.name, { exact: true }).fill('new-student');
  await page.getByRole('combobox', { name: en.language }).selectOption('kk');
  await expect(page.getByRole('heading', { name: kk.teacher })).toBeVisible();
  await expect(page.getByRole('heading', { name: kk.students })).toBeVisible();
  await expect(page.getByLabel(kk.name, { exact: true })).toHaveValue('new-student');
});

test('student keeps workspace files, tab and input when the language changes', async ({ page }) => {
  await page.route('**/api/me', route =>
    route.fulfill({ json: { name: 'student', teacher: false, csrf: 'test-token' } }),
  );
  await page.route('**/api/course?translations=true', route => route.fulfill({ json: [] }));
  await page.route('**/api/work/01-lab/history', route => route.fulfill({ json: [{
    id: 3, score: 15, created: '2026-08-01T09:00:00Z',
    result: { status: 'ok', tests: [
      { category: 'Distance', name: 'Known distance', visibility: 'public', passed: true, status: 'ok' },
      { category: 'Distance', visibility: 'hidden', passed: true, status: 'passed' },
    ], test_labels: {
      'Known distance': { ru: 'Известное расстояние', kk: 'Белгілі қашықтық' },
      Distance: { ru: 'Расстояние', kk: 'Қашықтық' },
    } },
  }] }));
  await page.route('**/api/work/01-lab?translations=true', route => route.fulfill({
    json: {
      revision: 1, files: { 'main.py': 'print(42)', 'notes.txt': 'Keep this text' }, task: 'Run this file.',
      translations: { kk: 'Осы файлды іске қосыңыз.', ru: 'Запустите этот файл.' },
    },
  }));
  await page.goto('/#work/01-lab');
  await page.getByRole('button', { name: 'notes.txt' }).click();
  await page.getByLabel(en.stdin).fill('42');
  await page.getByRole('combobox', { name: en.language }).selectOption('kk');
  await expect(page.getByText('Осы файлды іске қосыңыз.')).toBeVisible();
  await page.getByRole('combobox', { name: kk.language }).selectOption('en');
  await page.getByRole('button', { name: en.history }).click();
  await page.locator('summary').filter({ hasText: '#3' }).click();
  await page.getByRole('combobox', { name: en.language }).selectOption('ru');
  await expect(page).toHaveURL(/#work\/01-lab$/);
  await expect(page.getByRole('button', { name: 'notes.txt' })).toHaveAttribute('aria-pressed', 'true');
  await expect(page.getByLabel(ru.stdin)).toHaveValue('42');
  await expect(page.getByText('Известное расстояние', {exact: true})).toBeVisible();
  await expect(page.getByText('Расстояние', {exact: true})).toBeVisible();
  await expect(page.getByRole('button', { name: ru.run, exact: true })).toBeVisible();
});

test('syllabus and lecture switch languages while runnable Python stays identical', async ({ page }) => {
  const code = "print('North gate')";
  const heading = { en: 'Temperature readings', kk: 'Температура көрсеткіштері', ru: 'Показания температуры' };
  const objective = { en: 'Convert temperatures', kk: 'Температураны түрлендіру', ru: 'Преобразовать температуру' };
  const text = (title: string) => '# ' + title + '\n\n```python\n' + code + '\n```\n';
  await page.route('**/api/me', route => route.fulfill({ json: {name: 'student', teacher: false, csrf: 'test'} }));
  await page.route('**/api/course?translations=true', route => route.fulfill({ json: [{
    week: 1, read: false, practice: null, lab: null, title: heading.en, objectives: [objective.en],
    translations: { kk: {title: heading.kk, objectives: [objective.kk]}, ru: {title: heading.ru, objectives: [objective.ru]} },
  }] }));
  await page.route('**/api/lecture/1?translations=true', route => route.fulfill({ json: {
    text: text(heading.en), translations: {kk: text(heading.kk), ru: text(heading.ru)},
  } }));
  await page.route('**/api/work/01-practice/jobs', route =>
    route.fulfill({ json: {id: 7, status: 'done', result: {status: 'ok', out: 'North gate'}} }),
  );
  await page.goto('/#syllabus');
  await page.getByRole('combobox', { name: en.language }).selectOption('kk');
  await expect(page.getByText(heading.kk, {exact: true})).toBeVisible();
  await expect(page.getByText(objective.kk, {exact: true})).toBeVisible();
  await page.locator('.week-works a[href="#lecture/1"]').click();
  await expect(page.getByRole('heading', {name: heading.kk})).toBeVisible();
  await page.getByRole('combobox', { name: kk.language }).selectOption('ru');
  await expect(page.getByRole('heading', {name: heading.ru})).toBeVisible();
  const sent = page.waitForRequest(request => request.url().endsWith('/work/01-practice/jobs'));
  await page.getByRole('button', {name: ru.runExample}).click();
  expect((await sent).postDataJSON().files['main.py']).toBe(code);
});
