import { useEffect, useRef, useState } from 'react';
import Editor, { loader } from '@monaco-editor/react';
import * as monaco from 'monaco-editor/esm/vs/editor/editor.api';
import 'monaco-editor/esm/vs/basic-languages/python/python.contribution';
import EditorWorker from 'monaco-editor/esm/vs/editor/editor.worker?worker';
import Markdown from 'react-markdown';
import { api, errorKey, watchJob } from './net';
import { localizeContent, useLanguage } from './i18n';
import { Output } from './Output';
import { Libraries } from './Libraries';
(
  self as typeof self & { MonacoEnvironment: { getWorker: () => Worker } }
).MonacoEnvironment = { getWorker: () => new EditorWorker() };
loader.config({ monaco: monaco as any });
export function Workspace({ id }: { id: string }) {
  const { t, label, locale } = useLanguage();
  const [data, setData] = useState<any>(),
    [files, setFiles] = useState<Record<string, string>>({}),
    [active, tab] = useState('main.py'),
    [section, select] = useState('task'),
    [input, stdin] = useState(''),
    [job, output] = useState<any>(),
    [busy, spin] = useState(false),
    [history, log] = useState<any[]>([]),
    [error, err] = useState(''),
    [state, status] = useState('saved'),
    [newName, name] = useState('');
  const rev = useRef(0),
    latest = useRef(files),
    persisted = useRef(files),
    chain = useRef(Promise.resolve()),
    conflicted = useRef(false);
  function flush() {
    const save = async () => {
      if (conflicted.current) return;
      const f = latest.current;
      if (f === persisted.current) return;
      status('saving');
      try {
        const r = await api('/work/' + id, 'PUT', {
          revision: rev.current,
          files: f,
        });
        rev.current = r.revision;
        persisted.current = f;
        if (latest.current === f) status('saved');
      } catch (e) {
        err(errorKey(e));
        conflicted.current = true;
        status('failed');
        throw e;
      }
    };
    chain.current = chain.current.catch(() => {}).then(save);
    return chain.current;
  }
  useEffect(() => {
    let alive = true;
    api('/work/' + id + '?translations=true')
      .then((d) => {
        if (!alive) return;
        rev.current = d.revision;
        latest.current = persisted.current = d.files;
        setData(d);
        setFiles(d.files);
      })
      .catch((e) => err(errorKey(e)));
    api('/work/' + id + '/history')
      .then((h) => alive && log(h))
      .catch((e) => err(errorKey(e)));
    return () => {
      alive = false;
      void flush().catch(() => {});
    };
  }, [id]);
  useEffect(() => {
    const timer = setTimeout(() => void flush().catch(() => {}), 550);
    return () => clearTimeout(timer);
  }, [files]);
  function edit(f: Record<string, string>) {
    latest.current = f;
    setFiles(f);
    status('saving');
  }
  async function action(a: string) {
    spin(true);
    err('');
    try {
      await flush();
      if (conflicted.current) {
        err('conflict');
        return;
      }
      if (a === 'reset') {
        if (!confirm(t.resetAsk)) return;
        const d = await api('/work/' + id, 'PUT', {
          revision: rev.current,
          reset: true,
        });
        rev.current = d.revision;
        latest.current = persisted.current = d.files;
        setFiles(d.files);
        tab('main.py');
        status('saved');
        return;
      }
      const j = await api('/work/' + id + '/jobs', 'POST', {
        action: a,
        files: latest.current,
        stdin: input,
      });
      await watchJob(j, output);
      if (a === 'submit') log(await api('/work/' + id + '/history'));
    } catch (e) {
      err(errorKey(e));
    } finally {
      spin(false);
    }
  }
  const task = localizeContent<string>(locale, data?.task ?? '', data?.translations);
  return (
    <>
      <small>
        {t.week} {Number(id.slice(0, 2))} / {label(id.slice(3))}
      </small>
      <h1>
        {label(id.slice(3))} <span className="light">{t.editor}</span>
      </h1>
      {error && <p role="alert">{label(error)}</p>}
      {!data ? (
        <p>{t.load}</p>
      ) : (
        <>
          <nav className="tabs">
            {['task', 'libraries', 'history'].map((s) => (
              <button
                key={s}
                aria-pressed={s === section}
                onClick={() => select(s)}
              >
                {label(s)}
              </button>
            ))}
          </nav>
          {section === 'task' ? (
            <article className="card prose">
              <div lang={task.lang}>
                <Markdown>{task.value}</Markdown>
              </div>
              <small>
                {data.deadline
                  ? t.deadline +
                    ' ' +
                    new Date(data.deadline).toLocaleString(locale) +
                    ' · ' +
                    t.penalty +
                    ' ' +
                    data.penalty.toLocaleString(locale)
                  : t.noDeadline}
              </small>
            </article>
          ) : section === 'libraries' ? (
            <Libraries id={id} />
          ) : (
            <section className="card">
              {history.length
                ? history.map((j) => (
                    <details key={j.id}>
                      <summary>
                        #{j.id} · {new Date(j.created).toLocaleString(locale)} ·{' '}
                        {j.score?.toLocaleString(locale) ?? label(j.status)}
                      </summary>
                      <Output job={j} />
                      <button
                        onClick={() =>
                          api('/jobs/' + j.id)
                            .then((v) =>
                              output({
                                ...v,
                                result: {
                                  out: Object.entries(v.snapshot)
                                    .map(([n, s]) => n + '\n' + s)
                                    .join('\n\n'),
                                },
                              }),
                            )
                            .catch((e) => err(errorKey(e)))
                        }
                      >
                        {t.snapshot}
                      </button>
                    </details>
                  ))
                : t.emptyHistory}
            </section>
          )}
          <section className="card">
            <div className="row">
              <h2>{t.editor}</h2>
              <small>{label(state)}</small>
            </div>
            <div className="tools">
              {Object.keys(files).map((n) => (
                <button
                  key={n}
                  aria-pressed={active === n}
                  onClick={() => tab(n)}
                >
                  {n}
                </button>
              ))}
              <input
                aria-label={t.fileName}
                placeholder={t.fileName}
                value={newName}
                onChange={(e) => name(e.target.value)}
              />
              <button
                onClick={() => {
                  if (
                    !/^[A-Za-z][A-Za-z0-9_]{0,44}\.(py|csv|json|txt)$/.test(
                      newName,
                    ) ||
                    newName in files
                  )
                    return err('fileError');
                  edit({ ...files, [newName]: '' });
                  tab(newName);
                  name('');
                }}
              >
                {t.addFile}
              </button>
              {active !== 'main.py' && (
                <button
                  onClick={() => {
                    if (confirm(t.removeAsk)) {
                      const f = { ...files };
                      delete f[active];
                      edit(f);
                      tab('main.py');
                    }
                  }}
                >
                  {t.removeFile}
                </button>
              )}
            </div>
            <Editor
              height="350px"
              loading={t.load}
              path={id + '/' + active}
              language={
                active.endsWith('.py')
                  ? 'python'
                  : active.endsWith('.json')
                    ? 'json'
                    : 'plaintext'
              }
              value={files[active] ?? ''}
              onChange={(v) => {
                if (v !== files[active])
                  edit({ ...latest.current, [active]: v ?? '' });
              }}
              options={{
                ariaLabel: t.editor,
                minimap: { enabled: false },
                fontSize: 15,
                automaticLayout: true,
                scrollBeyondLastLine: false,
              }}
            />
            <label>
              {t.stdin}
              <textarea value={input} onChange={(e) => stdin(e.target.value)} />
            </label>
            <div className="tools">
              {['run', 'check', 'submit', 'reset'].map((a) => (
                <button
                  className={a === 'submit' ? 'primary' : ''}
                  disabled={busy}
                  key={a}
                  onClick={() => void action(a)}
                >
                  {label(a)}
                </button>
              ))}
              <a
                href={'/api/work/' + id + '/zip'}
                onClick={async (e) => {
                  e.preventDefault();
                  try {
                    await flush();
                    if (!conflicted.current)
                      location.assign('/api/work/' + id + '/zip');
                  } catch {}
                }}
              >
                {t.zip}
              </a>
            </div>
          </section>
          <section className="card">
            <h2>{t.console}</h2>
            <Output job={job} />
          </section>
        </>
      )}
    </>
  );
}
