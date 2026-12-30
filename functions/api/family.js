/* שמירת ההתקדמות של משפחה, כדי להמשיך ממכשיר אחר.
   נכנסים עם שם משתמש (או קוד משפחה ישן בן 10 ספרות) וסיסמה שההורה בחר. אין דוא״ל.
   השם לא נשמר במסד, רק טביעת אצבע שלו. הסיסמה לא מגיעה לכאן כלל: המכשיר שולח מפתח שנגזר ממנה (PBKDF2),
   וגם ממנו נשמרת רק טביעת אצבע.
   דורש חיבור D1 בשם DB. כל עוד אין חיבור — מחזיר 503, והמשחק פשוט מסתיר את האפשרות. */
const MAX_KIDS = 12, MAX_DATA = 90000, KID = /^[a-z0-9]{10,24}$/, CODE = /^(\d{10}|[a-z0-9\u05d0-\u05ea._-]{3,24})$/, PASS = /^[0-9a-f]{64}$/;
export const J = (o, s = 200) => new Response(JSON.stringify(o), { status: s, headers: { 'content-type': 'application/json; charset=utf-8', 'cache-control': 'no-store' } });
export const hex = async t => [...new Uint8Array(await crypto.subtle.digest('SHA-256', new TextEncoder().encode(t)))].map(b => b.toString(16).padStart(2, '0')).join('');
let ready = false;
export async function init(db) {
  if (ready) return;
  await db.batch([
    db.prepare('CREATE TABLE IF NOT EXISTS fam (h TEXT PRIMARY KEY, made INTEGER NOT NULL, p TEXT NOT NULL)'),
    db.prepare('CREATE TABLE IF NOT EXISTS kid (h TEXT NOT NULL, id TEXT NOT NULL, rev INTEGER NOT NULL, ts INTEGER NOT NULL, data TEXT NOT NULL, PRIMARY KEY (h, id))'),
    db.prepare('CREATE TABLE IF NOT EXISTS hits (k TEXT PRIMARY KEY, n INTEGER NOT NULL, day INTEGER NOT NULL)')
  ]);
  ready = true;
}
/* מונה ניסיונות לשעה לפי כתובת (מוצפנת), נגד ניחוש קודים */
export async function count(db, kind, ip, add) {
  const hour = Math.floor(Date.now() / 36e5), k = kind + (await hex('bereishit|' + hour + '|' + ip)).slice(0, 24);
  if (add) await db.batch([
    db.prepare('INSERT INTO hits (k,n,day) VALUES (?1,1,?2) ON CONFLICT(k) DO UPDATE SET n=n+1').bind(k, hour),
    db.prepare('DELETE FROM hits WHERE day<?1').bind(hour - 2)]);
  const r = await db.prepare('SELECT n FROM hits WHERE k=?1').bind(k).first();
  return r ? r.n : 0;
}
/* בדיקת שם וסיסמה. מחזיר {h} או {res} עם השגיאה. ניחושים נספרים לפי כתובת, ולפי כתובת וחשבון */
export async function auth(b, db, ip) {
  if (typeof b.code !== 'string' || !CODE.test(b.code)) return { res: J({ err: 'code' }, 400) };
  if (typeof b.key !== 'string' || !PASS.test(b.key)) return { res: J({ err: 'pass' }, 403) };
  const h = await hex('bereishit-family|' + b.code);
  if (await count(db, 'f', ip, false) >= 20 || await count(db, 'h', h, false) >= 300) return { res: J({ err: 'slow' }, 429) };
  const f = await db.prepare('SELECT p FROM fam WHERE h=?1').bind(h).first();
  if (!f) { await count(db, 'f', ip, true); return { res: J({ err: 'none' }, 404) } }
  if (f.p !== await hex('bereishit-pass|' + b.code + '|' + b.key)) { await count(db, 'f', ip, true); await count(db, 'h', h, true); return { res: J({ err: 'pass' }, 403) } }
  return { h };
}
export async function onRequestPost({ request, env }) {
  if (!env.DB) return J({ err: 'off' }, 503);
  const o = request.headers.get('origin');
  if (o && o !== new URL(request.url).origin) return J({ err: 'origin' }, 403);
  let b;
  try { const t = await request.text(); if (t.length > MAX_DATA * 2) return J({ err: 'big' }, 413); b = JSON.parse(t) } catch (e) { return J({ err: 'json' }, 400) }
  if (!b || typeof b !== 'object') return J({ err: 'json' }, 400);
  if (b.op === 'ping') return J({ ok: 1 });
  if (typeof b.code !== 'string' || !CODE.test(b.code)) return J({ err: 'code' }, 400);
  if (typeof b.key !== 'string' || !PASS.test(b.key)) return J({ err: 'pass' }, 403);
  try {
    const db = env.DB, ip = request.headers.get('cf-connecting-ip') || '?';
    await init(db);
    const h = await hex('bereishit-family|' + b.code), lock = k => hex('bereishit-pass|' + b.code + '|' + k), now = Date.now();
    if (b.op === 'new') {
      if (await count(db, 'n', ip, true) > 20) return J({ err: 'slow' }, 429);
      const r = await db.prepare('INSERT INTO fam (h,made,p) VALUES (?1,?2,?3) ON CONFLICT(h) DO NOTHING').bind(h, now, await lock(b.key)).run();
      return r.meta.changes ? J({ ok: 1 }) : J({ err: 'taken' }, 409);
    }
    const f = await auth(b, db, ip);
    if (f.res) return f.res;
    /* מעבר מקוד משפחה לשם משתמש: אותו חשבון, שם וסיסמה חדשים */
    if (b.op === 'rename') {
      if (typeof b.to !== 'string' || !CODE.test(b.to) || /^\d{10}$/.test(b.to) || !PASS.test(b.next || '')) return J({ err: 'data' }, 400);
      if (await count(db, 'n', ip, true) > 20) return J({ err: 'slow' }, 429);
      const t = await hex('bereishit-family|' + b.to), r = await db.prepare('INSERT INTO fam (h,made,p) VALUES (?1,?2,?3) ON CONFLICT(h) DO NOTHING').bind(t, now, await hex('bereishit-pass|' + b.to + '|' + b.next)).run();
      if (!r.meta.changes) return J({ err: 'taken' }, 409);
      await db.batch([db.prepare('UPDATE kid SET h=?2 WHERE h=?1').bind(h, t), db.prepare('DELETE FROM fam WHERE h=?1').bind(h)]);
      try { await db.prepare('UPDATE own SET h=?2 WHERE h=?1').bind(h, t).run() } catch (e) {}
      return J({ ok: 1 });
    }
    if (b.op === 'pass') {
      if (!PASS.test(b.next || '')) return J({ err: 'data' }, 400);
      await db.prepare('UPDATE fam SET p=?2 WHERE h=?1').bind(h, await lock(b.next)).run();
      return J({ ok: 1 });
    }
    if (b.op === 'pull') {
      const r = await db.prepare('SELECT id,rev,ts,data FROM kid WHERE h=?1').bind(h).all();
      return J({ ok: 1, kids: r.results });
    }
    if (b.op === 'push') {
      if (!KID.test(b.id || '') || typeof b.data !== 'string' || b.data.length > MAX_DATA || !Number.isInteger(b.rev) || b.rev < 0) return J({ err: 'data' }, 400);
      let r;
      if (b.rev === 0) {
        const n = await db.prepare('SELECT COUNT(*) AS n FROM kid WHERE h=?1').bind(h).first();
        if (n.n >= MAX_KIDS * 3) return J({ err: 'many' }, 409);
        r = await db.prepare('INSERT INTO kid (h,id,rev,ts,data) VALUES (?1,?2,1,?3,?4) ON CONFLICT(h,id) DO NOTHING').bind(h, b.id, now, b.data).run();
      } else r = await db.prepare('UPDATE kid SET rev=rev+1,ts=?3,data=?4 WHERE h=?1 AND id=?2 AND rev=?5').bind(h, b.id, now, b.data, b.rev).run();
      if (r.meta.changes) return J({ ok: 1, rev: b.rev + 1 });
      /* מכשיר אחר שמר בינתיים: מחזירים מה שיש, והמשחק ממזג */
      const c = await db.prepare('SELECT id,rev,ts,data FROM kid WHERE h=?1 AND id=?2').bind(h, b.id).first();
      return J({ err: 'old', kid: c || null }, 409);
    }
    if (b.op === 'erase') {
      await db.batch([db.prepare('DELETE FROM kid WHERE h=?1').bind(h), db.prepare('DELETE FROM fam WHERE h=?1').bind(h)]);
      return J({ ok: 1 });
    }
    return J({ err: 'op' }, 400);
  } catch (e) { console.error(e); return J({ err: 'db' }, 500) }
}
