import React, { useEffect, useState } from 'react';
import { createRoot } from 'react-dom/client';
import Markdown from 'react-markdown';
import highlight from 'rehype-highlight';
import 'highlight.js/styles/github.css';
import { api, setCSRF, Week, workId, watchJob } from './net';
import { en } from './en';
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
function Lecture({
  week,
  read,
  refresh,
}: {
  week: number;
  read: boolean;
  refresh: () => void;
}) {
  const [text, body] = useState(''),
    [input, stdin] = useState(''),
    [job, out] = useState<any>(),
    [busy, spin] = useState(false),
    [error, err] = useState('');
  useEffect(() => {
    api('/lecture/' + week)
      .then((d) => body(d.text))
      .catch((e) => err(String(e)));
  }, [week]);
  const blocks = text.split(/(```python\s*\n[\s\S]*?\n```)/g);
  return (
    <>
      <small>
        {en.week} {week} / {en.lesson}
      </small>
      <label>
        {en.stdin}
        <input value={input} onChange={(e) => stdin(e.target.value)} />
      </label>
      <article className="prose lecture">
        {blocks.map((s, i) => (
          <React.Fragment key={i}>
            <Markdown rehypePlugins={[highlight]}>{s}</Markdown>
            {s.startsWith('```python') && (
              <button
                disabled={busy}
                onClick={async () => {
                  spin(true);
                  try {
                    const j = await api(
                      '/work/' + workId(week, 'practice') + '/jobs',
                      'POST',
                      {
                        action: 'example',
                        stdin: input,
                        files: { 'main.py': s.slice(s.indexOf('\n') + 1, -4) },
                      },
                    );
                    await watchJob(j, out);
                  } catch (e) {
                    err(String(e));
                  } finally {
                    spin(false);
                  }
                }}
              >
                {en.runExample}
              </button>
            )}
          </React.Fragment>
        ))}
      </article>
      {job && <Output job={job} />}
      <button
        className="primary"
        disabled={read}
        onClick={() =>
          api('/lecture/' + week + '/read', 'POST')
            .then(refresh)
            .catch((e) => err(String(e)))
        }
      >
        {read ? en.complete : en.read}
      </button>
      {error && <p role="alert">{error}</p>}
    </>
  );
}

function App() {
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
    api('/course')
      .then(setRows)
      .catch((e) => setError(String(e)));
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
    api('/settings')
      .then((settings) => {
        if (!active) return;
        setAllowed(settings.registration);
        setOutline(settings.syllabus || []);
      })
      .catch((e) => active && setError(String(e)));
    return () => {
      active = false;
    };
  }, [user]);
  useEffect(() => {
    if (!user) return;
    let active = true;
    api('/course')
      .then((data) => {
        if (active) setRows(data);
      })
      .catch((e) => active && setError(String(e)));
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
      setError(String(e));
    }
  }
  if (user === undefined) return <p className="container loading">{en.load}</p>;
  return (
    <>
      <SiteHeader user={user} path={path} logout={logout} />
      {error && (
        <p role="alert" className="container">
          {error}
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
          <span>{en.studio}</span>
          <a href="#syllabus">{en.syllabus}</a>
          <a href="#faq">{en.faq}</a>
        </div>
      </footer>
    </>
  );
}
createRoot(document.getElementById('root')!).render(<App />);
