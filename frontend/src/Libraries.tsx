import { useEffect, useState } from 'react';
import { api, errorKey, watchJob } from './net';
import { useLanguage } from './i18n';
import { Output } from './Output';
export function Libraries({ id }: { id: string }) {
  const { t, label } = useLanguage();
  const [name, n] = useState(''),
    [version, v] = useState(''),
    [pins, p] = useState<Record<string, string>>({}),
    [resolved, resolve] = useState<Record<string, string>>({}),
    [needed, need] = useState<string[]>([]),
    [job, j] = useState<any>(),
    [msg, m] = useState<{ key: keyof typeof t; version?: string }>(),
    [busy, b] = useState(false);
  const refresh = () =>
    api('/work/' + id).then((d) => {
      p(d.packages);
      resolve(d.installed);
      need(d.required_packages);
    });
  useEffect(() => {
    void refresh().catch((e) => m({ key: errorKey(e) }));
  }, [id]);
  async function act(action: string, pkg = name) {
    b(true);
    m(undefined);
    try {
      if (action === 'search') {
        const r = await api('/packages?name=' + encodeURIComponent(pkg));
        m(r[pkg] ? { key: 'available', version: r[pkg] } : { key: 'notFound' });
        return;
      }
      if (action === 'request') {
        await api('/requests', 'POST', { name: pkg, version });
        m({ key: 'requestSaved' });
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
      m({ key: errorKey(e) });
    } finally {
      b(false);
    }
  }
  return (
    <section className="card">
      <h2>{t.libraries}</h2>
      {needed.length > 0 && (
        <p>
          {t.required} · {needed.join(', ')}
        </p>
      )}
      <div className="tools">
        <label>
          {t.exact}
          <input value={name} onChange={(e) => n(e.target.value)} />
        </label>
        <label>
          {t.version}
          <input value={version} onChange={(e) => v(e.target.value)} />
        </label>
        {['search', 'install', 'request'].map((a) => (
          <button key={a} disabled={busy} onClick={() => void act(a)}>
            {label(a)}
          </button>
        ))}
      </div>
      {msg && (
        <p role="status">
          {label(msg.key)} {msg.version}
        </p>
      )}
      <h3>{t.installed}</h3>
      {Object.entries(resolved).map(([k, val]) => (
        <p key={k}>
          {k}=={val}{' '}
          {k in pins && (
            <button disabled={busy} onClick={() => void act('uninstall', k)}>
              {t.uninstall}
            </button>
          )}
        </p>
      ))}
      {!Object.keys(resolved).length && <p>{t.none}</p>}
      <a href={'/api/work/' + id + '/requirements'}>{t.requirements}</a>
      {job && <Output job={job} />}
    </section>
  );
}
