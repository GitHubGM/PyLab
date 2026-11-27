import { en, label } from './en';
export function Output({ job }: { job: any }) {
  if (!job) return <p className="muted">{en.emptyConsole}</p>;
  const r = job.result ?? {};
  return (
    <section aria-live="polite">
      <strong>{label(r.status ?? job.status)}</strong>
      {job.score != null && (
        <b className="pill">
          {job.score} {en.points}
        </b>
      )}
      {r.module && (
        <p>
          {en.missing_library} · <code>{r.module}</code>
        </p>
      )}
      {r.out && <pre>{r.out}</pre>}
      {r.err && <pre>{r.err}</pre>}
      {r.tests?.map((t: any, i: number) => (
        <details key={i}>
          <summary>
            {t.passed ? '✓' : '×'} {t.name ?? t.category} ·{' '}
            {label(t.visibility)} · {label(t.status)}
          </summary>
          {t.detail && (
            <pre>
              {typeof t.detail === 'string'
                ? t.detail
                : t.detail.message
                  ? label(t.detail.message)
                  : [
                      en.input + ' ' + t.detail.input,
                      en.expected + ' ' + t.detail.expected,
                      en.received + ' ' + t.detail.received,
                    ].join('\n')}
            </pre>
          )}
        </details>
      ))}
    </section>
  );
}
