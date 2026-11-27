import { afterEach, expect, it, vi } from 'vitest';
import { api, setCSRF, summary, watchJob, workId } from './net';
import { en } from './en';

afterEach(() => {
  setCSRF('');
  vi.unstubAllGlobals();
  vi.useRealTimers();
});
it('counts zero scores as submitted and sums earned points', () => {
  expect(
    summary([
      {
        week: 1,
        title: 'Basics',
        read: true,
        practice: 0,
        lab: 12.5,
        objectives: [],
      },
    ]),
  ).toEqual({ read: 1, submitted: 2, score: 12.5 });
});
it('uses stable work identifiers', () =>
  expect(workId(3, 'lab')).toBe('03-lab'));

it('sends the current session token when saving a draft', async () => {
  const fetcher = vi.fn().mockResolvedValue(Response.json({ revision: 2 }));
  vi.stubGlobal('fetch', fetcher);
  setCSRF('session-token');
  await api('/work/01-lab', 'PUT', { revision: 1 });
  expect(fetcher).toHaveBeenCalledWith('/api/work/01-lab', expect.objectContaining({
    method: 'PUT', headers: expect.objectContaining({ 'X-CSRF': 'session-token', 'X-PyLab': '1' }),
    body: '{"revision":1}',
  }));
});

it('explains an autosave conflict', async () => {
  vi.stubGlobal('fetch', vi.fn().mockResolvedValue(Response.json({ detail: 'stale_draft' }, { status: 409 })));
  await expect(api('/work/01-lab', 'PUT', {})).rejects.toThrow(en.conflict);
});

it('displays a completed result after a queued job', async () => {
  vi.useFakeTimers();
  const done = { id: 7, status: 'done', score: 20 };
  vi.stubGlobal('fetch', vi.fn().mockResolvedValue(Response.json(done)));
  const display = vi.fn();
  const result = watchJob({ id: 7, status: 'queued' }, display);
  await vi.advanceTimersByTimeAsync(751);
  expect(await result).toEqual(done);
  expect(display).toHaveBeenLastCalledWith(done);
});
