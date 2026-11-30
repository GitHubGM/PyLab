import { useState, type FormEvent, type ReactNode } from 'react';
import { isLocale, languages, localizeContent, useLanguage } from './i18n';
import { api, errorKey, summary, workId, type Week, type WeekOutline } from './net';

export type Outline = WeekOutline;
export type Account = { name: string; teacher: boolean; csrf: string };

export function Brand() {
  const { t } = useLanguage();
  return (
    <a className="brand" href="#course">
      <span className="brand-mark" aria-hidden="true">
        {'{ }'}
      </span>
      {t.brand}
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
  const { t, locale, setLocale } = useLanguage();
  return (
    <header className="site-header">
      <div className="container nav-row">
        <Brand />
        <nav className="top-links">
          <a
            href="#course"
            aria-current={path === 'course' ? 'page' : undefined}
          >
            {t.course}
          </a>
          <a
            href="#syllabus"
            aria-current={path === 'syllabus' ? 'page' : undefined}
          >
            {t.syllabus}
          </a>
          {user && (
            <a
              href="#progress"
              aria-current={path === 'progress' ? 'page' : undefined}
            >
              {t.progress}
            </a>
          )}
          {user?.teacher && (
            <a
              href="#teacher"
              aria-current={path === 'teacher' ? 'page' : undefined}
            >
              {t.teacher}
            </a>
          )}
          <a href="#faq">{t.faq}</a>
        </nav>
        <div className="account-links">
          <select
            className="language-select"
            aria-label={t.language}
            title={t.language}
            value={locale}
            onChange={(event) => {
              const value = event.currentTarget.value;
              if (isLocale(value)) setLocale(value);
            }}
          >
            {Object.entries(languages).map(([code, name]) => (
              <option key={code} value={code} lang={code}>
                {name}
              </option>
            ))}
          </select>
          {user ? (
            <>
              <span className="avatar" title={user.name}>
                {user.name[0].toUpperCase()}
              </span>
              <button onClick={logout}>{t.logout}</button>
            </>
          ) : (
            <a className="btn" href="#signin">
              {t.login}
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
  const { t, label } = useLanguage();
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
      setError(errorKey(e));
    } finally {
      setBusy(false);
    }
  }
  return (
    <form onSubmit={submit} className="access-form">
      <h2>{register ? t.register : t.login}</h2>
      <label>
        {t.name}
        <input name="name" autoComplete="username" required />
      </label>
      <label>
        {t.password}
        <input
          name="password"
          type="password"
          autoComplete={register ? 'new-password' : 'current-password'}
          required
        />
      </label>
      {register && <p className="hint">{t.authHint}</p>}
      <button className="primary" disabled={busy}>
        {register ? t.register : t.login}
      </button>
      {allowed && (
        <a href={register ? '#signin' : '#register'}>
          {register ? t.login : t.register}
        </a>
      )}
      {error && <p role="alert">{label(error)}</p>}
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
  const { t, label, locale } = useLanguage();
  return (
    <section id="syllabus" className="section container">
      <h2>{t.syllabus}</h2>
      <p className="section-note">
        {t.syllabusNote}
      </p>
      <div className="syllabus-columns">
        <div className="week-list">
          {outline.map((w, i) => {
            const result = records?.find((r) => r.week === w.week);
            const { lang, value: description } = localizeContent(
              locale, { title: w.title, objectives: w.objectives }, w.translations,
            );
            return (
              <details className="week-panel" key={w.week} open={i === 0}>
                <summary>
                  <span>
                    <strong>
                      {t.week} {w.week} · <span lang={lang}>{description.title}</span>
                    </strong>
                    <span className="week-note" lang={lang}>
                      {description.objectives[0]}
                    </span>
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
                          ? t.complete
                          : t.lesson
                        : result?.[kind] != null
                          ? result[kind].toLocaleString(locale) +
                            '/' +
                            (kind === 'lab' ? 20 : 10)
                          : t.points + ' · ' + (kind === 'lab' ? 20 : 10);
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
          <h3>{t.assessment}</h3>
          <ul className="checklist">
            {[t.practiceWeight, t.labWeight, t.progressCount].map((s) => (
              <li key={s}>{s}</li>
            ))}
          </ul>
          <p className="hint">{t.bestGrade}</p>
        </aside>
      </div>
    </section>
  );
}

function Questions() {
  const { t } = useLanguage();
  return (
    <section className="faq section container" id="faq">
      <h2>{t.faqTitle}</h2>
      <div>
        {[
          [t.faqExperience, t.faqExperienceAnswer],
          [t.faqInstall, t.faqInstallAnswer],
          [t.faqGrade, t.faqGradeAnswer],
        ].map(([q, a], i) => (
          <details key={i} open={i === 0}>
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
  const { t } = useLanguage();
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
              <a href="#course">{t.courses}</a>
              <span>›</span>
              {t.programming}
            </div>
            <h1>
              {t.courseTitle}
              <br />
              <span>{t.courseSubtitle}</span>
            </h1>
            <p className="description">{t.courseDescription}</p>
            <div className="facts">
              <span>
                <i>✓</i>
                {t.beginner}
              </span>
              <span>
                <i>◷</i>
                {t.length}
              </span>
              <span>
                <i>▤</i>
                {t.gradedWorks}
              </span>
            </div>
            <a className="btn" href="#syllabus">
              {t.viewSyllabus}
              <span aria-hidden="true">↓</span>
            </a>
          </section>
          <aside className="course-card" id="access-card">
            <img
              className="study-photo"
              src="/images/python-study.webp"
              alt={t.photoAlt}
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
                  <h2>{t.sessionCard}</h2>
                  {user && next && (
                    <p className="hint">
                      {t.nextWeek} · {t.week} {next.week}
                    </p>
                  )}
                  <div className="card-actions">
                    {user ? (
                      <>
                        <a className="btn primary" href={'#' + dest}>
                          {next ? t.next : t.reviewCourse}
                        </a>
                        <a className="btn" href="#progress">
                          {t.viewProgress}
                        </a>
                      </>
                    ) : (
                      <>
                        <a className="btn primary" href="#signin">
                          {t.login}
                        </a>
                        {allowed && (
                          <button
                            onClick={() => {
                              location.hash = 'register';
                            }}
                          >
                            {t.register}
                          </button>
                        )}
                      </>
                    )}
                  </div>
                  <div className="card-list">
                    <h3>{t.courseIncludes}</h3>
                    <ul className="checklist">
                      {[t.lectureCount, t.practiceCount, t.labCount].map(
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
            <h2>{t.course}</h2>
            <div className="overview-columns">
              <Checklist
                title={t.outcomesTitle}
                items={[t.outcomeBasics, t.outcomeTesting, t.outcomeData]}
              />
              <Checklist
                title={t.formatTitle}
                items={[t.formatLessons, t.formatWork, t.formatFeedback]}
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
  const { t, locale } = useLanguage();
  const s = summary(records);
  return (
    <main>
      <section className="inner-hero">
        <div className="container">
          <h1>{t.progress}</h1>
          <p>{t.progressIntro}</p>
        </div>
      </section>
      <div className="container stats">
        {[
          [t.lectures, s.read + '/15'],
          [t.assignmentCount, s.submitted + '/30'],
          [
            t.total,
            s.score.toLocaleString(locale, { maximumFractionDigits: 2 }) + '/450',
          ],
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
  const { t } = useLanguage();
  return (
    <main className="container interior">
      <div className="breadcrumbs">
        <a href="#course">{t.course}</a>
        <span>›</span>
        {t.menu}
      </div>
      {children}
    </main>
  );
}
