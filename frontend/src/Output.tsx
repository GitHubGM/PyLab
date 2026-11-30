import { localizeContent, useLanguage } from './i18n';
export function Output({ job }: { job: any }) {
  const { t, label, locale } = useLanguage();
  if (!job) return <p className="muted">{t.emptyConsole}</p>;
  const r = job.result ?? {};
  return (
    <section aria-live="polite">
      <strong>{label(r.status ?? job.status)}</strong>
      {job.score != null && (
        <b className="pill">
          {t.points} · {job.score.toLocaleString(locale)}
        </b>
      )}
      {r.module && (
        <p>
          {t.missing_library} · <code>{r.module}</code>
        </p>
      )}
      {r.out && <pre>{r.out}</pre>}
      {r.err && <pre>{r.err}</pre>}
      {r.tests?.map((test: any, i: number) => {
        const english = test.name ?? test.category;
        const name = localizeContent<string>(locale, english, r.test_labels?.[english]);
        return (
          <details key={i}>
            <summary>
              {test.passed ? '✓' : '×'}{' '}
              <span lang={name.lang}>{name.value}</span> ·{' '}
              {label(test.visibility)} · {label(test.status)}
            </summary>
            {test.detail && test.detail !== test.status && (
              <pre>
                {typeof test.detail === 'string'
                  ? test.detail
                  : test.detail.message
                    ? label(test.detail.message)
                    : [
                        t.input + ' ' + test.detail.input,
                        t.expected + ' ' + test.detail.expected,
                        t.received + ' ' + test.detail.received,
                      ].join('\n')}
              </pre>
            )}
          </details>
        );
      })}
    </section>
  );
}
