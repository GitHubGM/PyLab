import React, { useEffect, useState } from 'react';
import { createRoot } from 'react-dom/client';
import Markdown from 'react-markdown';
import highlight from 'rehype-highlight';
import 'highlight.js/styles/github.css';
import { api, errorKey, setCSRF, Week, workId, watchJob } from './net';
import { LanguageProvider, localizeContent, useLanguage, type ContentTranslations } from './i18n';
import {
  Brand,
  CoursePage,
  Interior,
  Progress,
  SiteHeader,
  type Account,
  type Outline,
} from './Course';
import { Output } from './Output';
import { Workspace } from './Workspace';
import { Admin } from './Admin';
import './style.css';

function LectureExample({
  week, code, stdin, busy, setBusy,
}: {
  week: number;
  code: string;
  stdin: string;
  busy: boolean;
  setBusy: (value: boolean) => void;
}) {
  const { t, label } = useLanguage();
  const [job, setJob] = useState<any>();
  const [error, setError] = useState('');

  async function run() {
    setBusy(true);
    setJob(undefined);
    setError('');
    try {
      const queued = await api('/work/' + workId(week, 'practice') + '/jobs', 'POST', {
        action: 'example',
        stdin,
        files: { 'main.py': code },
      });
      await watchJob(queued, setJob);
    } catch (e) {
      setError(errorKey(e));
    } finally {
      setBusy(false);
    }
  }

  return (
    <div className="lecture-example">
      <button disabled={busy} onClick={run}>{t.runExample}</button>
      {error ? <p role="alert">{label(error)}</p> : job && <Output job={job} />}
    </div>
  );
}

function Lecture({
  week,
  read,
  refresh,
}: {
  week: number;
  read: boolean;
  refresh: () => void;
}) {
  const { t, label, locale } = useLanguage();
  const [lesson, setLesson] = useState<{
    text: string;
    translations?: ContentTranslations<string>;
  }>({ text: '' });
  const [input, stdin] = useState(''),
    [busy, spin] = useState(false),
    [error, err] = useState('');
  useEffect(() => {
    let active = true;
    api('/lecture/' + week + '?translations=true')
      .then((d) => active && setLesson(d))
      .catch((e) => active && err(errorKey(e)));
    return () => { active = false; };
  }, [week]);
  const { lang, value: text } = localizeContent(locale, lesson.text, lesson.translations);
  const blocks = text.split(/(```python\s*\n[\s\S]*?\n```)/g);
  return (
    <>
      <small>
        {t.week} {week} / {t.lesson}
      </small>
      <label>
        {t.stdin}
        <input value={input} onChange={(e) => stdin(e.target.value)} />
      </label>
      <article className="prose lecture">
        {blocks.map((s, i) => (
          <React.Fragment key={i}>
            <div lang={lang}><Markdown rehypePlugins={[highlight]}>{s}</Markdown></div>
            {s.startsWith('```python') && (
              <LectureExample
                week={week}
                code={s.slice(s.indexOf('\n') + 1, -4)}
                stdin={input}
                busy={busy}
                setBusy={spin}
              />
            )}
          </React.Fragment>
        ))}
      </article>
      <button
        className="primary"
        disabled={read}
        onClick={() =>
          api('/lecture/' + week + '/read', 'POST')
            .then(refresh)
            .catch((e) => err(errorKey(e)))
        }
      >
        {read ? t.complete : t.read}
      </button>
      {error && <p role="alert">{label(error)}</p>}
    </>
  );
}

function App() {
  const { t, label } = useLanguage();
  const [user, setUser] = useState<Account | null>();
  const [path, route] = useState(location.hash.slice(1) || 'course');
  const [rows, setRows] = useState<Week[]>([]);
  const [outline, setOutline] = useState<Outline[]>([]);
  const [allowed, setAllowed] = useState(false);
  const [error, setError] = useState('');
  function signin(account: Account) {
    setCSRF(account.csrf);
    setUser(account);
    setError('');
    if (['#signin', '#register'].includes(location.hash))
      location.hash = 'course';
  }
  const refresh = () =>
    api('/course?translations=true')
      .then(setRows)
      .catch((e) => setError(errorKey(e)));
  useEffect(() => {
    api('/me')
      .then(signin)
      .catch(() => setUser(null));
    const change = () => route(location.hash.slice(1) || 'course');
    window.addEventListener('hashchange', change);
    return () => window.removeEventListener('hashchange', change);
  }, []);
  useEffect(() => {
    if (user !== null) return;
    let active = true;
    api('/settings?translations=true')
      .then((settings) => {
        if (!active) return;
        setAllowed(settings.registration);
        setOutline(settings.syllabus || []);
      })
      .catch((e) => active && setError(errorKey(e)));
    return () => {
      active = false;
    };
  }, [user]);
  useEffect(() => {
    if (!user) return;
    let active = true;
    api('/course?translations=true')
      .then((data) => {
        if (active) setRows(data);
      })
      .catch((e) => active && setError(errorKey(e)));
    return () => {
      active = false;
    };
  }, [user, path]);
  useEffect(() => {
    if (user === undefined) return;
    const section = ['syllabus', 'faq'].includes(path)
      ? path
      : !user && path !== 'course'
        ? 'access-card'
        : '';
    if (section) document.getElementById(section)?.scrollIntoView();
    else window.scrollTo(0, 0);
  }, [path, user, outline]);
  async function logout() {
    try {
      await api('/logout', 'POST');
      setCSRF('');
      setRows([]);
      setUser(null);
      setError('');
      location.hash = 'course';
    } catch (e) {
      setError(errorKey(e));
    }
  }
  if (user === undefined) return <p className="container loading">{t.load}</p>;
  return (
    <>
      <SiteHeader user={user} path={path} logout={logout} />
      {error && (
        <p role="alert" className="container">
          {label(error)}
        </p>
      )}
      {user && path.startsWith('work/') ? (
        <Interior>
          <Workspace key={path} id={path.slice(5)} />
        </Interior>
      ) : user && path.startsWith('lecture/') ? (
        <Interior>
          <Lecture
            key={path}
            week={Number(path.slice(8))}
            read={!!rows.find((w) => w.week === Number(path.slice(8)))?.read}
            refresh={refresh}
          />
        </Interior>
      ) : user?.teacher && path === 'teacher' ? (
        <Interior>
          <Admin />
        </Interior>
      ) : user && path === 'progress' ? (
        <Progress records={rows} />
      ) : (
        <CoursePage
          outline={user ? rows : outline}
          records={rows}
          user={user}
          path={path}
          allowed={allowed}
          done={signin}
        />
      )}
      <footer className="site-footer">
        <div className="container">
          <Brand />
          <span>{t.studio}</span>
          <a href="#syllabus">{t.syllabus}</a>
          <a href="#faq">{t.faq}</a>
        </div>
      </footer>
    </>
  );
}
createRoot(document.getElementById('root')!).render(
  <LanguageProvider><App /></LanguageProvider>,
);
