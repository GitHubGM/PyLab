import { useState, useEffect, FormEvent } from 'react';
import { api, errorKey, workId } from './net';
import { useLanguage } from './i18n';
import { Output } from './Output';
const values = (e: FormEvent<HTMLFormElement>) => {
  e.preventDefault();
  return Object.fromEntries(new FormData(e.currentTarget));
};
export function Admin() {
  const { t, label, locale } = useLanguage();
  const [d, set] = useState<any>(),
    [page, pg] = useState(0),
    [msg, m] = useState(''),
    [area, tab] = useState('submissions'),
    [snap, show] = useState<any>(),
    [work, w] = useState('01-practice');
  const load = () => api('/admin?page=' + page).then(set);
  useEffect(() => {
    void load().catch((e) => m(errorKey(e)));
  }, [page]);
  async function change(path: string, body: unknown) {
    try {
      await api('/admin/' + path, 'POST', body);
      await load();
      m('updated');
    } catch (e) {
      m(errorKey(e));
    }
  }
  const workName = (id: string) => {
    const [week, kind] = id.split('-');
    return [t.week, Number(week), '·', label(kind)].join(' ');
  };
  const local = (date: string) => {
    if (!date) return '';
    const moment = new Date(date);
    return new Date(moment.getTime() - moment.getTimezoneOffset() * 60000)
      .toISOString()
      .slice(0, 16);
  };
  return (
    <>
      <small>{t.studio}</small>
      <h1>{t.teacher}</h1>
      <nav className="tabs">
        {['submissions', 'students', 'policies', 'allowlist', 'requests'].map(
          (k) => (
            <button key={k} aria-pressed={area === k} onClick={() => tab(k)}>
              {label(k)}
            </button>
          ),
        )}
      </nav>
      {msg && <p role="status">{label(msg)}</p>}
      {!d ? (
        <p>{t.load}</p>
      ) : (
        <section className="card scroll">
          {area === 'submissions' && (
            <>
              <div className="row">
                <h2>{t.submissions}</h2>
                <a href="/api/admin/gradebook">{t.csv}</a>
              </div>
              <table>
                <thead>
                  <tr>
                    {[t.student, t.work, t.when, t.score, t.controls].map(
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
                      <td>{workName(j.work)}</td>
                      <td>{new Date(j.created).toLocaleString(locale)}</td>
                      <td>{j.score?.toLocaleString(locale) ?? label(j.status)}</td>
                      <td>
                        <button
                          onClick={() =>
                            api('/jobs/' + j.id)
                              .then(show)
                              .catch((e) => m(errorKey(e)))
                          }
                        >
                          {t.snapshot}
                        </button>{' '}
                        <button
                          onClick={() => void change('regrade/' + j.id, {})}
                        >
                          {t.rerun}
                        </button>
                      </td>
                    </tr>
                  ))}
                </tbody>
              </table>
              <div className="tools">
                <button disabled={!page} onClick={() => pg(page - 1)}>
                  {t.previous}
                </button>
                <button
                  disabled={d.jobs.length < 50}
                  onClick={() => pg(page + 1)}
                >
                  {t.more}
                </button>
              </div>
              {snap && (
                <section>
                  <button onClick={() => show(null)}>{t.close}</button>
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
              <h2>{t.students}</h2>
              <label>
                <span>
                  <input
                    type="checkbox"
                    checked={d.registration}
                    onChange={(e) =>
                      void change('registration', { enabled: e.target.checked })
                    }
                  />{' '}
                  {t.registration}
                </span>
              </label>
              <form
                className="tools"
                onSubmit={(e) => void change('students', values(e))}
              >
                <input
                  name="name"
                  aria-label={t.name}
                  placeholder={t.name}
                  required
                />
                <input
                  name="password"
                  aria-label={t.password}
                  placeholder={t.passwordHint}
                  type="password"
                  minLength={12}
                  required
                />
                <button>{t.addStudent}</button>
              </form>
              {d.students.map((s: any) => (
                <p key={s.id}>
                  {s.name}{' '}
                  <button
                    onClick={() =>
                      void change('students', { id: s.id, active: !s.active })
                    }
                  >
                    {s.active ? t.disable : t.enable}
                  </button>
                </p>
              ))}
            </>
          )}
          {area === 'policies' && (
            <>
              <h2>{t.policies}</h2>
              <label>
                {t.work}
                <select value={work} onChange={(e) => w(e.target.value)}>
                  {Array.from({ length: 15 }, (_, i) =>
                    ['practice', 'lab'].map((k) => (
                      <option key={workId(i + 1, k)} value={workId(i + 1, k)}>
                        {workName(workId(i + 1, k))}
                      </option>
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
                  {t.deadline} ({t.localTime})
                  <input
                    name="deadline"
                    type="datetime-local"
                    defaultValue={local(d.policies[work]?.deadline)}
                  />
                </label>
                <small>{t.clearDeadline}</small>
                <label>
                  {t.penalty}
                  <input
                    name="penalty"
                    type="number"
                    min="0"
                    max="100"
                    step="0.01"
                    defaultValue={d.policies[work]?.penalty ?? 0}
                  />
                </label>
                <button>{t.save}</button>
              </form>
            </>
          )}
          {area === 'allowlist' && (
            <>
              <h2>{t.allowlist}</h2>
              <form
                className="tools"
                onSubmit={(e) => void change('packages', values(e))}
              >
                <input
                  name="name"
                  aria-label={t.exact}
                  placeholder={t.exact}
                  required
                />
                <input
                  name="version"
                  aria-label={t.version}
                  placeholder={t.version}
                  required
                />
                <button>{t.save}</button>
              </form>
              {Object.entries(d.packages).map(([name, version]) => (
                <p key={name}>
                  {name}=={String(version)}{' '}
                  <button
                    onClick={() =>
                      void change('packages', { name, version, remove: true })
                    }
                  >
                    {t.remove}
                  </button>
                </p>
              ))}
            </>
          )}
          {area === 'requests' && (
            <>
              <h2>{t.requests}</h2>
              {!d.requests.length && t.none}
              {d.requests.map((r: any) => (
                <p key={r.id}>
                  {r.name}=={r.version} ·{' '}
                  {r.status === 'pending' ? t.requestPending : label(r.status)}{' '}
                  {r.status === 'pending' &&
                    [true, false].map((a) => (
                      <button
                        key={String(a)}
                        onClick={() =>
                          void change('requests/' + r.id, { approve: a })
                        }
                      >
                        {a ? t.approve : t.reject}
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
