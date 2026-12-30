/* סטטיסטיקה של המשחק, בלי שמות ובלי כתובות. מכשיר = מספר אקראי שנוצר בו.
   נשמר לכל ביקור: יום, מדינה, גיל, זמן משחק, שלב, תשובות. נמחק אחרי 13 חודשים.
   את הדוח רואה רק חשבון שסומן כבעלים (טבלת own). */
import { J, count, auth, hex, init } from './family.js';
const ID = /^[a-z0-9]{14}$/, LB = /^[\u05d0-\u05ea\u05b0-\u05bc\u05c1\u05c2\u05c7]{1,9}$/;
const day = t => new Intl.DateTimeFormat('en-CA', { timeZone: 'Asia/Jerusalem' }).format(new Date(t));
const int = (x, a, b) => Number.isFinite(+x) ? Math.max(a, Math.min(b, Math.round(+x))) : a;
let ok = false;
async function tables(db) {
  if (ok) return;
  await init(db);
  await db.batch([
    db.prepare('CREATE TABLE IF NOT EXISTS ses (s TEXT PRIMARY KEY, d TEXT NOT NULL, day TEXT NOT NULL, ts INTEGER NOT NULL, up INTEGER NOT NULL, t INTEGER NOT NULL, c TEXT NOT NULL, a INTEGER NOT NULL, st INTEGER NOT NULL, m INTEGER NOT NULL, ok INTEGER NOT NULL, bad INTEGER NOT NULL, mob INTEGER NOT NULL, v INTEGER NOT NULL)'),
    db.prepare('CREATE INDEX IF NOT EXISTS ses_day ON ses (day)'),
    db.prepare('CREATE TABLE IF NOT EXISTS letr (mon TEXT NOT NULL, l TEXT NOT NULL, ok INTEGER NOT NULL, bad INTEGER NOT NULL, PRIMARY KEY (mon, l))'),
    db.prepare('CREATE TABLE IF NOT EXISTS own (h TEXT PRIMARY KEY)'),
    db.prepare('CREATE TABLE IF NOT EXISTS setup (k TEXT PRIMARY KEY)')]);
  ok = true;
}
async function beat(b, request, db, ip) {
  if (!ID.test(b.s || '') || !ID.test(b.d || '')) return J({ err: 'data' }, 400);
  const now = Date.now(), c = String((request.cf && request.cf.country) || 'XX').slice(0, 2), D = day(now);
  const v = [int(b.t, 0, 14400), int(b.a, 0, 18), int(b.st, 0, 40), int(b.m, 0, 400), int(b.ok, 0, 3000), int(b.bad, 0, 3000)];
  const r = await db.prepare('UPDATE ses SET up=?3, t=MAX(t,MIN(?4,(?3-ts)/1000+90)), a=?5, st=MAX(st,?6), m=MAX(m,?7), ok=MAX(ok,?8), bad=MAX(bad,?9) WHERE s=?1 AND d=?2').bind(b.s, b.d, now, ...v).run();
  if (!r.meta.changes) {
    if (await count(db, 'v', ip, true) > 80) return J({ err: 'slow' }, 429);
    await db.prepare('INSERT INTO ses (s,d,day,ts,up,t,c,a,st,m,ok,bad,mob,v) VALUES (?1,?2,?3,?4,?4,?5,?6,?7,?8,?9,?10,?11,?12,?13) ON CONFLICT(s) DO NOTHING')
      .bind(b.s, b.d, D, now, Math.min(v[0], 180), c, ...v.slice(1), b.mob ? 1 : 0, int(b.v, 0, 9999)).run();
    if (Math.random() < .01) await db.prepare('DELETE FROM ses WHERE day<?1').bind(day(now - 400 * 864e5)).run();
  }
  /* אילו צלילים מצליחים ואילו מבלבלים, בלי קשר לילד */
  if (b.L && typeof b.L === 'object') {
    const q = Object.entries(b.L).filter(([l, x]) => LB.test(l) && Array.isArray(x)).slice(0, 40).map(([l, x]) =>
      db.prepare('INSERT INTO letr (mon,l,ok,bad) VALUES (?1,?2,?3,?4) ON CONFLICT(mon,l) DO UPDATE SET ok=ok+?3,bad=bad+?4').bind(D.slice(0, 7), l, int(x[0], 0, 60), int(x[1], 0, 60)));
    if (q.length && await count(db, 'l', ip, true) <= 120) await db.batch(q);
  }
  return J({ ok: 1 });
}
const TOT = 'SELECT COUNT(*) visits, COUNT(DISTINCT d) devs, COALESCE(SUM(t>=30),0) plays, COUNT(DISTINCT CASE WHEN t>=30 THEN d END) players, COALESCE(SUM(t),0) secs, COALESCE(SUM(ok),0) ok, COALESCE(SUM(bad),0) bad, COALESCE(MAX(t),0) longest, COALESCE(SUM(m),0) missions FROM ses WHERE day>=?1 AND day<=?2';
async function report(db, n) {
  const now = Date.now(), a = day(now - (n - 1) * 864e5), z = day(now), pa = day(now - (2 * n - 1) * 864e5), pz = day(now - n * 864e5), P = 'FROM ses WHERE day>=?1 AND day<=?2 AND t>=30';
  const Q = [TOT, 'SELECT day, COUNT(DISTINCT d) visitors, COUNT(DISTINCT CASE WHEN t>=30 THEN d END) players, SUM(t) secs FROM ses WHERE day>=?1 AND day<=?2 GROUP BY day ORDER BY day',
    'SELECT c, COUNT(DISTINCT d) n, SUM(t) secs FROM ses WHERE day>=?1 AND day<=?2 GROUP BY c ORDER BY n DESC, secs DESC LIMIT 60',
    `SELECT CASE WHEN t<120 THEN 0 WHEN t<300 THEN 1 WHEN t<600 THEN 2 WHEN t<900 THEN 3 WHEN t<1200 THEN 4 WHEN t<1800 THEN 5 ELSE 6 END b, COUNT(*) n ${P} GROUP BY b`,
    `SELECT a, COUNT(DISTINCT d) n, SUM(t) secs ${P} GROUP BY a ORDER BY a`,
    `SELECT m, COUNT(*) n FROM (SELECT d, MAX(st) m ${P} GROUP BY d) GROUP BY m ORDER BY m`,
    `SELECT COUNT(*) n FROM (SELECT d ${P} GROUP BY d HAVING COUNT(DISTINCT day)>=2)`,
    `SELECT t ${P} ORDER BY t LIMIT 1 OFFSET (SELECT COUNT(*)/2 ${P})`,
    `SELECT COUNT(DISTINCT CASE WHEN mob=1 THEN d END) mob, COUNT(DISTINCT d) n ${P}`,
    `SELECT CAST(strftime('%H', ts/1000, 'unixepoch') AS INTEGER) h, COUNT(*) n ${P} GROUP BY h`];
  const R = await db.batch([...Q.map(q => db.prepare(q).bind(a, z)), db.prepare(TOT).bind(pa, pz),
    db.prepare('SELECT l, SUM(ok) ok, SUM(bad) bad FROM letr WHERE mon>=?1 GROUP BY l HAVING SUM(ok)+SUM(bad)>=10 ORDER BY 1.0*SUM(bad)/(SUM(ok)+SUM(bad)) DESC LIMIT 12').bind(a.slice(0, 7)),
    db.prepare('SELECT (SELECT COUNT(*) FROM fam) fams, (SELECT COUNT(*) FROM kid) kids, (SELECT MIN(day) FROM ses) since')]);
  const r = R.map(x => x.results);
  return { ok: 1, from: a, to: z, days: n, tot: r[0][0], byday: r[1], country: r[2], len: r[3], age: r[4], stage: r[5], back: r[6][0].n, median: r[7][0] ? r[7][0].t : 0, mob: r[8][0], hour: r[9], prev: r[10][0], letters: r[11], all: r[12][0] };
}
export async function onRequestPost({ request, env }) {
  if (!env.DB) return J({ err: 'off' }, 503);
  const o = request.headers.get('origin');
  if (o && o !== new URL(request.url).origin) return J({ err: 'origin' }, 403);
  let b;
  try { const t = await request.text(); if (t.length > 8000) return J({ err: 'big' }, 413); b = JSON.parse(t) } catch (e) { return J({ err: 'json' }, 400) }
  if (!b || typeof b !== 'object') return J({ err: 'json' }, 400);
  try {
    const db = env.DB, ip = request.headers.get('cf-connecting-ip') || '?';
    await tables(db);
    if (b.op === 'beat') return await beat(b, request, db, ip);
    if (b.op === 'report' || b.op === 'claim') {
      const f = await auth(b, db, ip);
      if (f.res) return f.res;
      if (b.op === 'claim') {
        /* קישור חד־פעמי שהופך חשבון לבעלים */
        if (typeof b.token !== 'string' || await count(db, 'c', ip, true) > 10) return J({ err: 'token' }, 403);
        const r = await db.prepare('DELETE FROM setup WHERE k=?1').bind(await hex('bereishit-own|' + b.token)).run();
        if (!r.meta.changes) return J({ err: 'token' }, 403);
        await db.prepare('INSERT INTO own (h) VALUES (?1) ON CONFLICT(h) DO NOTHING').bind(f.h).run();
      }
      if (!await db.prepare('SELECT h FROM own WHERE h=?1').bind(f.h).first()) return J({ err: 'owner' }, 403);
      return J(await report(db, [7, 30, 90, 365].includes(b.days) ? b.days : 30));
    }
    return J({ err: 'op' }, 400);
  } catch (e) { console.error(e); return J({ err: 'db' }, 500) }
}
