var __defProp = Object.defineProperty;
var __name = (target, value) => __defProp(target, "name", { value, configurable: true });

// .wrangler/tmp/pages-ysaNMJ/functionsWorker-0.6066190656044674.mjs
var __defProp2 = Object.defineProperty;
var __name2 = /* @__PURE__ */ __name((target, value) => __defProp2(target, "name", { value, configurable: true }), "__name");
var MAX_KIDS = 12;
var MAX_DATA = 9e4;
var KID = /^[a-z0-9]{10,24}$/;
var CODE = /^(\d{10}|[a-z0-9\u05d0-\u05ea._-]{3,24})$/;
var PASS = /^[0-9a-f]{64}$/;
var J = /* @__PURE__ */ __name2((o, s = 200) => new Response(JSON.stringify(o), { status: s, headers: { "content-type": "application/json; charset=utf-8", "cache-control": "no-store" } }), "J");
var hex = /* @__PURE__ */ __name2(async (t) => [...new Uint8Array(await crypto.subtle.digest("SHA-256", new TextEncoder().encode(t)))].map((b) => b.toString(16).padStart(2, "0")).join(""), "hex");
var ready = false;
async function init(db) {
  if (ready) return;
  await db.batch([
    db.prepare("CREATE TABLE IF NOT EXISTS fam (h TEXT PRIMARY KEY, made INTEGER NOT NULL, p TEXT NOT NULL)"),
    db.prepare("CREATE TABLE IF NOT EXISTS kid (h TEXT NOT NULL, id TEXT NOT NULL, rev INTEGER NOT NULL, ts INTEGER NOT NULL, data TEXT NOT NULL, PRIMARY KEY (h, id))"),
    db.prepare("CREATE TABLE IF NOT EXISTS hits (k TEXT PRIMARY KEY, n INTEGER NOT NULL, day INTEGER NOT NULL)")
  ]);
  ready = true;
}
__name(init, "init");
__name2(init, "init");
async function count(db, kind, ip, add) {
  const hour = Math.floor(Date.now() / 36e5), k = kind + (await hex("bereishit|" + hour + "|" + ip)).slice(0, 24);
  if (add) await db.batch([
    db.prepare("INSERT INTO hits (k,n,day) VALUES (?1,1,?2) ON CONFLICT(k) DO UPDATE SET n=n+1").bind(k, hour),
    db.prepare("DELETE FROM hits WHERE day<?1").bind(hour - 2)
  ]);
  const r = await db.prepare("SELECT n FROM hits WHERE k=?1").bind(k).first();
  return r ? r.n : 0;
}
__name(count, "count");
__name2(count, "count");
async function auth(b, db, ip) {
  if (typeof b.code !== "string" || !CODE.test(b.code)) return { res: J({ err: "code" }, 400) };
  if (typeof b.key !== "string" || !PASS.test(b.key)) return { res: J({ err: "pass" }, 403) };
  const h = await hex("bereishit-family|" + b.code);
  if (await count(db, "f", ip, false) >= 20 || await count(db, "h", h, false) >= 300) return { res: J({ err: "slow" }, 429) };
  const f = await db.prepare("SELECT p FROM fam WHERE h=?1").bind(h).first();
  if (!f) {
    await count(db, "f", ip, true);
    return { res: J({ err: "none" }, 404) };
  }
  if (f.p !== await hex("bereishit-pass|" + b.code + "|" + b.key)) {
    await count(db, "f", ip, true);
    await count(db, "h", h, true);
    return { res: J({ err: "pass" }, 403) };
  }
  return { h };
}
__name(auth, "auth");
__name2(auth, "auth");
async function onRequestPost({ request, env }) {
  if (!env.DB) return J({ err: "off" }, 503);
  const o = request.headers.get("origin");
  if (o && o !== new URL(request.url).origin) return J({ err: "origin" }, 403);
  let b;
  try {
    const t = await request.text();
    if (t.length > MAX_DATA * 2) return J({ err: "big" }, 413);
    b = JSON.parse(t);
  } catch (e) {
    return J({ err: "json" }, 400);
  }
  if (!b || typeof b !== "object") return J({ err: "json" }, 400);
  if (b.op === "ping") return J({ ok: 1 });
  if (typeof b.code !== "string" || !CODE.test(b.code)) return J({ err: "code" }, 400);
  if (typeof b.key !== "string" || !PASS.test(b.key)) return J({ err: "pass" }, 403);
  try {
    const db = env.DB, ip = request.headers.get("cf-connecting-ip") || "?";
    await init(db);
    const h = await hex("bereishit-family|" + b.code), lock = /* @__PURE__ */ __name2((k) => hex("bereishit-pass|" + b.code + "|" + k), "lock"), now = Date.now();
    if (b.op === "new") {
      if (await count(db, "n", ip, true) > 20) return J({ err: "slow" }, 429);
      const r = await db.prepare("INSERT INTO fam (h,made,p) VALUES (?1,?2,?3) ON CONFLICT(h) DO NOTHING").bind(h, now, await lock(b.key)).run();
      return r.meta.changes ? J({ ok: 1 }) : J({ err: "taken" }, 409);
    }
    const f = await auth(b, db, ip);
    if (f.res) return f.res;
    if (b.op === "rename") {
      if (typeof b.to !== "string" || !CODE.test(b.to) || /^\d{10}$/.test(b.to) || !PASS.test(b.next || "")) return J({ err: "data" }, 400);
      if (await count(db, "n", ip, true) > 20) return J({ err: "slow" }, 429);
      const t = await hex("bereishit-family|" + b.to), r = await db.prepare("INSERT INTO fam (h,made,p) VALUES (?1,?2,?3) ON CONFLICT(h) DO NOTHING").bind(t, now, await hex("bereishit-pass|" + b.to + "|" + b.next)).run();
      if (!r.meta.changes) return J({ err: "taken" }, 409);
      await db.batch([db.prepare("UPDATE kid SET h=?2 WHERE h=?1").bind(h, t), db.prepare("DELETE FROM fam WHERE h=?1").bind(h)]);
      try {
        await db.prepare("UPDATE own SET h=?2 WHERE h=?1").bind(h, t).run();
      } catch (e) {
      }
      return J({ ok: 1 });
    }
    if (b.op === "pass") {
      if (!PASS.test(b.next || "")) return J({ err: "data" }, 400);
      await db.prepare("UPDATE fam SET p=?2 WHERE h=?1").bind(h, await lock(b.next)).run();
      return J({ ok: 1 });
    }
    if (b.op === "pull") {
      const r = await db.prepare("SELECT id,rev,ts,data FROM kid WHERE h=?1").bind(h).all();
      return J({ ok: 1, kids: r.results });
    }
    if (b.op === "push") {
      if (!KID.test(b.id || "") || typeof b.data !== "string" || b.data.length > MAX_DATA || !Number.isInteger(b.rev) || b.rev < 0) return J({ err: "data" }, 400);
      let r;
      if (b.rev === 0) {
        const n = await db.prepare("SELECT COUNT(*) AS n FROM kid WHERE h=?1").bind(h).first();
        if (n.n >= MAX_KIDS * 3) return J({ err: "many" }, 409);
        r = await db.prepare("INSERT INTO kid (h,id,rev,ts,data) VALUES (?1,?2,1,?3,?4) ON CONFLICT(h,id) DO NOTHING").bind(h, b.id, now, b.data).run();
      } else r = await db.prepare("UPDATE kid SET rev=rev+1,ts=?3,data=?4 WHERE h=?1 AND id=?2 AND rev=?5").bind(h, b.id, now, b.data, b.rev).run();
      if (r.meta.changes) return J({ ok: 1, rev: b.rev + 1 });
      const c = await db.prepare("SELECT id,rev,ts,data FROM kid WHERE h=?1 AND id=?2").bind(h, b.id).first();
      return J({ err: "old", kid: c || null }, 409);
    }
    if (b.op === "erase") {
      await db.batch([db.prepare("DELETE FROM kid WHERE h=?1").bind(h), db.prepare("DELETE FROM fam WHERE h=?1").bind(h)]);
      return J({ ok: 1 });
    }
    return J({ err: "op" }, 400);
  } catch (e) {
    console.error(e);
    return J({ err: "db" }, 500);
  }
}
__name(onRequestPost, "onRequestPost");
__name2(onRequestPost, "onRequestPost");
var ID = /^[a-z0-9]{14}$/;
var LB = /^[\u05d0-\u05ea\u05b0-\u05bc\u05c1\u05c2\u05c7]{1,9}$/;
var day = /* @__PURE__ */ __name2((t) => new Intl.DateTimeFormat("en-CA", { timeZone: "Asia/Jerusalem" }).format(new Date(t)), "day");
var int = /* @__PURE__ */ __name2((x, a, b) => Number.isFinite(+x) ? Math.max(a, Math.min(b, Math.round(+x))) : a, "int");
var ok = false;
async function tables(db) {
  if (ok) return;
  await init(db);
  await db.batch([
    db.prepare("CREATE TABLE IF NOT EXISTS ses (s TEXT PRIMARY KEY, d TEXT NOT NULL, day TEXT NOT NULL, ts INTEGER NOT NULL, up INTEGER NOT NULL, t INTEGER NOT NULL, c TEXT NOT NULL, a INTEGER NOT NULL, st INTEGER NOT NULL, m INTEGER NOT NULL, ok INTEGER NOT NULL, bad INTEGER NOT NULL, mob INTEGER NOT NULL, v INTEGER NOT NULL)"),
    db.prepare("CREATE INDEX IF NOT EXISTS ses_day ON ses (day)"),
    db.prepare("CREATE TABLE IF NOT EXISTS letr (mon TEXT NOT NULL, l TEXT NOT NULL, ok INTEGER NOT NULL, bad INTEGER NOT NULL, PRIMARY KEY (mon, l))"),
    db.prepare("CREATE TABLE IF NOT EXISTS own (h TEXT PRIMARY KEY)"),
    db.prepare("CREATE TABLE IF NOT EXISTS setup (k TEXT PRIMARY KEY)")
  ]);
  ok = true;
}
__name(tables, "tables");
__name2(tables, "tables");
async function beat(b, request, db, ip) {
  if (!ID.test(b.s || "") || !ID.test(b.d || "")) return J({ err: "data" }, 400);
  const now = Date.now(), c = String(request.cf && request.cf.country || "XX").slice(0, 2), D = day(now);
  const v = [int(b.t, 0, 14400), int(b.a, 0, 18), int(b.st, 0, 40), int(b.m, 0, 400), int(b.ok, 0, 3e3), int(b.bad, 0, 3e3)];
  const r = await db.prepare("UPDATE ses SET up=?3, t=MAX(t,MIN(?4,(?3-ts)/1000+90)), a=?5, st=MAX(st,?6), m=MAX(m,?7), ok=MAX(ok,?8), bad=MAX(bad,?9) WHERE s=?1 AND d=?2").bind(b.s, b.d, now, ...v).run();
  if (!r.meta.changes) {
    if (await count(db, "v", ip, true) > 80) return J({ err: "slow" }, 429);
    await db.prepare("INSERT INTO ses (s,d,day,ts,up,t,c,a,st,m,ok,bad,mob,v) VALUES (?1,?2,?3,?4,?4,?5,?6,?7,?8,?9,?10,?11,?12,?13) ON CONFLICT(s) DO NOTHING").bind(b.s, b.d, D, now, Math.min(v[0], 180), c, ...v.slice(1), b.mob ? 1 : 0, int(b.v, 0, 9999)).run();
    if (Math.random() < 0.01) await db.prepare("DELETE FROM ses WHERE day<?1").bind(day(now - 400 * 864e5)).run();
  }
  if (b.L && typeof b.L === "object") {
    const q = Object.entries(b.L).filter(([l, x]) => LB.test(l) && Array.isArray(x)).slice(0, 40).map(([l, x]) => db.prepare("INSERT INTO letr (mon,l,ok,bad) VALUES (?1,?2,?3,?4) ON CONFLICT(mon,l) DO UPDATE SET ok=ok+?3,bad=bad+?4").bind(D.slice(0, 7), l, int(x[0], 0, 60), int(x[1], 0, 60)));
    if (q.length && await count(db, "l", ip, true) <= 120) await db.batch(q);
  }
  return J({ ok: 1 });
}
__name(beat, "beat");
__name2(beat, "beat");
var TOT = "SELECT COUNT(*) visits, COUNT(DISTINCT d) devs, COALESCE(SUM(t>=30),0) plays, COUNT(DISTINCT CASE WHEN t>=30 THEN d END) players, COALESCE(SUM(t),0) secs, COALESCE(SUM(ok),0) ok, COALESCE(SUM(bad),0) bad, COALESCE(MAX(t),0) longest, COALESCE(SUM(m),0) missions FROM ses WHERE day>=?1 AND day<=?2";
async function report(db, n) {
  const now = Date.now(), a = day(now - (n - 1) * 864e5), z = day(now), pa = day(now - (2 * n - 1) * 864e5), pz = day(now - n * 864e5), P = "FROM ses WHERE day>=?1 AND day<=?2 AND t>=30";
  const Q = [
    TOT,
    "SELECT day, COUNT(DISTINCT d) visitors, COUNT(DISTINCT CASE WHEN t>=30 THEN d END) players, SUM(t) secs FROM ses WHERE day>=?1 AND day<=?2 GROUP BY day ORDER BY day",
    "SELECT c, COUNT(DISTINCT d) n, SUM(t) secs FROM ses WHERE day>=?1 AND day<=?2 GROUP BY c ORDER BY n DESC, secs DESC LIMIT 60",
    `SELECT CASE WHEN t<120 THEN 0 WHEN t<300 THEN 1 WHEN t<600 THEN 2 WHEN t<900 THEN 3 WHEN t<1200 THEN 4 WHEN t<1800 THEN 5 ELSE 6 END b, COUNT(*) n ${P} GROUP BY b`,
    `SELECT a, COUNT(DISTINCT d) n, SUM(t) secs ${P} GROUP BY a ORDER BY a`,
    `SELECT m, COUNT(*) n FROM (SELECT d, MAX(st) m ${P} GROUP BY d) GROUP BY m ORDER BY m`,
    `SELECT COUNT(*) n FROM (SELECT d ${P} GROUP BY d HAVING COUNT(DISTINCT day)>=2)`,
    `SELECT t ${P} ORDER BY t LIMIT 1 OFFSET (SELECT COUNT(*)/2 ${P})`,
    `SELECT COUNT(DISTINCT CASE WHEN mob=1 THEN d END) mob, COUNT(DISTINCT d) n ${P}`,
    `SELECT CAST(strftime('%H', ts/1000, 'unixepoch') AS INTEGER) h, COUNT(*) n ${P} GROUP BY h`
  ];
  const R = await db.batch([
    ...Q.map((q) => db.prepare(q).bind(a, z)),
    db.prepare(TOT).bind(pa, pz),
    db.prepare("SELECT l, SUM(ok) ok, SUM(bad) bad FROM letr WHERE mon>=?1 GROUP BY l HAVING SUM(ok)+SUM(bad)>=10 ORDER BY 1.0*SUM(bad)/(SUM(ok)+SUM(bad)) DESC LIMIT 12").bind(a.slice(0, 7)),
    db.prepare("SELECT (SELECT COUNT(*) FROM fam) fams, (SELECT COUNT(*) FROM kid) kids, (SELECT MIN(day) FROM ses) since")
  ]);
  const r = R.map((x) => x.results);
  return { ok: 1, from: a, to: z, days: n, tot: r[0][0], byday: r[1], country: r[2], len: r[3], age: r[4], stage: r[5], back: r[6][0].n, median: r[7][0] ? r[7][0].t : 0, mob: r[8][0], hour: r[9], prev: r[10][0], letters: r[11], all: r[12][0] };
}
__name(report, "report");
__name2(report, "report");
async function onRequestPost2({ request, env }) {
  if (!env.DB) return J({ err: "off" }, 503);
  const o = request.headers.get("origin");
  if (o && o !== new URL(request.url).origin) return J({ err: "origin" }, 403);
  let b;
  try {
    const t = await request.text();
    if (t.length > 8e3) return J({ err: "big" }, 413);
    b = JSON.parse(t);
  } catch (e) {
    return J({ err: "json" }, 400);
  }
  if (!b || typeof b !== "object") return J({ err: "json" }, 400);
  try {
    const db = env.DB, ip = request.headers.get("cf-connecting-ip") || "?";
    await tables(db);
    if (b.op === "beat") return await beat(b, request, db, ip);
    if (b.op === "report" || b.op === "claim") {
      const f = await auth(b, db, ip);
      if (f.res) return f.res;
      if (b.op === "claim") {
        if (typeof b.token !== "string" || await count(db, "c", ip, true) > 10) return J({ err: "token" }, 403);
        const r = await db.prepare("DELETE FROM setup WHERE k=?1").bind(await hex("bereishit-own|" + b.token)).run();
        if (!r.meta.changes) return J({ err: "token" }, 403);
        await db.prepare("INSERT INTO own (h) VALUES (?1) ON CONFLICT(h) DO NOTHING").bind(f.h).run();
      }
      if (!await db.prepare("SELECT h FROM own WHERE h=?1").bind(f.h).first()) return J({ err: "owner" }, 403);
      return J(await report(db, [7, 30, 90, 365].includes(b.days) ? b.days : 30));
    }
    return J({ err: "op" }, 400);
  } catch (e) {
    console.error(e);
    return J({ err: "db" }, 500);
  }
}
__name(onRequestPost2, "onRequestPost2");
__name2(onRequestPost2, "onRequestPost");
var routes = [
  {
    routePath: "/api/family",
    mountPath: "/api",
    method: "POST",
    middlewares: [],
    modules: [onRequestPost]
  },
  {
    routePath: "/api/stat",
    mountPath: "/api",
    method: "POST",
    middlewares: [],
    modules: [onRequestPost2]
  }
];
function lexer(str) {
  var tokens = [];
  var i = 0;
  while (i < str.length) {
    var char = str[i];
    if (char === "*" || char === "+" || char === "?") {
      tokens.push({ type: "MODIFIER", index: i, value: str[i++] });
      continue;
    }
    if (char === "\\") {
      tokens.push({ type: "ESCAPED_CHAR", index: i++, value: str[i++] });
      continue;
    }
    if (char === "{") {
      tokens.push({ type: "OPEN", index: i, value: str[i++] });
      continue;
    }
    if (char === "}") {
      tokens.push({ type: "CLOSE", index: i, value: str[i++] });
      continue;
    }
    if (char === ":") {
      var name = "";
      var j = i + 1;
      while (j < str.length) {
        var code = str.charCodeAt(j);
        if (
          // `0-9`
          code >= 48 && code <= 57 || // `A-Z`
          code >= 65 && code <= 90 || // `a-z`
          code >= 97 && code <= 122 || // `_`
          code === 95
        ) {
          name += str[j++];
          continue;
        }
        break;
      }
      if (!name)
        throw new TypeError("Missing parameter name at ".concat(i));
      tokens.push({ type: "NAME", index: i, value: name });
      i = j;
      continue;
    }
    if (char === "(") {
      var count2 = 1;
      var pattern = "";
      var j = i + 1;
      if (str[j] === "?") {
        throw new TypeError('Pattern cannot start with "?" at '.concat(j));
      }
      while (j < str.length) {
        if (str[j] === "\\") {
          pattern += str[j++] + str[j++];
          continue;
        }
        if (str[j] === ")") {
          count2--;
          if (count2 === 0) {
            j++;
            break;
          }
        } else if (str[j] === "(") {
          count2++;
          if (str[j + 1] !== "?") {
            throw new TypeError("Capturing groups are not allowed at ".concat(j));
          }
        }
        pattern += str[j++];
      }
      if (count2)
        throw new TypeError("Unbalanced pattern at ".concat(i));
      if (!pattern)
        throw new TypeError("Missing pattern at ".concat(i));
      tokens.push({ type: "PATTERN", index: i, value: pattern });
      i = j;
      continue;
    }
    tokens.push({ type: "CHAR", index: i, value: str[i++] });
  }
  tokens.push({ type: "END", index: i, value: "" });
  return tokens;
}
__name(lexer, "lexer");
__name2(lexer, "lexer");
function parse(str, options) {
  if (options === void 0) {
    options = {};
  }
  var tokens = lexer(str);
  var _a = options.prefixes, prefixes = _a === void 0 ? "./" : _a, _b = options.delimiter, delimiter = _b === void 0 ? "/#?" : _b;
  var result = [];
  var key = 0;
  var i = 0;
  var path = "";
  var tryConsume = /* @__PURE__ */ __name2(function(type) {
    if (i < tokens.length && tokens[i].type === type)
      return tokens[i++].value;
  }, "tryConsume");
  var mustConsume = /* @__PURE__ */ __name2(function(type) {
    var value2 = tryConsume(type);
    if (value2 !== void 0)
      return value2;
    var _a2 = tokens[i], nextType = _a2.type, index = _a2.index;
    throw new TypeError("Unexpected ".concat(nextType, " at ").concat(index, ", expected ").concat(type));
  }, "mustConsume");
  var consumeText = /* @__PURE__ */ __name2(function() {
    var result2 = "";
    var value2;
    while (value2 = tryConsume("CHAR") || tryConsume("ESCAPED_CHAR")) {
      result2 += value2;
    }
    return result2;
  }, "consumeText");
  var isSafe = /* @__PURE__ */ __name2(function(value2) {
    for (var _i = 0, delimiter_1 = delimiter; _i < delimiter_1.length; _i++) {
      var char2 = delimiter_1[_i];
      if (value2.indexOf(char2) > -1)
        return true;
    }
    return false;
  }, "isSafe");
  var safePattern = /* @__PURE__ */ __name2(function(prefix2) {
    var prev = result[result.length - 1];
    var prevText = prefix2 || (prev && typeof prev === "string" ? prev : "");
    if (prev && !prevText) {
      throw new TypeError('Must have text between two parameters, missing text after "'.concat(prev.name, '"'));
    }
    if (!prevText || isSafe(prevText))
      return "[^".concat(escapeString(delimiter), "]+?");
    return "(?:(?!".concat(escapeString(prevText), ")[^").concat(escapeString(delimiter), "])+?");
  }, "safePattern");
  while (i < tokens.length) {
    var char = tryConsume("CHAR");
    var name = tryConsume("NAME");
    var pattern = tryConsume("PATTERN");
    if (name || pattern) {
      var prefix = char || "";
      if (prefixes.indexOf(prefix) === -1) {
        path += prefix;
        prefix = "";
      }
      if (path) {
        result.push(path);
        path = "";
      }
      result.push({
        name: name || key++,
        prefix,
        suffix: "",
        pattern: pattern || safePattern(prefix),
        modifier: tryConsume("MODIFIER") || ""
      });
      continue;
    }
    var value = char || tryConsume("ESCAPED_CHAR");
    if (value) {
      path += value;
      continue;
    }
    if (path) {
      result.push(path);
      path = "";
    }
    var open = tryConsume("OPEN");
    if (open) {
      var prefix = consumeText();
      var name_1 = tryConsume("NAME") || "";
      var pattern_1 = tryConsume("PATTERN") || "";
      var suffix = consumeText();
      mustConsume("CLOSE");
      result.push({
        name: name_1 || (pattern_1 ? key++ : ""),
        pattern: name_1 && !pattern_1 ? safePattern(prefix) : pattern_1,
        prefix,
        suffix,
        modifier: tryConsume("MODIFIER") || ""
      });
      continue;
    }
    mustConsume("END");
  }
  return result;
}
__name(parse, "parse");
__name2(parse, "parse");
function match(str, options) {
  var keys = [];
  var re = pathToRegexp(str, keys, options);
  return regexpToFunction(re, keys, options);
}
__name(match, "match");
__name2(match, "match");
function regexpToFunction(re, keys, options) {
  if (options === void 0) {
    options = {};
  }
  var _a = options.decode, decode = _a === void 0 ? function(x) {
    return x;
  } : _a;
  return function(pathname) {
    var m = re.exec(pathname);
    if (!m)
      return false;
    var path = m[0], index = m.index;
    var params = /* @__PURE__ */ Object.create(null);
    var _loop_1 = /* @__PURE__ */ __name2(function(i2) {
      if (m[i2] === void 0)
        return "continue";
      var key = keys[i2 - 1];
      if (key.modifier === "*" || key.modifier === "+") {
        params[key.name] = m[i2].split(key.prefix + key.suffix).map(function(value) {
          return decode(value, key);
        });
      } else {
        params[key.name] = decode(m[i2], key);
      }
    }, "_loop_1");
    for (var i = 1; i < m.length; i++) {
      _loop_1(i);
    }
    return { path, index, params };
  };
}
__name(regexpToFunction, "regexpToFunction");
__name2(regexpToFunction, "regexpToFunction");
function escapeString(str) {
  return str.replace(/([.+*?=^!:${}()[\]|/\\])/g, "\\$1");
}
__name(escapeString, "escapeString");
__name2(escapeString, "escapeString");
function flags(options) {
  return options && options.sensitive ? "" : "i";
}
__name(flags, "flags");
__name2(flags, "flags");
function regexpToRegexp(path, keys) {
  if (!keys)
    return path;
  var groupsRegex = /\((?:\?<(.*?)>)?(?!\?)/g;
  var index = 0;
  var execResult = groupsRegex.exec(path.source);
  while (execResult) {
    keys.push({
      // Use parenthesized substring match if available, index otherwise
      name: execResult[1] || index++,
      prefix: "",
      suffix: "",
      modifier: "",
      pattern: ""
    });
    execResult = groupsRegex.exec(path.source);
  }
  return path;
}
__name(regexpToRegexp, "regexpToRegexp");
__name2(regexpToRegexp, "regexpToRegexp");
function arrayToRegexp(paths, keys, options) {
  var parts = paths.map(function(path) {
    return pathToRegexp(path, keys, options).source;
  });
  return new RegExp("(?:".concat(parts.join("|"), ")"), flags(options));
}
__name(arrayToRegexp, "arrayToRegexp");
__name2(arrayToRegexp, "arrayToRegexp");
function stringToRegexp(path, keys, options) {
  return tokensToRegexp(parse(path, options), keys, options);
}
__name(stringToRegexp, "stringToRegexp");
__name2(stringToRegexp, "stringToRegexp");
function tokensToRegexp(tokens, keys, options) {
  if (options === void 0) {
    options = {};
  }
  var _a = options.strict, strict = _a === void 0 ? false : _a, _b = options.start, start = _b === void 0 ? true : _b, _c = options.end, end = _c === void 0 ? true : _c, _d = options.encode, encode = _d === void 0 ? function(x) {
    return x;
  } : _d, _e = options.delimiter, delimiter = _e === void 0 ? "/#?" : _e, _f = options.endsWith, endsWith = _f === void 0 ? "" : _f;
  var endsWithRe = "[".concat(escapeString(endsWith), "]|$");
  var delimiterRe = "[".concat(escapeString(delimiter), "]");
  var route = start ? "^" : "";
  for (var _i = 0, tokens_1 = tokens; _i < tokens_1.length; _i++) {
    var token = tokens_1[_i];
    if (typeof token === "string") {
      route += escapeString(encode(token));
    } else {
      var prefix = escapeString(encode(token.prefix));
      var suffix = escapeString(encode(token.suffix));
      if (token.pattern) {
        if (keys)
          keys.push(token);
        if (prefix || suffix) {
          if (token.modifier === "+" || token.modifier === "*") {
            var mod = token.modifier === "*" ? "?" : "";
            route += "(?:".concat(prefix, "((?:").concat(token.pattern, ")(?:").concat(suffix).concat(prefix, "(?:").concat(token.pattern, "))*)").concat(suffix, ")").concat(mod);
          } else {
            route += "(?:".concat(prefix, "(").concat(token.pattern, ")").concat(suffix, ")").concat(token.modifier);
          }
        } else {
          if (token.modifier === "+" || token.modifier === "*") {
            throw new TypeError('Can not repeat "'.concat(token.name, '" without a prefix and suffix'));
          }
          route += "(".concat(token.pattern, ")").concat(token.modifier);
        }
      } else {
        route += "(?:".concat(prefix).concat(suffix, ")").concat(token.modifier);
      }
    }
  }
  if (end) {
    if (!strict)
      route += "".concat(delimiterRe, "?");
    route += !options.endsWith ? "$" : "(?=".concat(endsWithRe, ")");
  } else {
    var endToken = tokens[tokens.length - 1];
    var isEndDelimited = typeof endToken === "string" ? delimiterRe.indexOf(endToken[endToken.length - 1]) > -1 : endToken === void 0;
    if (!strict) {
      route += "(?:".concat(delimiterRe, "(?=").concat(endsWithRe, "))?");
    }
    if (!isEndDelimited) {
      route += "(?=".concat(delimiterRe, "|").concat(endsWithRe, ")");
    }
  }
  return new RegExp(route, flags(options));
}
__name(tokensToRegexp, "tokensToRegexp");
__name2(tokensToRegexp, "tokensToRegexp");
function pathToRegexp(path, keys, options) {
  if (path instanceof RegExp)
    return regexpToRegexp(path, keys);
  if (Array.isArray(path))
    return arrayToRegexp(path, keys, options);
  return stringToRegexp(path, keys, options);
}
__name(pathToRegexp, "pathToRegexp");
__name2(pathToRegexp, "pathToRegexp");
var escapeRegex = /[.+?^${}()|[\]\\]/g;
function getOriginalPathPrefix(requestPath, normalizedPrefix) {
  let end = 0;
  for (let index = 0; index < normalizedPrefix.length; index++) {
    end++;
    if (normalizedPrefix[index] === "/") {
      while (requestPath[end] === "/") {
        end++;
      }
    }
  }
  return requestPath.slice(0, end);
}
__name(getOriginalPathPrefix, "getOriginalPathPrefix");
__name2(getOriginalPathPrefix, "getOriginalPathPrefix");
function* executeRequest(request) {
  const requestPath = new URL(request.url).pathname;
  const normalizedRequestPath = requestPath.replace(/\/+/g, "/");
  for (const route of [...routes].reverse()) {
    if (route.method && route.method !== request.method) {
      continue;
    }
    const routeMatcher = match(route.routePath.replace(escapeRegex, "\\$&"), {
      end: false
    });
    const mountMatcher = match(route.mountPath.replace(escapeRegex, "\\$&"), {
      end: false
    });
    const matchResult = routeMatcher(requestPath) || routeMatcher(normalizedRequestPath);
    const originalMountMatch = mountMatcher(requestPath);
    const mountMatchResult = originalMountMatch || mountMatcher(normalizedRequestPath);
    if (matchResult && mountMatchResult) {
      const path = originalMountMatch ? originalMountMatch.path : getOriginalPathPrefix(requestPath, mountMatchResult.path);
      for (const handler of route.middlewares.flat()) {
        yield {
          handler,
          params: matchResult.params,
          path
        };
      }
    }
  }
  for (const route of routes) {
    if (route.method && route.method !== request.method) {
      continue;
    }
    const routeMatcher = match(route.routePath.replace(escapeRegex, "\\$&"), {
      end: true
    });
    const mountMatcher = match(route.mountPath.replace(escapeRegex, "\\$&"), {
      end: false
    });
    const matchResult = routeMatcher(requestPath);
    const mountMatchResult = mountMatcher(requestPath);
    if (matchResult && mountMatchResult && route.modules.length) {
      for (const handler of route.modules.flat()) {
        yield {
          handler,
          params: matchResult.params,
          path: matchResult.path
        };
      }
      break;
    }
  }
}
__name(executeRequest, "executeRequest");
__name2(executeRequest, "executeRequest");
var pages_template_worker_default = {
  async fetch(originalRequest, env, workerContext) {
    let request = originalRequest;
    const handlerIterator = executeRequest(request);
    let data = {};
    let isFailOpen = false;
    const next = /* @__PURE__ */ __name2(async (input, init2) => {
      if (input !== void 0) {
        let url = input;
        if (typeof input === "string") {
          url = new URL(input, request.url).toString();
        }
        request = new Request(url, init2);
      }
      const result = handlerIterator.next();
      if (result.done === false) {
        const { handler, params, path } = result.value;
        const context = {
          request: new Request(request.clone()),
          functionPath: path,
          next,
          params,
          get data() {
            return data;
          },
          set data(value) {
            if (typeof value !== "object" || value === null) {
              throw new Error("context.data must be an object");
            }
            data = value;
          },
          env,
          waitUntil: workerContext.waitUntil.bind(workerContext),
          passThroughOnException: /* @__PURE__ */ __name2(() => {
            isFailOpen = true;
          }, "passThroughOnException")
        };
        const response = await handler(context);
        if (!(response instanceof Response)) {
          throw new Error("Your Pages function should return a Response");
        }
        return cloneResponse(response);
      } else if ("ASSETS") {
        const response = await env["ASSETS"].fetch(request);
        return cloneResponse(response);
      } else {
        const response = await fetch(request);
        return cloneResponse(response);
      }
    }, "next");
    try {
      return await next();
    } catch (error) {
      if (isFailOpen) {
        const response = await env["ASSETS"].fetch(request);
        return cloneResponse(response);
      }
      throw error;
    }
  }
};
var cloneResponse = /* @__PURE__ */ __name2((response) => (
  // https://fetch.spec.whatwg.org/#null-body-status
  new Response(
    [101, 204, 205, 304].includes(response.status) ? null : response.body,
    response
  )
), "cloneResponse");
var drainBody = /* @__PURE__ */ __name2(async (request, env, _ctx, middlewareCtx) => {
  try {
    return await middlewareCtx.next(request, env);
  } finally {
    try {
      if (request.body !== null && !request.bodyUsed) {
        const reader = request.body.getReader();
        while (!(await reader.read()).done) {
        }
      }
    } catch (e) {
      console.error("Failed to drain the unused request body.", e);
    }
  }
}, "drainBody");
var middleware_ensure_req_body_drained_default = drainBody;
function reduceError(e) {
  return {
    name: e?.name,
    message: e?.message ?? String(e),
    stack: e?.stack,
    cause: e?.cause === void 0 ? void 0 : reduceError(e.cause)
  };
}
__name(reduceError, "reduceError");
__name2(reduceError, "reduceError");
var jsonError = /* @__PURE__ */ __name2(async (request, env, _ctx, middlewareCtx) => {
  try {
    return await middlewareCtx.next(request, env);
  } catch (e) {
    const error = reduceError(e);
    const body = JSON.stringify(error);
    const headers = {
      "Content-Type": "application/json",
      "MF-Experimental-Error-Stack": "true"
    };
    const encoded = encodeURIComponent(body);
    if (encoded.length <= 8192) {
      headers["MF-Experimental-Error-Stack-Payload"] = encoded;
    }
    return new Response(body, { status: 500, headers });
  }
}, "jsonError");
var middleware_miniflare3_json_error_default = jsonError;
var __INTERNAL_WRANGLER_MIDDLEWARE__ = [
  middleware_ensure_req_body_drained_default,
  middleware_miniflare3_json_error_default
];
var middleware_insertion_facade_default = pages_template_worker_default;
var __facade_middleware__ = [];
function __facade_register__(...args) {
  __facade_middleware__.push(...args.flat());
}
__name(__facade_register__, "__facade_register__");
__name2(__facade_register__, "__facade_register__");
function __facade_invokeChain__(request, env, ctx, dispatch, middlewareChain) {
  const [head, ...tail] = middlewareChain;
  const middlewareCtx = {
    dispatch,
    next(newRequest, newEnv) {
      return __facade_invokeChain__(newRequest, newEnv, ctx, dispatch, tail);
    }
  };
  return head(request, env, ctx, middlewareCtx);
}
__name(__facade_invokeChain__, "__facade_invokeChain__");
__name2(__facade_invokeChain__, "__facade_invokeChain__");
function __facade_invoke__(request, env, ctx, dispatch, finalMiddleware) {
  return __facade_invokeChain__(request, env, ctx, dispatch, [
    ...__facade_middleware__,
    finalMiddleware
  ]);
}
__name(__facade_invoke__, "__facade_invoke__");
__name2(__facade_invoke__, "__facade_invoke__");
var __Facade_ScheduledController__ = class ___Facade_ScheduledController__ {
  static {
    __name(this, "___Facade_ScheduledController__");
  }
  constructor(scheduledTime, cron, noRetry) {
    this.scheduledTime = scheduledTime;
    this.cron = cron;
    this.#noRetry = noRetry;
  }
  scheduledTime;
  cron;
  static {
    __name2(this, "__Facade_ScheduledController__");
  }
  #noRetry;
  noRetry() {
    if (!(this instanceof ___Facade_ScheduledController__)) {
      throw new TypeError("Illegal invocation");
    }
    this.#noRetry();
  }
};
function wrapExportedHandler(worker) {
  if (__INTERNAL_WRANGLER_MIDDLEWARE__ === void 0 || __INTERNAL_WRANGLER_MIDDLEWARE__.length === 0) {
    return worker;
  }
  for (const middleware of __INTERNAL_WRANGLER_MIDDLEWARE__) {
    __facade_register__(middleware);
  }
  const fetchDispatcher = /* @__PURE__ */ __name2(function(request, env, ctx) {
    if (worker.fetch === void 0) {
      throw new Error("Handler does not export a fetch() function.");
    }
    return worker.fetch(request, env, ctx);
  }, "fetchDispatcher");
  return {
    ...worker,
    fetch(request, env, ctx) {
      const dispatcher = /* @__PURE__ */ __name2(function(type, init2) {
        if (type === "scheduled" && worker.scheduled !== void 0) {
          const controller = new __Facade_ScheduledController__(
            Date.now(),
            init2.cron ?? "",
            () => {
            }
          );
          return worker.scheduled(controller, env, ctx);
        }
      }, "dispatcher");
      return __facade_invoke__(request, env, ctx, dispatcher, fetchDispatcher);
    }
  };
}
__name(wrapExportedHandler, "wrapExportedHandler");
__name2(wrapExportedHandler, "wrapExportedHandler");
function wrapWorkerEntrypoint(klass) {
  if (__INTERNAL_WRANGLER_MIDDLEWARE__ === void 0 || __INTERNAL_WRANGLER_MIDDLEWARE__.length === 0) {
    return klass;
  }
  for (const middleware of __INTERNAL_WRANGLER_MIDDLEWARE__) {
    __facade_register__(middleware);
  }
  return class extends klass {
    #fetchDispatcher = /* @__PURE__ */ __name2((request, env, ctx) => {
      this.env = env;
      this.ctx = ctx;
      if (super.fetch === void 0) {
        throw new Error("Entrypoint class does not define a fetch() function.");
      }
      return super.fetch(request);
    }, "#fetchDispatcher");
    #dispatcher = /* @__PURE__ */ __name2((type, init2) => {
      if (type === "scheduled" && super.scheduled !== void 0) {
        const controller = new __Facade_ScheduledController__(
          Date.now(),
          init2.cron ?? "",
          () => {
          }
        );
        return super.scheduled(controller);
      }
    }, "#dispatcher");
    fetch(request) {
      return __facade_invoke__(
        request,
        this.env,
        this.ctx,
        this.#dispatcher,
        this.#fetchDispatcher
      );
    }
  };
}
__name(wrapWorkerEntrypoint, "wrapWorkerEntrypoint");
__name2(wrapWorkerEntrypoint, "wrapWorkerEntrypoint");
var WRAPPED_ENTRY;
if (typeof middleware_insertion_facade_default === "object") {
  WRAPPED_ENTRY = wrapExportedHandler(middleware_insertion_facade_default);
} else if (typeof middleware_insertion_facade_default === "function") {
  WRAPPED_ENTRY = wrapWorkerEntrypoint(middleware_insertion_facade_default);
}
var middleware_loader_entry_default = WRAPPED_ENTRY;

// ../cf/node_modules/wrangler/templates/middleware/middleware-ensure-req-body-drained.ts
var drainBody2 = /* @__PURE__ */ __name(async (request, env, _ctx, middlewareCtx) => {
  try {
    return await middlewareCtx.next(request, env);
  } finally {
    try {
      if (request.body !== null && !request.bodyUsed) {
        const reader = request.body.getReader();
        while (!(await reader.read()).done) {
        }
      }
    } catch (e) {
      console.error("Failed to drain the unused request body.", e);
    }
  }
}, "drainBody");
var middleware_ensure_req_body_drained_default2 = drainBody2;

// ../cf/node_modules/wrangler/templates/middleware/middleware-miniflare3-json-error.ts
function reduceError2(e) {
  return {
    name: e?.name,
    message: e?.message ?? String(e),
    stack: e?.stack,
    cause: e?.cause === void 0 ? void 0 : reduceError2(e.cause)
  };
}
__name(reduceError2, "reduceError");
var jsonError2 = /* @__PURE__ */ __name(async (request, env, _ctx, middlewareCtx) => {
  try {
    return await middlewareCtx.next(request, env);
  } catch (e) {
    const error = reduceError2(e);
    const body = JSON.stringify(error);
    const headers = {
      "Content-Type": "application/json",
      "MF-Experimental-Error-Stack": "true"
    };
    const encoded = encodeURIComponent(body);
    if (encoded.length <= 8192) {
      headers["MF-Experimental-Error-Stack-Payload"] = encoded;
    }
    return new Response(body, { status: 500, headers });
  }
}, "jsonError");
var middleware_miniflare3_json_error_default2 = jsonError2;

// .wrangler/tmp/bundle-COjCIS/middleware-insertion-facade.js
var __INTERNAL_WRANGLER_MIDDLEWARE__2 = [
  middleware_ensure_req_body_drained_default2,
  middleware_miniflare3_json_error_default2
];
var middleware_insertion_facade_default2 = middleware_loader_entry_default;

// ../cf/node_modules/wrangler/templates/middleware/common.ts
var __facade_middleware__2 = [];
function __facade_register__2(...args) {
  __facade_middleware__2.push(...args.flat());
}
__name(__facade_register__2, "__facade_register__");
function __facade_invokeChain__2(request, env, ctx, dispatch, middlewareChain) {
  const [head, ...tail] = middlewareChain;
  const middlewareCtx = {
    dispatch,
    next(newRequest, newEnv) {
      return __facade_invokeChain__2(newRequest, newEnv, ctx, dispatch, tail);
    }
  };
  return head(request, env, ctx, middlewareCtx);
}
__name(__facade_invokeChain__2, "__facade_invokeChain__");
function __facade_invoke__2(request, env, ctx, dispatch, finalMiddleware) {
  return __facade_invokeChain__2(request, env, ctx, dispatch, [
    ...__facade_middleware__2,
    finalMiddleware
  ]);
}
__name(__facade_invoke__2, "__facade_invoke__");

// .wrangler/tmp/bundle-COjCIS/middleware-loader.entry.ts
var __Facade_ScheduledController__2 = class ___Facade_ScheduledController__2 {
  constructor(scheduledTime, cron, noRetry) {
    this.scheduledTime = scheduledTime;
    this.cron = cron;
    this.#noRetry = noRetry;
  }
  scheduledTime;
  cron;
  static {
    __name(this, "__Facade_ScheduledController__");
  }
  #noRetry;
  noRetry() {
    if (!(this instanceof ___Facade_ScheduledController__2)) {
      throw new TypeError("Illegal invocation");
    }
    this.#noRetry();
  }
};
function wrapExportedHandler2(worker) {
  if (__INTERNAL_WRANGLER_MIDDLEWARE__2 === void 0 || __INTERNAL_WRANGLER_MIDDLEWARE__2.length === 0) {
    return worker;
  }
  for (const middleware of __INTERNAL_WRANGLER_MIDDLEWARE__2) {
    __facade_register__2(middleware);
  }
  const fetchDispatcher = /* @__PURE__ */ __name(function(request, env, ctx) {
    if (worker.fetch === void 0) {
      throw new Error("Handler does not export a fetch() function.");
    }
    return worker.fetch(request, env, ctx);
  }, "fetchDispatcher");
  return {
    ...worker,
    fetch(request, env, ctx) {
      const dispatcher = /* @__PURE__ */ __name(function(type, init2) {
        if (type === "scheduled" && worker.scheduled !== void 0) {
          const controller = new __Facade_ScheduledController__2(
            Date.now(),
            init2.cron ?? "",
            () => {
            }
          );
          return worker.scheduled(controller, env, ctx);
        }
      }, "dispatcher");
      return __facade_invoke__2(request, env, ctx, dispatcher, fetchDispatcher);
    }
  };
}
__name(wrapExportedHandler2, "wrapExportedHandler");
function wrapWorkerEntrypoint2(klass) {
  if (__INTERNAL_WRANGLER_MIDDLEWARE__2 === void 0 || __INTERNAL_WRANGLER_MIDDLEWARE__2.length === 0) {
    return klass;
  }
  for (const middleware of __INTERNAL_WRANGLER_MIDDLEWARE__2) {
    __facade_register__2(middleware);
  }
  return class extends klass {
    #fetchDispatcher = /* @__PURE__ */ __name((request, env, ctx) => {
      this.env = env;
      this.ctx = ctx;
      if (super.fetch === void 0) {
        throw new Error("Entrypoint class does not define a fetch() function.");
      }
      return super.fetch(request);
    }, "#fetchDispatcher");
    #dispatcher = /* @__PURE__ */ __name((type, init2) => {
      if (type === "scheduled" && super.scheduled !== void 0) {
        const controller = new __Facade_ScheduledController__2(
          Date.now(),
          init2.cron ?? "",
          () => {
          }
        );
        return super.scheduled(controller);
      }
    }, "#dispatcher");
    fetch(request) {
      return __facade_invoke__2(
        request,
        this.env,
        this.ctx,
        this.#dispatcher,
        this.#fetchDispatcher
      );
    }
  };
}
__name(wrapWorkerEntrypoint2, "wrapWorkerEntrypoint");
var WRAPPED_ENTRY2;
if (typeof middleware_insertion_facade_default2 === "object") {
  WRAPPED_ENTRY2 = wrapExportedHandler2(middleware_insertion_facade_default2);
} else if (typeof middleware_insertion_facade_default2 === "function") {
  WRAPPED_ENTRY2 = wrapWorkerEntrypoint2(middleware_insertion_facade_default2);
}
var middleware_loader_entry_default2 = WRAPPED_ENTRY2;
export {
  __INTERNAL_WRANGLER_MIDDLEWARE__2 as __INTERNAL_WRANGLER_MIDDLEWARE__,
  middleware_loader_entry_default2 as default
};
//# sourceMappingURL=functionsWorker-0.6066190656044674.js.map
