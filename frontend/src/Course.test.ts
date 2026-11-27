import { createElement } from 'react';
import { renderToStaticMarkup } from 'react-dom/server';
import { expect, it } from 'vitest';
import { CoursePage, type Account } from './Course';
import { en } from './en';

const outline = [
  { week: 1, title: 'Python basics', objectives: ['Calculate a result'] },
];
const records = [{ ...outline[0], read: true, practice: null, lab: null }];
function render(user: Account | null, allowed = true) {
  return renderToStaticMarkup(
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
