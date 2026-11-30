import { en, type Messages } from './en';
import type { ContentTranslations } from './i18n';
class ApiError extends Error {
  constructor(readonly key: keyof Messages) {
    super(String(en[key]));
  }
}

export function errorKey(error: unknown): keyof Messages {
  return error instanceof ApiError ? error.key : 'unavailable';
}

let csrf = '';
export function setCSRF(value: string) {
  csrf = value;
}
export async function api(path: string, method = 'GET', data?: unknown) {
  const r = await fetch('/api' + path, {
    method,
    headers: {
      'Content-Type': 'application/json',
      'X-CSRF': csrf,
      'X-PyLab': '1',
    },
    body: data === undefined ? undefined : JSON.stringify(data),
  });
  const body = await r.json().catch(() => ({}));
  if (!r.ok) {
    const key = body.detail === 'stale_draft' ? 'conflict' : body.detail;
    throw new ApiError(typeof key === 'string' && Object.hasOwn(en, key)
      ? key as keyof Messages : 'unavailable');
  }
  return body;
}
export type WeekOutline = {
  week: number;
  title: string;
  objectives: string[];
  translations?: ContentTranslations<{ title: string; objectives: string[] }>;
};
export type Week = WeekOutline & {
  read: boolean;
  practice: number | null;
  lab: number | null;
};
export const workId = (n: number, kind: string) =>
  String(n).padStart(2, '0') + '-' + kind;
export function summary(rows: Week[]) {
  return {
    read: rows.filter((x) => x.read).length,
    score: rows.reduce((a, x) => a + (x.practice ?? 0) + (x.lab ?? 0), 0),
    submitted: rows.reduce(
      (a, x) => a + Number(x.practice !== null) + Number(x.lab !== null),
      0,
    ),
  };
}
export const sleep = (ms: number) =>
  new Promise((resolve) => setTimeout(resolve, ms));
export async function watchJob(job: any, update: (v: any) => void) {
  update(job);
  while (!['done', 'internal_error'].includes(job.status)) {
    await sleep(750);
    job = await api('/jobs/' + job.id);
    update(job);
  }
  return job;
}
