import { useState, useEffect, FormEvent } from 'react';
import { api, workId } from './net';
import { en, label } from './en';
import { Output } from './Output';
const values = (e: FormEvent<HTMLFormElement>) => {
  e.preventDefault();
  return Object.fromEntries(new FormData(e.currentTarget));
};
export function Admin() {
  const [d, set] = useState<any>(),
    [page, pg] = useState(0),
    [msg, m] = useState(''),
    [area, tab] = useState('submissions'),
    [snap, show] = useState<any>(),
    [work, w] = useState('01-practice');
  const load = () => api('/admin?page=' + page).then(set);
  useEffect(() => {
    void load().catch((e) => m(String(e)));
  }, [page]);
  async function change(path: string, body: unknown) {
    try {
      await api('/admin/' + path, 'POST', body);
      await load();
      m(en.updated);
    } catch (e) {
      m(String(e));
    }
  }
  const local = (date: string) => {
    if (!date) return '';
    const t = new Date(date);
    return new Date(t.getTime() - t.getTimezoneOffset() * 60000)
      .toISOString()
      .slice(0, 16);
  };
  return (
    <>
      <small>{en.studio}</small>
      <h1>{en.teacher}</h1>
      <nav className="tabs">
        {['submissions', 'students', 'policies', 'allowlist', 'requests'].map(
          (k) => (
            <button key={k} aria-pressed={area === k} onClick={() => tab(k)}>
              {label(k)}
            </button>
          ),
        )}
      </nav>
      {msg && <p role="status">{msg}</p>}
      {!d ? (
        <p>{en.load}</p>
      ) : (
        <section className="card scroll">
          {area === 'submissions' && (
            <>
              <div className="row">
                <h2>{en.submissions}</h2>
                <a href="/api/admin/gradebook">{en.csv}</a>
              </div>
              <table>
                <thead>
                  <tr>
                    {[en.student, en.work, en.when, en.score, en.controls].map(
                      (x) => (
                        <th key={x}>{x}</th>
                      ),
                    )}
                  </tr>
                </thead>
                <tbody>
                  {d.jobs.map((j: any) => (
                    <tr key={j.id}>
                      <td>
                        {d.students.find((s: any) => s.id === j.user_id)
                          ?.name ?? j.user_id}
                      </td>
                      <td>{j.work}</td>
                      <td>{new Date(j.created).toLocaleString()}</td>
                      <td>{j.score ?? label(j.status)}</td>
                      <td>
                        <button
                          onClick={() =>
                            api('/jobs/' + j.id)
                              .then(show)
                              .catch((e) => m(String(e)))
                          }
                        >
                          {en.snapshot}
                        </button>{' '}
                        <button
                          onClick={() => void change('regrade/' + j.id, {})}
                        >
                          {en.rerun}
                        </button>
                      </td>
                    </tr>
                  ))}
                </tbody>
              </table>
              <div className="tools">
                <button disabled={!page} onClick={() => pg(page - 1)}>
                  {en.previous}
                </button>
                <button
                  disabled={d.jobs.length < 50}
                  onClick={() => pg(page + 1)}
                >
                  {en.more}
                </button>
              </div>
              {snap && (
                <section>
                  <button onClick={() => show(null)}>{en.close}</button>
                  <Output job={snap} />
                  {Object.entries(snap.snapshot).map(([k, v]) => (
                    <div key={k}>
                      <h3>{k}</h3>
                      <pre>{String(v)}</pre>
                    </div>
                  ))}
                </section>
              )}
            </>
          )}
          {area === 'students' && (
            <>
              <h2>{en.students}</h2>
              <label>
                <span>
                  <input
                    type="checkbox"
                    checked={d.registration}
                    onChange={(e) =>
                      void change('registration', { enabled: e.target.checked })
                    }
                  />{' '}
                  {en.registration}
                </span>
              </label>
              <form
                className="tools"
                onSubmit={(e) => void change('students', values(e))}
              >
                <input
                  name="name"
                  aria-label={en.name}
                  placeholder={en.name}
                  required
                />
                <input
                  name="password"
                  aria-label={en.password}
                  placeholder={en.passwordHint}
                  type="password"
                  minLength={12}
                  required
                />
                <button>{en.addStudent}</button>
              </form>
              {d.students.map((s: any) => (
                <p key={s.id}>
                  {s.name}{' '}
                  <button
                    onClick={() =>
                      void change('students', { id: s.id, active: !s.active })
                    }
                  >
                    {s.active ? en.disable : en.enable}
                  </button>
                </p>
              ))}
            </>
          )}
          {area === 'policies' && (
            <>
              <h2>{en.policies}</h2>
              <label>
                {en.work}
                <select value={work} onChange={(e) => w(e.target.value)}>
                  {Array.from({ length: 15 }, (_, i) =>
                    ['practice', 'lab'].map((k) => (
                      <option key={workId(i + 1, k)}>{workId(i + 1, k)}</option>
                    )),
                  )}
                </select>
              </label>
              <form
                key={work + JSON.stringify(d.policies[work])}
                onSubmit={(e) => {
                  const f = values(e);
                  void change('policy', {
                    work,
                    penalty: f.penalty,
                    deadline: f.deadline
                      ? new Date(String(f.deadline)).toISOString()
                      : null,
                  });
                }}
              >
                <label>
                  {en.deadline} ({en.localTime})
                  <input
                    name="deadline"
                    type="datetime-local"
                    defaultValue={local(d.policies[work]?.deadline)}
                  />
                </label>
                <small>{en.clearDeadline}</small>
                <label>
                  {en.penalty}
                  <input
                    name="penalty"
                    type="number"
                    min="0"
                    max="100"
                    step="0.01"
                    defaultValue={d.policies[work]?.penalty ?? 0}
                  />
                </label>
                <button>{en.save}</button>
              </form>
            </>
          )}
          {area === 'allowlist' && (
            <>
              <h2>{en.allowlist}</h2>
              <form
                className="tools"
                onSubmit={(e) => void change('packages', values(e))}
              >
                <input
                  name="name"
                  aria-label={en.exact}
                  placeholder={en.exact}
                  required
                />
                <input
                  name="version"
                  aria-label={en.version}
                  placeholder={en.version}
                  required
                />
                <button>{en.save}</button>
              </form>
              {Object.entries(d.packages).map(([name, version]) => (
                <p key={name}>
                  {name}=={String(version)}{' '}
                  <button
                    onClick={() =>
                      void change('packages', { name, version, remove: true })
                    }
                  >
                    {en.remove}
                  </button>
                </p>
              ))}
            </>
          )}
          {area === 'requests' && (
            <>
              <h2>{en.requests}</h2>
              {!d.requests.length && en.none}
              {d.requests.map((r: any) => (
                <p key={r.id}>
                  {r.name}=={r.version} · {label(r.status)}{' '}
                  {r.status === 'pending' &&
                    [true, false].map((a) => (
                      <button
                        key={String(a)}
                        onClick={() =>
                          void change('requests/' + r.id, { approve: a })
                        }
                      >
                        {a ? en.approve : en.reject}
                      </button>
                    ))}
                </p>
              ))}
            </>
          )}
        </section>
      )}
    </>
  );
}
