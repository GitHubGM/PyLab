import { createElement, type ReactElement } from 'react';
import { renderToStaticMarkup } from 'react-dom/server';
import { afterEach, expect, it, vi } from 'vitest';
import { CoursePage, SiteHeader, type Account } from './Course';
import { en } from './en';
import { kk } from './kk';
import { ru } from './ru';
import { LanguageProvider, languages } from './i18n';

afterEach(() => vi.unstubAllGlobals());

const outline = [
  { week: 1, title: 'Python basics', objectives: ['Calculate a result'] },
];
const records = [{ ...outline[0], read: true, practice: null, lab: null }];
function withLanguage(element: ReactElement) {
  return renderToStaticMarkup(createElement(LanguageProvider, null, element));
}

function render(user: Account | null, allowed = true) {
  return withLanguage(
    createElement(CoursePage, {
      outline,
      records: user ? records : [],
      user,
      path: 'course',
      allowed,
      done: () => {},
    }),
  );
}

it('shows the public syllabus when self-registration is disabled', () => {
  const html = render(null, false);
  expect(html).toContain(outline[0].title);
  expect(html).toContain('href="#signin"');
  expect(html).not.toContain(en.register);
});

it('links the signed-in learner to their next unfinished work', () => {
  const html = render({ name: 'demo', csrf: '', teacher: false });
  expect(html).toContain('class="btn primary" href="#work/01-practice"');
  expect(html).toContain(en.next);
});

it.each([['kk', kk], ['ru', ru], ['unknown', en]] as const)(
  'renders the course using the stored language %s', (locale, messages) => {
    vi.stubGlobal('window', { localStorage: { getItem: () => locale } });
    const html = render(null);
    expect(html).toContain(messages.courseTitle);
    expect(html).toContain(messages.login);
    expect(html).toContain(messages.faqGradeAnswer);
  },
);

it.each([null, { name: 'teacher', csrf: '', teacher: true }])(
  'offers all three interface languages in the shared header (account: %j)',
  (user) => {
    const html = withLanguage(
      createElement(SiteHeader, { user, path: 'course', logout: () => {} }),
    );
    expect(html).toContain('KodDapter');
    expect(html).toContain(`aria-label="${en.language}"`);
    for (const [code, name] of Object.entries(languages)) {
      expect(html).toContain(`value="${code}"`);
      expect(html).toContain(name);
    }
  },
);
