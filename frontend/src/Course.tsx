import { useState, type FormEvent, type ReactNode } from 'react';
import { en, label } from './en';
import { api, summary, workId, type Week } from './net';

export type Outline = Pick<Week, 'week' | 'title' | 'objectives'>;
export type Account = { name: string; teacher: boolean; csrf: string };

export function Brand() {
  return (
    <a className="brand" href="#course">
      <span className="brand-mark" aria-hidden="true">
        {'{ }'}
      </span>
      {en.brand}
    </a>
  );
}

export function SiteHeader({
  user,
  path,
  logout,
}: {
  user: Account | null;
  path: string;
  logout: () => void;
}) {
  return (
    <header className="site-header">
      <div className="container nav-row">
        <Brand />
        <nav className="top-links">
          <a
            href="#course"
            aria-current={path === 'course' ? 'page' : undefined}
          >
            {en.course}
          </a>
          <a
            href="#syllabus"
            aria-current={path === 'syllabus' ? 'page' : undefined}
          >
            {en.syllabus}
          </a>
          {user && (
            <a
              href="#progress"
              aria-current={path === 'progress' ? 'page' : undefined}
            >
              {en.progress}
            </a>
          )}
          {user?.teacher && (
            <a
              href="#teacher"
              aria-current={path === 'teacher' ? 'page' : undefined}
            >
              {en.teacher}
            </a>
          )}
          <a href="#faq">{en.faq}</a>
        </nav>
        <div className="account-links">
          {user ? (
            <>
              <span className="avatar" title={user.name}>
                {user.name[0].toUpperCase()}
              </span>
              <button onClick={logout}>{en.logout}</button>
            </>
          ) : (
            <a className="btn" href="#signin">
              {en.login}
            </a>
          )}
        </div>
      </div>
    </header>
  );
}

function AccessForm({
  register,
  allowed,
  done,
}: {
  register: boolean;
  allowed: boolean;
  done: (user: Account) => void;
}) {
  const [error, setError] = useState(''),
    [busy, setBusy] = useState(false);
  async function submit(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    const data = Object.fromEntries(new FormData(event.currentTarget));
    setError('');
    setBusy(true);
    try {
      done(
        await api('/auth/' + (register ? 'register' : 'login'), 'POST', data),
      );
    } catch (e) {
      setError(String(e));
    } finally {
      setBusy(false);
    }
  }
  return (
    <form onSubmit={submit} className="access-form">
      <h2>{register ? en.register : en.login}</h2>
      <label>
        {en.name}
        <input name="name" autoComplete="username" required />
      </label>
      <label>
        {en.password}
        <input
          name="password"
          type="password"
          autoComplete={register ? 'new-password' : 'current-password'}
          required
        />
      </label>
      {register && <p className="hint">{en.authHint}</p>}
      <button className="primary" disabled={busy}>
        {register ? en.register : en.login}
      </button>
      {allowed && (
        <a href={register ? '#signin' : '#register'}>
          {register ? en.login : en.register}
        </a>
      )}
      {error && <p role="alert">{error}</p>}
    </form>
  );
}

function Checklist({ title, items }: { title: string; items: string[] }) {
  return (
    <div>
      <h3>{title}</h3>
      <ul className="checklist">
        {items.map((item) => (
          <li key={item}>{item}</li>
        ))}
      </ul>
    </div>
  );
}

function Syllabus({
  outline,
  records,
}: {
  outline: Outline[];
  records?: Week[];
}) {
  return (
    <section id="syllabus" className="section container">
      <h2>{en.syllabus}</h2>
      <p className="section-note">{en.syllabusNote}</p>
      <div className="syllabus-columns">
        <div className="week-list">
          {outline.map((w, i) => {
            const result = records?.find((r) => r.week === w.week);
            return (
              <details className="week-panel" key={w.week} open={i === 0}>
                <summary>
                  <span>
                    <strong>
                      {en.week} {w.week} · {w.title}
                    </strong>
                    <span className="week-note">{w.objectives[0]}</span>
                  </span>
                </summary>
                <div className="week-works">
                  {(['lecture', 'practice', 'lab'] as const).map((kind) => {
                    const target =
                      kind === 'lecture'
                        ? 'lecture/' + w.week
                        : 'work/' + workId(w.week, kind);
                    const status =
                      kind === 'lecture'
                        ? result?.read
                          ? en.complete
                          : en.lesson
                        : result?.[kind] != null
                          ? result[kind] + '/' + (kind === 'lab' ? 20 : 10)
                          : (kind === 'lab' ? 20 : 10) +
                            ' ' +
                            en.points.toLowerCase();
                    return (
                      <a key={kind} href={'#' + target}>
                        <span className="work-type" aria-hidden="true">
                          {kind === 'lecture'
                            ? '▤'
                            : kind === 'practice'
                              ? '‹›'
                              : '⌘'}
                        </span>
                        {label(kind)}
                        <span className="work-status">{status}</span>
                      </a>
                    );
                  })}
                </div>
              </details>
            );
          })}
        </div>
        <aside className="includes">
          <h3>{en.assessment}</h3>
          <ul className="checklist">
            {[en.practiceWeight, en.labWeight, en.progressCount].map((s) => (
              <li key={s}>{s}</li>
            ))}
          </ul>
          <p className="hint">{en.bestGrade}</p>
        </aside>
      </div>
    </section>
  );
}

function Questions() {
  return (
    <section className="faq section container" id="faq">
      <h2>{en.faqTitle}</h2>
      <div>
        {[
          [en.faqExperience, en.faqExperienceAnswer],
          [en.faqInstall, en.faqInstallAnswer],
          [en.faqGrade, en.faqGradeAnswer],
        ].map(([q, a], i) => (
          <details key={q} open={i === 0}>
            <summary>{q}</summary>
            <p>{a}</p>
          </details>
        ))}
      </div>
    </section>
  );
}

export function CoursePage({
  outline,
  records,
  user,
  path,
  allowed,
  done,
}: {
  outline: Outline[];
  records: Week[];
  user: Account | null;
  path: string;
  allowed: boolean;
  done: (u: Account) => void;
}) {
  const next = records.find(
    (w) => !w.read || w.practice === null || w.lab === null,
  );
  const dest = next
    ? next.read
      ? 'work/' + workId(next.week, next.practice === null ? 'practice' : 'lab')
      : 'lecture/' + next.week
    : 'lecture/1';
  const showForm = !user && !['course', 'syllabus', 'faq'].includes(path);
  return (
    <main>
      <div className="intro-wrap">
        <div className="container intro-grid">
          <section className="hero-copy">
            <div className="breadcrumbs">
              <a href="#course">{en.courses}</a>
              <span>›</span>
              {en.programming}
            </div>
            <h1>
              {en.courseTitle}
              <br />
              <span>{en.courseSubtitle}</span>
            </h1>
            <p className="description">{en.courseDescription}</p>
            <div className="facts">
              <span>
                <i>✓</i>
                {en.beginner}
              </span>
              <span>
                <i>◷</i>
                {en.length}
              </span>
              <span>
                <i>▤</i>
                {en.gradedWorks}
              </span>
            </div>
            <a className="btn" href="#syllabus">
              {en.viewSyllabus}
              <span aria-hidden="true">↓</span>
            </a>
          </section>
          <aside className="course-card" id="access-card">
            <img
              className="study-photo"
              src="/images/python-study.webp"
              alt={en.photoAlt}
              width="1080"
              height="720"
            />
            <div className="card-content">
              {showForm ? (
                <AccessForm
                  key={path}
                  register={path === 'register' && allowed}
                  allowed={allowed}
                  done={done}
                />
              ) : (
                <>
                  <h2>{en.sessionCard}</h2>
                  {user && next && (
                    <p className="hint">
                      {en.nextWeek} · {en.week} {next.week}
                    </p>
                  )}
                  <div className="card-actions">
                    {user ? (
                      <>
                        <a className="btn primary" href={'#' + dest}>
                          {next ? en.next : en.reviewCourse}
                        </a>
                        <a className="btn" href="#progress">
                          {en.viewProgress}
                        </a>
                      </>
                    ) : (
                      <>
                        <a className="btn primary" href="#signin">
                          {en.login}
                        </a>
                        {allowed && (
                          <button
                            onClick={() => {
                              location.hash = 'register';
                            }}
                          >
                            {en.register}
                          </button>
                        )}
                      </>
                    )}
                  </div>
                  <div className="card-list">
                    <h3>{en.courseIncludes}</h3>
                    <ul className="checklist">
                      {[en.lectureCount, en.practiceCount, en.labCount].map(
                        (item) => (
                          <li key={item}>{item}</li>
                        ),
                      )}
                    </ul>
                  </div>
                </>
              )}
            </div>
          </aside>
          <section className="overview">
            <h2>{en.course}</h2>
            <div className="overview-columns">
              <Checklist
                title={en.outcomesTitle}
                items={[en.outcomeBasics, en.outcomeTesting, en.outcomeData]}
              />
              <Checklist
                title={en.formatTitle}
                items={[en.formatLessons, en.formatWork, en.formatFeedback]}
              />
            </div>
          </section>
        </div>
      </div>
      <Syllabus outline={outline} records={user ? records : undefined} />
      <Questions />
    </main>
  );
}

export function Progress({ records }: { records: Week[] }) {
  const s = summary(records);
  return (
    <main>
      <section className="inner-hero">
        <div className="container">
          <h1>{en.progress}</h1>
          <p>{en.progressIntro}</p>
        </div>
      </section>
      <div className="container stats">
        {[
          [en.lectures, s.read + '/15'],
          [en.assignmentCount, s.submitted + '/30'],
          [en.total, Number(s.score.toFixed(2)) + '/450'],
        ].map(([k, v]) => (
          <div className="card" key={k}>
            <small>{k}</small>
            <strong>{v}</strong>
          </div>
        ))}
      </div>
      <Syllabus outline={records} records={records} />
    </main>
  );
}

export function Interior({ children }: { children: ReactNode }) {
  return (
    <main className="container interior">
      <div className="breadcrumbs">
        <a href="#course">{en.course}</a>
        <span>›</span>
        {en.menu}
      </div>
      {children}
    </main>
  );
}
