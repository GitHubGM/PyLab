import { useEffect, useState } from 'react';
import { api, watchJob } from './net';
import { en, label } from './en';
import { Output } from './Output';
export function Libraries({ id }: { id: string }) {
  const [name, n] = useState(''),
    [version, v] = useState(''),
    [pins, p] = useState<Record<string, string>>({}),
    [resolved, resolve] = useState<Record<string, string>>({}),
    [needed, need] = useState<string[]>([]),
    [job, j] = useState<any>(),
    [msg, m] = useState(''),
    [busy, b] = useState(false);
  const refresh = () =>
    api('/work/' + id).then((d) => {
      p(d.packages);
      resolve(d.installed);
      need(d.required_packages);
    });
  useEffect(() => {
    void refresh().catch((e) => m(String(e)));
  }, [id]);
  async function act(action: string, pkg = name) {
    b(true);
    m('');
    try {
      if (action === 'search') {
        const r = await api('/packages?name=' + encodeURIComponent(pkg));
        m(r[pkg] ? en.available + ' ' + r[pkg] : en.notFound);
        return;
      }
      if (action === 'request') {
        await api('/requests', 'POST', { name: pkg, version });
        m(en.requestSaved);
        return;
      }
      await watchJob(
        await api('/work/' + id + '/packages', 'POST', {
          action,
          name: pkg,
          version,
        }),
        j,
      );
      await refresh();
    } catch (e) {
      m(String(e));
    } finally {
      b(false);
    }
  }
  return (
    <section className="card">
      <h2>{en.libraries}</h2>
      {needed.length > 0 && (
        <p>
          {en.required} · {needed.join(', ')}
        </p>
      )}
      <div className="tools">
        <label>
          {en.exact}
          <input value={name} onChange={(e) => n(e.target.value)} />
        </label>
        <label>
          {en.version}
          <input value={version} onChange={(e) => v(e.target.value)} />
        </label>
        {['search', 'install', 'request'].map((a) => (
          <button key={a} disabled={busy} onClick={() => void act(a)}>
            {label(a)}
          </button>
        ))}
      </div>
      {msg && <p role="status">{msg}</p>}
      <h3>{en.installed}</h3>
      {Object.entries(resolved).map(([k, val]) => (
        <p key={k}>
          {k}=={val}{' '}
          {k in pins && (
            <button disabled={busy} onClick={() => void act('uninstall', k)}>
              {en.uninstall}
            </button>
          )}
        </p>
      ))}
      {!Object.keys(resolved).length && <p>{en.none}</p>}
      <a href={'/api/work/' + id + '/requirements'}>{en.requirements}</a>
      {job && <Output job={job} />}
    </section>
  );
}
