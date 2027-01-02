// Shape Chicago API: anonymous plan gallery, "what other people chose", neighborhood stats, and private feedback.
// Static files are served by Workers Assets; only /api/* reaches this script.
// What people type: a shared plan may carry a name and an optional "by" name, both checked in worker/names.js (no
// swearing or slurs, no links or contact details, nothing that looks official); three reports from different people
// hide them again. Feedback is stored privately (read with GET /api/feedback?key=<FEEDBACK_KEY>, a Worker secret).
// Whoever shares a plan gets a private token (kept in their browser) that lets them delete it later.

const BIT_KEYS = ["build","stair","adu","lots","pre","permits","mpls","camb","small","park","vac","social","comm","mega","down","pmin","mora","rentc","xfer","vland"];
const B32 = "0123456789abcdefghijklmnopqrstuv";
const CODE_RE = /^(?:(?:u4[0-9a-o]{39}[0-4][0-4][0-4][0-3][0-2][0-2][0-9a-v]{3}|u5[0-9a-o]{39}[0-5][0-4][0-4][0-3][0-2][0-2][0-9a-v]{4})[0-2][0-4]|u6[0-6]{77}[0-6][0-4][0-4][0-3][0-2][0-3][0-9a-v]{4}[0-4][0-4][0-3]{10})$/;
const NAMECOLS = "CASE WHEN nameoff = 1 THEN NULL ELSE title END AS title, CASE WHEN nameoff = 1 THEN NULL ELSE author END AS author";
const COLS = "id, code, homes, grade, hood, likes, ts, rent, rentno, aff, nm, " + NAMECOLS;
const SCOLS = "id, kind, code, stats, nm, likes, ts, " + NAMECOLS;
const TOK = /^[0-9a-f]{32}$/;
/* Plans from the campaigns for mayor (Dec. 29, 2026): budget, transit and housing. Each campaign has one private link, /campaign/#<token>; whoever
   holds it can edit the draft and send it. Tokens are random and made here the first time the owner opens the inbox, so none is ever in the public repo.
   A draft is never shown anywhere. "sent" is the copy the campaign chose to send, kept as written. "pub" is what their page on /mayor/ shows: the
   finished sheet, made from the sent copy in the owner's browser when he publishes it, so its numbers are ours and stay as they were that day.
   No word limits (owner, Dec. 29); the caps below only stop someone filling the database. Ballot order, as on /mayor/. */
const CAMPS = {kelly: "John Kelly", giannoulias: "Alexi Giannoulias", brewer: "Matt Brewer", wilson: "Willie Wilson", quigley: "Mike Quigley", johnson: "Brandon Johnson", mendoza: "Susana Mendoza",
  nee: "Lisa Nee", quinlan: "William Quinlan", pappas: "Maria Pappas", holberg: "Joe Holberg", ma: "Zoe Ma", carter: "Danielle Carter-Walters", cardenas: "George Cardenas"};
const CTOK = /^[0-9a-f]{24}$/, CLONG = 60000, CBIG = 1500000;
const said = (s, n = CLONG) => String(s == null ? "" : s).replace(/\r\n?/g, "\n").replace(/[\u0000-\u0009\u000b-\u001f\u007f\u200b-\u200f\u202a-\u202e\u2066-\u2069]/g, " ").replace(/\n{3,}/g, "\n\n").trim().slice(0, n);
const line1 = (s, n) => said(s, n).replace(/\n/g, " "), obj = o => o && typeof o === "object" && !Array.isArray(o) ? o : {};
function campPlan(b){          // only the fields the form has; anything else is dropped
  const code = String(b && b.code || ""); if (code && !SIM.budget.ok(code)) return null;
  const id = k => /^[ld]:[\w-]{1,24}$/.test(k), notes = {}, own = (A, dir) => (Array.isArray(A) ? A : []).slice(0, 60).map(o => ({id: /^[0-9a-z]{4,12}$/.test(String(o && o.id)) ? String(o.id) : Math.random().toString(36).slice(2, 10), t: line1(o.t, 300), ...(dir ? {dir: o.dir === "cost" ? "cost" : "save"} : {}), amt: line1(o.amt, dir ? 12 : 600), how: said(o.how), src: line1(o.src, 1000)}));
  for (const [k, v] of Object.entries(obj(b.notes)).slice(0, 250)) if (id(k)){ const s = said(v); if (s) notes[k] = s; }
  const part = (q, kind) => { q = obj(q); const a = {};
    for (const [k, v] of Object.entries(obj(q.a)).slice(0, 80)) if (/^[a-z]{2,12}$/.test(k)){ const o = {}, n = said(v && v.n); if (v && ["y", "n", "d"].includes(v.p)) o.p = v.p; if (v && Number.isInteger(v.l) && v.l >= 0 && v.l < 9) o.l = v.l; if (n) o.n = n; if (o.p || o.n) a[k] = o; }
    const m = obj(q.map), c = String(m.code || ""), ok = c && (kind === "transit" ? SIM.transit.ok(c) : CODE_RE.test(c)), st = obj(m.stats), num = (k, hi) => isFinite(+st[k]) && Math.abs(+st[k]) <= hi ? {[k]: Math.round(+st[k])} : {};
    return {say: said(q.say), a, own: own(q.own), map: ok ? {code: c, stats: kind === "transit" ? simStats("transit", st) : {...num("homes", 2e6), ...num("aff", 2e6)}} : null}; };
  return {yr: Math.round(+b.yr) || 0, code, intro: said(b.intro), say: said(b.say), notes, out: (Array.isArray(b.out) ? b.out : []).map(String).filter(id).slice(0, 100), own: own(b.own, 1), t: part(b.t, "transit"), h: part(b.h, "housing"), priv: said(b.priv)};
}
const GRADES = new Set(["A+","A","B","C","D","F","–"]);

// Plans from the other simulators (transit, budget, pensions). Stored: the plan code, its name (typed and checked, or one
// picked from the site's list), an optional "by" name, and a few numbers the simulator worked out (so cards don't have to
// re-run the models). Transit line names typed inside the simulator are dropped unless they are one of the site's own
// proposal names (cleanTransit): they aren't checked, so they never reach the page.
const T_PT = "-?[0-9a-z]{1,6},-?[0-9a-z]{1,6}(?:,[LM][A-Za-z0-9_-]{1,40})?";
const T_DRAW = new RegExp("^x?(?:st|[sebil])(?:\\d{1,3}(?:_\\d)?|undefined|NaN)\\.(?:" + T_PT + ")(?:;" + T_PT + "){0,79}\\.");
const T_OTHER = /^(?:C[01]{3}|F[0-9a-z]{1,12}\.[0-9a-z]{1,12}\.(?:a|n|[of][0-9A-Za-z-]{1,900})|x?M[A-Z-]{1,6}\.\d{1,3}(?:_\d)?\.[0-3](?:\.[a-z0-9-]{1,16})?|x?X[uh]\.\d{1,3})$/;
const SIM = {
  transit: {ok: c => c.length <= 8000 && c.split("~").every(p => { if (T_OTHER.test(p)) return true; const m = p.match(T_DRAW); return !!m && /^[A-Za-z0-9%]{0,120}$/.test(p.slice(m[0].length)); }),
    num: {n:[0, 80], rail:[0, 80], bus:[0, 80], metra:[0, 20], riders:[0, 5e6], cap:[0, 1e12], op:[-2e10, 5e10], cars:[0, 5e6]}},
  budget: {ok: c => /^b[23]\.[-\d.]{1,500}~[-\d:,]{0,800}$/.test(c),
    num: {left:[-50000, 50000], need:[0, 50000], rec:[0, 50000], one:[0, 50000], cost:[0, 50000], state:[0, 50000], home:[-50000, 50000], yes:[0, 50]}},   // $ millions; home = $ a year for a typical homeowner
  pensions: {ok: c => /^p[23]\.\d\.\d{1,9}\.\d\.\d\.\d\.\d\.\d(?:\.\d\.\d)?$/.test(c),
    num: {y90:[0, 2100], cost:[0, 1e10], base:[0, 1e10], peak:[0, 1e9], peakY:[2025, 2100], broke:[0, 2100]}},   // $ thousands, as the simulator counts
};
function simStats(kind, b){
  const out = {}, S = SIM[kind].num;
  for (const k in S){ const v = +b[k]; if (b[k] != null && isFinite(v) && v >= S[k][0] && v <= S[k][1]) out[k] = Math.round(v * 10) / 10; }
  if (kind === "transit" && Array.isArray(b.shape)){   // the lines, for the card's little map: [mode 0-5, lon, lat, lon, lat, ...]
    out.shape = b.shape.slice(0, 40).filter(L => Array.isArray(L) && L.length >= 5 && L.length <= 161 && L[0] >= 0 && L[0] <= 5 && L.slice(1).every((v, i) => typeof v === "number" && (i % 2 ? v > 41.2 && v < 42.6 : v > -88.8 && v < -87.0)))
      .map(L => [Math.round(L[0])].concat(L.slice(1).map(v => Math.round(v * 1e4) / 1e4)));
  }
  if (kind === "pensions" && Array.isArray(b.fr)) out.fr = b.fr.slice(0, 12).map(v => Math.max(0, Math.min(300, Math.round(+v || 0))));   // % funded every five years from 2025
  return out;
}
let PRESET_NAMES = null;
async function cleanTransit(code, url, env){
  if (!PRESET_NAMES){
    try { const d = await (await env.ASSETS.fetch(new Request(url.origin + "/transit/data/presets.json"))).json(); PRESET_NAMES = new Set((Array.isArray(d) ? d : d.presets || []).map(q => q.name)); }
    catch (e) { PRESET_NAMES = new Set(); }
  }
  return String(code || "").slice(0, 20000).split("~").map(part => {
    if (T_OTHER.test(part)) return part;
    const m = part.match(T_DRAW); if (!m) return null;
    const raw = part.slice(m[0].length); let nm = null; try { nm = decodeURIComponent(raw); } catch (e) {}
    return m[0] + (nm && PRESET_NAMES.has(nm) && /^[A-Za-z0-9%]*$/.test(raw) ? raw : "");
  }).filter(p => p !== null).join("~");
}

import { Resvg, initWasm } from "@resvg/resvg-wasm";
import RESVG_WASM from "@resvg/resvg-wasm/index_bg.wasm";
import { cardSvg } from "./card.js";
import { checkName } from "./names.js";
import FONT_400 from "./fonts-400.bin";
import FONT_600 from "./fonts-600.bin";
import FONT_700 from "./fonts-700.bin";

const json = (data, status = 200, extra = {}) => new Response(JSON.stringify(data), {status, headers: {"content-type": "application/json", "cache-control": "no-store", ...extra}});

export default {
  async fetch(req, env, ctx) {
    const url = new URL(req.url);
    // shared plan links: /p/<id> is a tiny page whose link preview shows that plan, then it opens the plan
    const pm = url.pathname.match(/^\/p\/([0-9a-f]{12})$/);
    if (pm) return planPage(pm[1], url, env);
    const im = url.pathname.match(/^\/api\/card\/([0-9a-f]{12})\.png$/);
    if (im) return cardImage(im[1], url, env, ctx);
    if (url.pathname === "/api/calendar.ics") return calendar(url, env);
    const wf = url.pathname.match(/^\/api\/ward\/(\d{1,2})\.xml$/);
    if (wf && +wf[1] >= 1 && +wf[1] <= 50) return wardFeed(+wf[1], url, env);
    if (!url.pathname.startsWith("/api/")) return env.ASSETS.fetch(req);
    // The key is compared with spaces and line breaks trimmed off both ends (a pasted secret often ends in a newline).
    const fbKey = String(env.FEEDBACK_KEY || "").trim();
    const keyErr = k => !fbKey ? "no key set" : String(k || "").trim() !== fbKey ? "wrong key" : "";
    if (url.pathname === "/api/feedback" && req.method === "GET"){ const e = keyErr(req.headers.get("x-feedback-key") || url.searchParams.get("key")); if (e) return json({error: e}, 403); }
    const admin = /^\/api\/admin\/(remove|oops|camps)$/.test(url.pathname) && req.method === "POST";
    if (admin){ const e = keyErr(req.headers.get("x-feedback-key")); if (e) return json({error: e}, 403); }
    const stub = env.COMMUNITY.get(env.COMMUNITY.idFromName("v1"));
    const ip = req.headers.get("cf-connecting-ip") || "0";
    let body = req.method === "POST" ? await req.text() : undefined;
    if (url.pathname === "/api/splan" && req.method === "POST"){   // transit plans: drop any line names people typed before the plan is stored
      try { const b = JSON.parse(body); if (b && b.kind === "transit"){ b.code = await cleanTransit(b.code, url, env); body = JSON.stringify(b); } } catch (e) { return json({error: "bad request"}, 400); }
    }
    const camp = url.pathname === "/api/camp" ? String(req.headers.get("x-camp") || "") : "";   // the campaign's private link, sent as a header so it never lands in a log
    if (url.pathname === "/api/camp"){ if (!CTOK.test(camp)) return json({error: "link"}, 404); if (body && body.length > CBIG) return json({error: "long"}, 413); }
    // only this handler can mark a request as the site owner's (the key was checked above); headers from outside are dropped
    const fwd = new Request(req.url, {method: req.method, headers: {"content-type": "application/json", "x-ip": ip, ...(admin ? {"x-admin": "1"} : {}), ...(camp ? {"x-camp": camp} : {})}, body});
    return stub.fetch(fwd);
  },
};

// City Hall meetings as a calendar people can subscribe to (Google, Apple, Outlook): from the daily wards/data/meetings.json
async function calendar(url, env){
  let M = [];
  try { M = (await (await env.ASSETS.fetch(new Request(url.origin + "/wards/data/meetings.json"))).json()).meetings || []; } catch (e) {}
  const esc = t => String(t || "").replace(/\\/g, "\\\\").replace(/;/g, "\\;").replace(/,/g, "\\,").replace(/\r?\n/g, "\\n");
  const stamp = d => d.toISOString().replace(/[-:]/g, "").replace(/\.\d{3}/, "");
  const fold = l => { let o = ""; while (l.length > 74){ o += l.slice(0, 74) + "\r\n "; l = l.slice(74); } return o + l; };
  const L = ["BEGIN:VCALENDAR", "VERSION:2.0", "PRODID:-//Shape Chicago//City Hall meetings//EN", "CALSCALE:GREGORIAN", "METHOD:PUBLISH",
    "X-WR-CALNAME:Chicago City Hall meetings", "X-WR-CALDESC:City Council and committee meetings from the City Clerk. Shared by Shape Chicago (not affiliated with the City of Chicago).",
    "REFRESH-INTERVAL;VALUE=DURATION:PT12H", "X-PUBLISHED-TTL:PT12H"];
  const now = Date.now(), made = stamp(new Date());
  for (const m of M){
    const t = Date.parse(m.d); if (!t || t < now - 30 * 864e5) continue;
    const desc = [m.c ? "Public comment sign-up deadline: " + m.c : "", m.ag ? "Agenda: " + m.ag : "", "Details: https://chicityclerkelms.chicago.gov/Meeting/?meetingId=" + m.id].filter(Boolean).join("\n");
    L.push("BEGIN:VEVENT", "UID:" + m.id + "@shapechicago", "DTSTAMP:" + made, "DTSTART:" + stamp(new Date(t)), "DTEND:" + stamp(new Date(t + 2 * 3600e3)),   // the Clerk lists start times only; 2 hours is a placeholder
      fold("SUMMARY:" + esc(m.b)), fold("LOCATION:" + esc(m.loc || "City Hall, 121 N. LaSalle St.")), fold("DESCRIPTION:" + esc(desc)),
      "URL:https://chicityclerkelms.chicago.gov/Meeting/?meetingId=" + m.id, "STATUS:" + (/cancel/i.test(m.st || "") ? "CANCELLED" : "CONFIRMED"), "END:VEVENT");
  }
  L.push("END:VCALENDAR");
  return new Response(L.join("\r\n") + "\r\n", {headers: {"content-type": "text/calendar; charset=utf-8", "cache-control": "public, max-age=3600", "content-disposition": "inline; filename=chicago-city-hall.ics"}});
}

// one ward's news and zoning changes as an Atom feed, for feed readers and RSS-to-email services
async function wardFeed(n, url, env){
  const get = async p => { try { return await (await env.ASSETS.fetch(new Request(url.origin + p))).json(); } catch (e) { return null; } };
  const [N, D] = await Promise.all([get("/news/data/news.json"), get("/wards/data/wards.json")]);
  const x = t => String(t == null ? "" : t).replace(/[&<>"]/g, c => ({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c]));
  const iso = d => { const t = Date.parse(String(d).length > 10 ? String(d).replace("Z", ":00Z") : d + "T12:00:00Z"); return new Date(t || Date.now()).toISOString(); };
  const E = [];
  for (const i of (N && N.items) || []) if ((i.w || []).includes(n))
    E.push({id: i.u, t: i.t, u: i.u, d: iso(i.d), s: (i.x ? i.x + " " : "") + "(" + i.s + ")"});
  const W = D && D.wards.find(w => w.w === n);
  const cut = new Date(Date.now() - 180 * 864e5).toISOString().slice(0, 10);
  for (const z of (W && W.z) || []) if (z.d >= cut){
    const what = z.k === "pd" ? "Planned development" : z.hf != null && z.ht != null ? (z.ht > z.hf ? "More homes allowed" : z.ht < z.hf ? "Fewer homes allowed" : "Same number of homes") : "Zoning change";
    E.push({id: "zoning:" + z.r, t: "Zoning change passed: " + z.a, u: url.origin + "/wards/#" + n, d: iso(z.d),
      s: what + (z.f && z.t ? ": " + z.f + " to " + z.t : "") + (z.hf != null && z.ht != null ? " (homes on a typical lot " + z.hf + " to " + z.ht + ")" : "") + ". Passed by City Council."});
  }
  E.sort((a, b) => b.d.localeCompare(a.d));
  const upd = (E[0] && E[0].d) || new Date().toISOString();
  const xml = '<?xml version="1.0" encoding="utf-8"?>\n<feed xmlns="http://www.w3.org/2005/Atom"><title>Ward ' + n + ' · Shape Chicago</title><subtitle>News and zoning changes in Chicago\'s Ward ' + n + '. Not affiliated with the City of Chicago.</subtitle>'
    + '<link rel="alternate" href="' + url.origin + '/wards/#' + n + '"/><link rel="self" href="' + url.href + '"/><id>' + url.origin + '/api/ward/' + n + '.xml</id><updated>' + upd + '</updated>'
    + E.slice(0, 60).map(e => '<entry><title>' + x(e.t) + '</title><link href="' + x(e.u) + '"/><id>' + x(e.id) + '</id><updated>' + e.d + '</updated><summary>' + x(e.s) + '</summary></entry>').join("") + '</feed>';
  return new Response(xml, {headers: {"content-type": "application/atom+xml; charset=utf-8", "cache-control": "public, max-age=1800"}});
}

function features(code){
  if (code[1] === "6"){   // u6: one character per area (towers allowed downtown), then the same fields, then policy scopes
    const f = {tod: +code[79], metra: +code[80], corr: +code[81], office: +code[82], str: +code[83], aro: +code[84], sub: +code[90], areas: 0};
    for (let i = 2; i < 79; i++) if (code[i] !== "0") f.areas++;
    const bits = B32.indexOf(code[85]) | (B32.indexOf(code[86]) << 5) | (B32.indexOf(code[87]) << 10) | (B32.indexOf(code[88]) << 15);
    BIT_KEYS.forEach((k, i) => { f[k] = bits & (1 << i) ? 1 : 0; });
    return f;
  }
  const v5 = code[1] === "5";   // u5 has a 4th on/off character
  const f = {tod: +code[41], metra: +code[42], corr: +code[43], office: +code[44], str: +code[45], aro: +code[46], sub: +code[v5 ? 52 : 51], areas: 0};
  for (let i = 2; i < 41; i++){ const v = parseInt(code[i], 25); if (Math.floor(v / 5)) f.areas++; if (v % 5) f.areas++; }
  const bits = B32.indexOf(code[47]) | (B32.indexOf(code[48]) << 5) | (B32.indexOf(code[49]) << 10) | (v5 ? B32.indexOf(code[50]) << 15 : 0);
  BIT_KEYS.forEach((k, i) => { f[k] = bits & (1 << i) ? 1 : 0; });
  return f;
}

async function hash(s){
  const d = await crypto.subtle.digest("SHA-256", new TextEncoder().encode(s));
  return [...new Uint8Array(d)].slice(0, 12).map(b => b.toString(16).padStart(2, "0")).join("");
}

// ---------------- shared plan previews ----------------
const card = async (id, env) => {
  const r = await env.COMMUNITY.get(env.COMMUNITY.idFromName("v1")).fetch(new Request("https://do/api/card/" + id));
  return r.ok ? r.json() : null;
};
const esc = s => String(s).replace(/[&<>"]/g, c => ({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c]));
const fmt = n => Math.round(n).toLocaleString("en-US");
function cardText(c){
  const title = c.homes >= 1 ? "A plan for " + fmt(c.homes) + " new homes in Chicago by 2041" : "A plan for Chicago's housing";
  const goalWord = c.mode === 1 ? "hard mode goal" : c.mode === 2 ? "every-ward goal" : "goal";
  const desc = "Grade " + c.grade + " against a " + goalWord + " of " + fmt(c.goal) + " homes. Open it in Fix Chicago Housing, change it, and try to beat it.";
  return {title, desc};
}
async function planPage(id, url, env){
  const c = await card(id, env);
  const to = c ? "/housing/#" + c.code : "/housing/";
  if (!c) return Response.redirect(url.origin + to, 302);
  const {title, desc} = cardText(c), img = url.origin + "/api/card/" + id + ".png";
  const html = `<!doctype html><html lang="en"><head><meta charset="utf-8"><title>${esc(title)}</title>
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="description" content="${esc(desc)}">
<meta property="og:title" content="${esc(title)}"><meta property="og:description" content="${esc(desc)}">
<meta property="og:type" content="website"><meta property="og:url" content="${esc(url.href)}">
<meta property="og:image" content="${img}"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image"><meta name="robots" content="noindex">
<meta http-equiv="refresh" content="0;url=${esc(to)}"></head>
<body><script>location.replace(${JSON.stringify(to)})</script><a href="${esc(to)}">Open the plan</a></body></html>`;
  return new Response(html, {headers: {"content-type": "text/html; charset=utf-8", "cache-control": "public, max-age=300"}});
}
let wasmReady = null;
// Instrument Sans (SIL Open Font License), converted to TrueType for resvg, bundled with the Worker
const FONTS = [new Uint8Array(FONT_400), new Uint8Array(FONT_600), new Uint8Array(FONT_700)];
async function cardImage(id, url, env, ctx){
  const cache = caches.default, key = new Request(url.origin + "/api/card/" + id + ".png?r=3");
  const hit = await cache.match(key); if (hit) return hit;
  const c = await card(id, env);
  if (!c) return env.ASSETS.fetch(new Request(url.origin + "/shape/art/og-housing.jpg"));
  try {
    if (!wasmReady) wasmReady = initWasm(RESVG_WASM);
    await wasmReady;
    const art = await env.ASSETS.fetch(new Request(url.origin + "/shape/art/card-art.png"));
    let b64 = "";
    if (art.ok){ const u = new Uint8Array(await art.arrayBuffer()); let bin = ""; for (let i = 0; i < u.length; i += 0x8000) bin += String.fromCharCode.apply(null, u.subarray(i, i + 0x8000)); b64 = btoa(bin); }
    const svg = cardSvg(c, b64);
    const png = new Resvg(svg, {fitTo: {mode: "width", value: 1200}, font: {fontBuffers: FONTS, defaultFontFamily: "Instrument Sans", loadSystemFonts: false}}).render().asPng();
    const res = new Response(png, {headers: {"content-type": "image/png", "cache-control": "public, max-age=86400"}});
    ctx.waitUntil(cache.put(key, res.clone()));
    return res;
  } catch (e) {
    return env.ASSETS.fetch(new Request(url.origin + "/shape/art/og-housing.jpg"));
  }
}

export class Community {
  constructor(state, env){
    this.sql = state.storage.sql;
    this.sql.exec(`CREATE TABLE IF NOT EXISTS plans (id INTEGER PRIMARY KEY AUTOINCREMENT, code TEXT NOT NULL, homes INTEGER NOT NULL, grade TEXT NOT NULL,
      hood INTEGER NOT NULL DEFAULT 0, gallery INTEGER NOT NULL DEFAULT 0, likes INTEGER NOT NULL DEFAULT 0, who TEXT NOT NULL, ts INTEGER NOT NULL)`);
    this.sql.exec(`CREATE TABLE IF NOT EXISTS likes (plan INTEGER NOT NULL, who TEXT NOT NULL, PRIMARY KEY (plan, who))`);
    this.sql.exec(`CREATE INDEX IF NOT EXISTS plans_ts ON plans(ts)`);
    this.sql.exec(`CREATE TABLE IF NOT EXISTS feedback (id INTEGER PRIMARY KEY AUTOINCREMENT, text TEXT NOT NULL, page TEXT NOT NULL, who TEXT NOT NULL, ts INTEGER NOT NULL)`);
    this.sql.exec(`CREATE TABLE IF NOT EXISTS cards (id TEXT PRIMARY KEY, code TEXT NOT NULL, homes INTEGER NOT NULL, grade TEXT NOT NULL, goal INTEGER NOT NULL,
      rent INTEGER NOT NULL, rentno INTEGER NOT NULL, mode INTEGER NOT NULL, who TEXT NOT NULL, ts INTEGER NOT NULL)`);
    for (const c of ["rent INTEGER", "rentno INTEGER", "aff INTEGER", "nm INTEGER"]) try { this.sql.exec("ALTER TABLE plans ADD COLUMN " + c); } catch (e) {}   // added Nov 8; old rows stay null
    this.sql.exec(`CREATE TABLE IF NOT EXISTS meta (k TEXT PRIMARY KEY, v TEXT NOT NULL)`);
    this.sql.exec(`CREATE TABLE IF NOT EXISTS imports (old INTEGER PRIMARY KEY, id INTEGER NOT NULL, likes INTEGER NOT NULL)`);
    // "Where Should the Bears Play?": one pick per person a day; pins rounded to ~100 m; nothing typed is stored
    this.sql.exec(`CREATE TABLE IF NOT EXISTS bears (id INTEGER PRIMARY KEY, site TEXT NOT NULL, lon REAL NOT NULL, lat REAL NOT NULL, who TEXT NOT NULL, day TEXT NOT NULL, ts INTEGER NOT NULL)`);
    try { this.sql.exec("ALTER TABLE bears ADD COLUMN plan TEXT"); } catch (e) {}
    // Nov 8: the site planner is gone (owner); drop the test picks that carried a plan
    this.sql.exec("DELETE FROM bears WHERE plan IS NOT NULL");
    this.sql.exec(`CREATE TABLE IF NOT EXISTS splans (id INTEGER PRIMARY KEY AUTOINCREMENT, kind TEXT NOT NULL, code TEXT NOT NULL, stats TEXT NOT NULL, nm INTEGER,
      likes INTEGER NOT NULL DEFAULT 0, who TEXT NOT NULL, ts INTEGER NOT NULL)`);
    this.sql.exec(`CREATE TABLE IF NOT EXISTS slikes (plan INTEGER NOT NULL, who TEXT NOT NULL, PRIMARY KEY (plan, who))`);
    // Nov 12: typed names, an owner token (hashed) to delete, and reports that hide a name after three people flag it
    for (const t of ["plans", "splans"]) for (const c of ["title TEXT", "author TEXT", "own TEXT", "nameoff INTEGER NOT NULL DEFAULT 0"]) try { this.sql.exec(`ALTER TABLE ${t} ADD COLUMN ${c}`); } catch (e) {}
    this.sql.exec(`CREATE TABLE IF NOT EXISTS reports (kind TEXT NOT NULL, id INTEGER NOT NULL, who TEXT NOT NULL, ts INTEGER NOT NULL, PRIMARY KEY (kind, id, who))`);
    // Dec 27: pages that broke for someone (shape/guard.js scOops): one row per problem, counted; no one's address, words or plan
    this.sql.exec(`CREATE TABLE IF NOT EXISTS camps (key TEXT PRIMARY KEY, tok TEXT NOT NULL UNIQUE, rev INTEGER NOT NULL DEFAULT 0, draft TEXT, ts INTEGER, sent TEXT, sent_ts INTEGER, pub TEXT, pub_ts INTEGER)`);
    this.sql.exec(`CREATE TABLE IF NOT EXISTS oops (key TEXT PRIMARY KEY, what TEXT NOT NULL, page TEXT NOT NULL, msg TEXT NOT NULL, at TEXT NOT NULL, bys TEXT NOT NULL,
      n INTEGER NOT NULL, people INTEGER NOT NULL, first INTEGER NOT NULL, last INTEGER NOT NULL, told INTEGER NOT NULL DEFAULT 0)`);
    this.sql.exec(`CREATE TABLE IF NOT EXISTS oops_seen (key TEXT NOT NULL, who TEXT NOT NULL, ts INTEGER NOT NULL, PRIMARY KEY (key, who))`);
    this.env = env;
    this.cache = null;
  }

  // a plan's typed name and "by" name, checked; returns {title, author} or a ready 400 response
  async names(b){
    const t = checkName(b.title, "title"); if (!t.ok) return {bad: json({error: "name", field: "title", why: t.why}, 400)};
    const a = checkName(b.author, "author"); if (!a.ok) return {bad: json({error: "name", field: "author", why: a.why}, 400)};
    return {title: t.value || null, author: a.value || null, own: TOK.test(String(b.tok || "")) ? await hash("own|" + b.tok) : null};
  }

  // transit, budget and pensions plans people chose to share (see SIM above)
  async addSim(b, who){
    const kind = String(b.kind || ""), code = String(b.code || "");
    if (!SIM[kind] || !code || !SIM[kind].ok(code)) return json({error: "invalid plan"}, 400);
    const N = await this.names(b); if (N.bad) return N.bad;
    const stats = JSON.stringify(simStats(kind, b.stats || {})), nmv = Math.round(+b.nm), nm = b.nm != null && nmv >= 0 && nmv <= 999 ? nmv : null;
    if (this.sql.exec("SELECT COUNT(*) AS n FROM splans WHERE who = ?", who).one().n >= 20) return json({error: "slow down"}, 429);
    const dup = this.sql.exec("SELECT id FROM splans WHERE who = ? AND kind = ? AND code = ?", who, kind, code).toArray()[0];
    let id;
    if (dup){ this.sql.exec("UPDATE splans SET stats = ?, nm = COALESCE(?, nm), title = ?, author = ?, own = COALESCE(?, own), nameoff = 0, ts = ? WHERE id = ?", stats, nm, N.title, N.author, N.own, Date.now(), dup.id); id = dup.id; }
    else id = this.sql.exec("INSERT INTO splans (kind, code, stats, nm, title, author, own, who, ts) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?) RETURNING id", kind, code, stats, nm, N.title, N.author, N.own, who, Date.now()).one().id;
    this.comm = null;
    return json({ok: true, id});
  }
  simRow(r){ let stats = {}; try { stats = JSON.parse(r.stats); } catch (e) {} return {id: r.id, kind: r.kind, code: r.code, stats, nm: r.nm, title: r.title, author: r.author, likes: r.likes, ts: r.ts}; }
  simGallery(kind, sort, limit){
    const where = SIM[kind] ? "WHERE kind = '" + kind + "'" : "", order = sort === "top" ? "likes DESC, ts DESC" : "ts DESC";
    return json({plans: this.sql.exec(`SELECT ${SCOLS} FROM splans ${where} ORDER BY ${order} LIMIT ${Math.max(1, Math.min(60, Math.round(limit) || 30))}`).toArray().map(r => this.simRow(r))});
  }
  simLike(id, who){
    if (!this.sql.exec("SELECT 1 FROM splans WHERE id = ?", id).toArray().length) return json({error: "not found"}, 404);
    if (!this.sql.exec("SELECT 1 FROM slikes WHERE plan = ? AND who = ?", id, who).toArray().length){ this.sql.exec("INSERT INTO slikes (plan, who) VALUES (?, ?)", id, who); this.sql.exec("UPDATE splans SET likes = likes + 1 WHERE id = ?", id); }
    return json({ok: true, likes: this.sql.exec("SELECT likes FROM splans WHERE id = ?", id).one().likes});
  }

  // Plans posted on fixchicagohousing.com (the fix-chicago-housing Worker) are copied in, at most every 6 hours. Only through the
  // service binding: since launch that domain redirects here, so a public fetch would read our own gallery.
  // Imported plans keep their old endorsements; endorsements made here are added on top.
  async sync(){
    const last = +((this.sql.exec("SELECT v FROM meta WHERE k = 'sync'").toArray()[0] || {}).v || 0);
    if (Date.now() - last < 6 * 3600e3) return;
    this.sql.exec("INSERT OR REPLACE INTO meta (k, v) VALUES ('sync', ?)", String(Date.now()));
    const get = async q => {
      const u = "https://fixchicagohousing.com/api/gallery?" + q;
      try { if (!this.env.OLD) return []; const r = await this.env.OLD.fetch(new Request(u)); return r.ok ? ((await r.json()).plans || []) : []; } catch (e) { return []; }
    };
    const seen = new Map();
    for (const q of ["sort=top", "sort=new"]) for (const P of await get(q)) seen.set(P.id, P);
    for (const P of seen.values()){
      const code = String(P.code || ""), grade = String(P.grade || ""), homes = Math.round(+P.homes), hood = Math.round(+P.hood || 0), likes = Math.max(0, Math.round(+P.likes || 0));
      if (!CODE_RE.test(code) || !GRADES.has(grade) || !(homes >= 0 && homes <= 3000000) || !(hood >= 0 && hood <= 77)) continue;
      const had = this.sql.exec("SELECT id FROM imports WHERE old = ?", P.id).toArray()[0];
      if (had){
        const local = this.sql.exec("SELECT COUNT(*) AS n FROM likes WHERE plan = ?", had.id).one().n;
        this.sql.exec("UPDATE plans SET likes = ? WHERE id = ?", likes + local, had.id); this.sql.exec("UPDATE imports SET likes = ? WHERE old = ?", likes, P.id);
      } else {
        const id = this.sql.exec("INSERT INTO plans (code, homes, grade, hood, gallery, likes, who, ts) VALUES (?, ?, ?, ?, 1, ?, 'import', ?) RETURNING id", code, homes, grade, hood, likes, Math.round(+P.ts) || Date.now()).one().id;
        this.sql.exec("INSERT INTO imports (old, id, likes) VALUES (?, ?, ?)", P.id, id, likes);
      }
    }
    this.cache = null;
  }

  async fetch(req){
    const url = new URL(req.url), path = url.pathname;
    const day = new Date().toISOString().slice(0, 10);
    const who = await hash((req.headers.get("x-ip") || "0") + "|" + day + "|fch");
    try {
      if (path === "/api/plan" && req.method === "POST") return await this.addPlan(await req.json(), who);
      if (path === "/api/delete" && req.method === "POST") return await this.removePlan(await req.json());
      if (path === "/api/admin/remove" && req.method === "POST" && req.headers.get("x-admin") === "1") return this.adminRemove(await req.json());
      if (path === "/api/report" && req.method === "POST") return this.report(await req.json(), who);
      if (path === "/api/community" && req.method === "GET") return this.community();
      if (path === "/api/feedback" && req.method === "POST") return this.addFeedback(await req.json(), who);
      if (path === "/api/feedback" && req.method === "GET") return json({feedback: this.sql.exec("SELECT id, text, page, ts FROM feedback ORDER BY ts DESC LIMIT 500").toArray(),
        oops: this.sql.exec("SELECT key, what, page, msg, at, bys, n, people, first, last FROM oops ORDER BY people DESC, last DESC LIMIT 100").toArray().map(r => ({...r, bys: JSON.parse(r.bys)}))});
      if (path === "/api/camp") return await this.camp(req.headers.get("x-camp"), req.method === "POST" ? await req.json() : null);
      if (path === "/api/camps" && req.method === "GET") return this.campPub(url.searchParams.get("key"));
      if (path === "/api/admin/camps" && req.method === "POST" && req.headers.get("x-admin") === "1") return this.campList(await req.json());
      if (path === "/api/oops" && req.method === "POST") return await this.addOops(await req.json(), who);
      if (path === "/api/admin/oops" && req.method === "POST" && req.headers.get("x-admin") === "1"){ const k = String((await req.json()).key || ""); this.sql.exec("DELETE FROM oops WHERE key = ?", k); this.sql.exec("DELETE FROM oops_seen WHERE key = ?", k); return json({ok: true}); }
      if (path === "/api/stats" && req.method === "GET") return this.stats(+url.searchParams.get("hood") || 0);
      if (path === "/api/gallery" && req.method === "GET"){ await this.sync(); return this.gallery(url.searchParams.get("sort") === "top" ? "top" : "new", +url.searchParams.get("hood") || 0, +url.searchParams.get("limit") || 30); }
      if (path === "/api/plans" && req.method === "GET"){   // a few plans by id (your own posted plans, for their endorsement counts)
        const ids = String(url.searchParams.get("ids") || "").split(",").map(Number).filter(n => n > 0).slice(0, 40);
        return json({plans: ids.length ? this.sql.exec(`SELECT ${COLS} FROM plans WHERE gallery = 1 AND id IN (${ids.join(",")})`).toArray() : []});
      }
      const pm = path.match(/^\/api\/plan\/(\d+)$/);
      if (pm && req.method === "GET"){ const r = this.sql.exec(`SELECT ${COLS} FROM plans WHERE gallery = 1 AND id = ?`, +pm[1]).toArray()[0]; return r ? json(r) : json({error: "not found"}, 404); }
      if (path === "/api/card" && req.method === "POST") return this.addCard(await req.json(), who);
      const cm = path.match(/^\/api\/card\/([0-9a-f]{12})$/);
      if (cm && req.method === "GET"){ const r = this.sql.exec("SELECT code, homes, grade, goal, rent, rentno, mode FROM cards WHERE id = ?", cm[1]).toArray()[0]; return r ? json(r) : json({error: "not found"}, 404); }
      if (path === "/api/splan" && req.method === "POST") return await this.addSim(await req.json(), who);
      if (path === "/api/sgallery" && req.method === "GET") return this.simGallery(String(url.searchParams.get("kind") || ""), url.searchParams.get("sort") === "top" ? "top" : "new", +url.searchParams.get("limit") || 30);
      if (path === "/api/splans" && req.method === "GET"){
        const ids = String(url.searchParams.get("ids") || "").split(",").map(Number).filter(n => n > 0).slice(0, 40);
        return json({plans: ids.length ? this.sql.exec(`SELECT ${SCOLS} FROM splans WHERE id IN (${ids.join(",")})`).toArray().map(r => this.simRow(r)) : []});
      }
      const sm = path.match(/^\/api\/splan\/(\d+)$/);
      if (sm && req.method === "GET"){ const r = this.sql.exec(`SELECT ${SCOLS} FROM splans WHERE id = ?`, +sm[1]).toArray()[0]; return r ? json(this.simRow(r)) : json({error: "not found"}, 404); }
      const sl = path.match(/^\/api\/slike\/(\d+)$/);
      if (sl && req.method === "POST") return this.simLike(+sl[1], who);
      if (path === "/api/bears/pick" && req.method === "POST") return this.bearsPick(await req.json(), who, day);
      if (path === "/api/bears/picks" && req.method === "GET") return this.bearsPicks();
      const m = path.match(/^\/api\/like\/(\d+)$/);
      if (m && req.method === "POST") return this.like(+m[1], who);
    } catch (e) { return json({error: "bad request"}, 400); }
    return json({error: "not found"}, 404);
  }

  bearsPick(b, who, day){
    const site = String(b.site || ""), lon = Math.round(+b.lon * 1000) / 1000, lat = Math.round(+b.lat * 1000) / 1000;
    if (!/^(hammond|arlington|southworks|lakefront|soldier|reese|bridgeport|onecentral|pin)$/.test(site) || !(lon > -88.6 && lon < -86.8 && lat > 41.3 && lat < 42.4)) return json({error: "invalid"}, 400);
    if (this.sql.exec("SELECT 1 FROM bears WHERE who = ? AND day = ?", who, day).toArray().length) return json({error: "one a day"}, 429);
    this.sql.exec("INSERT INTO bears (site, lon, lat, who, day, ts) VALUES (?, ?, ?, ?, ?, ?)", site, lon, lat, who, day, Date.now());
    this.bearsCache = null;
    return json({ok: true});
  }
  bearsPicks(){
    if (this.bearsCache && Date.now() - this.bearsCache.t < 60e3) return json(this.bearsCache.d);
    const sites = {}; for (const r of this.sql.exec("SELECT site, COUNT(*) AS n FROM bears GROUP BY site").toArray()) sites[r.site] = r.n;
    const cells = this.sql.exec("SELECT ROUND(lon, 2) AS x, ROUND(lat, 2) AS y, COUNT(*) AS n FROM bears WHERE site = 'pin' GROUP BY x, y").toArray().map(r => [r.x, r.y, r.n]);
    const d = {sites, cells}; this.bearsCache = {t: Date.now(), d};
    return json(d);
  }

  async addPlan(b, who){
    const code = String(b.code || ""), homes = Math.round(+b.homes), grade = String(b.grade || ""), hood = Math.round(+b.hood || 0), gallery = b.gallery ? 1 : 0;
    if (!CODE_RE.test(code) || !(homes >= 0 && homes <= 3000000) || !GRADES.has(grade) || !(hood >= 0 && hood <= 77)) return json({error: "invalid plan"}, 400);
    const N = gallery ? await this.names(b) : {title: null, author: null, own: null}; if (N.bad) return N.bad;
    const num = (v, lo, hi) => { v = Math.round(+v); return v >= lo && v <= hi ? v : null; };
    const rent = num(b.rent, 300, 20000), rentno = num(b.rentNo, 300, 20000), aff = num(b.aff, 0, 3000000), nm = num(b.nm, 0, 999);   // nm: index into the plan-name list in shape/plans.js
    const n = this.sql.exec("SELECT COUNT(*) AS n FROM plans WHERE who = ?", who).one().n;
    if (n >= 40) return json({error: "slow down"}, 429);
    // the same person re-running the same plan updates their row instead of stacking duplicates
    const dup = this.sql.exec("SELECT id, gallery FROM plans WHERE who = ? AND code = ?", who, code).toArray()[0];
    let id;
    if (dup){
      this.sql.exec("UPDATE plans SET homes = ?, grade = ?, hood = ?, gallery = ?, rent = ?, rentno = ?, aff = ?, nm = COALESCE(?, nm), ts = ? WHERE id = ?", homes, grade, hood, dup.gallery || gallery, rent, rentno, aff, nm, Date.now(), dup.id); id = dup.id;
      if (gallery) this.sql.exec("UPDATE plans SET title = ?, author = ?, own = COALESCE(?, own), nameoff = 0 WHERE id = ?", N.title, N.author, N.own, id);
    }
    else id = this.sql.exec("INSERT INTO plans (code, homes, grade, hood, gallery, rent, rentno, aff, nm, title, author, own, who, ts) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?) RETURNING id", code, homes, grade, hood, gallery, rent, rentno, aff, nm, N.title, N.author, N.own, who, Date.now()).one().id;
    this.cache = null; this.comm = null;
    return json({ok: true, id});
  }

  // a shared plan link: only the plan code and numbers are stored (no text, no image), and the preview image is drawn from them
  async addCard(b, who){
    const code = String(b.code || ""), homes = Math.round(+b.homes), grade = String(b.grade || ""), goal = Math.round(+b.goal), rent = Math.round(+b.rent), rentno = Math.round(+b.rentNo), mode = Math.round(+b.mode || 0);
    if (!CODE_RE.test(code) || !(homes >= -500000 && homes <= 3000000) || !GRADES.has(grade) || !(goal > 0 && goal < 2000000) || !(rent > 0 && rent < 20000) || !(rentno > 0 && rentno < 20000) || !(mode >= 0 && mode <= 2)) return json({error: "invalid"}, 400);
    const id = (await hash("card|" + code + "|" + homes + "|" + grade + "|" + goal)).slice(0, 12);
    if (!this.sql.exec("SELECT 1 FROM cards WHERE id = ?", id).toArray().length){
      if (this.sql.exec("SELECT COUNT(*) AS n FROM cards WHERE who = ?", who).one().n >= 60) return json({error: "slow down"}, 429);
      this.sql.exec("INSERT INTO cards (id, code, homes, grade, goal, rent, rentno, mode, who, ts) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)", id, code, homes, grade, goal, rent, rentno, mode, who, Date.now());
    }
    return json({ok: true, id});
  }

  // delete a shared plan with the token its sharer's browser kept. Housing plans leave the gallery (the finished run still
  // counts, anonymously, in "what other people chose"); other plans are removed outright.
  async removePlan(b){
    const kind = String(b.kind || ""), id = Math.round(+b.id), tok = String(b.tok || "");
    if (!TOK.test(tok) || !(id > 0) || !(kind === "housing" || SIM[kind])) return json({error: "invalid"}, 400);
    const own = await hash("own|" + tok), T = kind === "housing" ? "plans" : "splans";
    const r = this.sql.exec(`SELECT own FROM ${T} WHERE id = ?` + (kind === "housing" ? "" : " AND kind = '" + kind + "'"), id).toArray()[0];
    if (!r) return json({ok: true, gone: true});
    if (!r.own || r.own !== own) return json({error: "not yours"}, 403);
    if (kind === "housing") this.sql.exec("UPDATE plans SET gallery = 0, title = NULL, author = NULL, own = NULL WHERE id = ?", id);
    else { this.sql.exec("DELETE FROM splans WHERE id = ?", id); this.sql.exec("DELETE FROM slikes WHERE plan = ?", id); }
    this.cache = null; this.comm = null;
    return json({ok: true});
  }

  // the site owner removes any shared plan (with the feedback key; see the front handler). Same effect as the sharer's delete.
  adminRemove(b){
    const kind = String(b.kind || ""), id = Math.round(+b.id);
    if (!(id > 0) || !(kind === "housing" || SIM[kind])) return json({error: "invalid"}, 400);
    if (kind === "housing") this.sql.exec("UPDATE plans SET gallery = 0, title = NULL, author = NULL, own = NULL WHERE id = ?", id);
    else { if (!this.sql.exec("SELECT 1 FROM splans WHERE id = ? AND kind = ?", id, kind).toArray().length) return json({error: "not found"}, 404);
      this.sql.exec("DELETE FROM splans WHERE id = ?", id); this.sql.exec("DELETE FROM slikes WHERE plan = ?", id); }
    this.cache = null; this.comm = null;
    return json({ok: true});
  }

  // "Report this name": three different people → the typed name and "by" name are hidden (the list name shows instead).
  // The first report also lands in the private feedback inbox so it can be looked at.
  async report(b, who){
    const kind = String(b.kind || ""), id = Math.round(+b.id);
    if (!(id > 0) || !(kind === "housing" || SIM[kind])) return json({error: "invalid"}, 400);
    const T = kind === "housing" ? "plans" : "splans", r = this.sql.exec(`SELECT title, author FROM ${T} WHERE id = ?`, id).toArray()[0];
    if (!r || (!r.title && !r.author)) return json({ok: true});
    if (this.sql.exec("SELECT COUNT(*) AS n FROM reports WHERE who = ? AND ts > ?", who, Date.now() - 864e5).one().n >= 20) return json({error: "slow down"}, 429);
    try { this.sql.exec("INSERT INTO reports (kind, id, who, ts) VALUES (?, ?, ?, ?)", kind, id, who, Date.now()); } catch (e) { return json({ok: true}); }
    const n = this.sql.exec("SELECT COUNT(*) AS n FROM reports WHERE kind = ? AND id = ?", kind, id).one().n;
    if (n === 1){ const t = `Reported plan name (${kind} #${id}): "${r.title || ""}" by "${r.author || ""}"`; this.sql.exec("INSERT INTO feedback (text, page, who, ts) VALUES (?, 'report', ?, ?)", t, who, Date.now()); await this.mail("A plan name was reported", `${t}\n\nRemove it at https://shapechicago.city/feedback/ if it breaks the rules.`); }
    if (n >= 3) this.sql.exec(`UPDATE ${T} SET nameoff = 1 WHERE id = ?`, id);
    this.comm = null;
    return json({ok: true, hidden: n >= 3});
  }

  // What everyone picked: housing from every finished simulation (anonymous), the others from shared plans.
  // Raw codes go to the page, which knows how to read them; cached for five minutes.
  community(){
    if (this.comm && Date.now() - this.comm.t < 300e3) return json(this.comm.d, 200, {"cache-control": "public, max-age=300"});
    const rows = this.sql.exec("SELECT code FROM plans ORDER BY ts DESC LIMIT 20000").toArray();
    const area = new Array(78).fill(0), on = {}, lv = {tod: [], metra: [], corr: [], office: [], str: [], aro: []}; let n = 0, hoods = 0;
    for (const r of rows){
      const f = features(r.code); if (!f) continue; n++;
      BIT_KEYS.forEach(k => { if (f[k]) on[k] = (on[k] || 0) + 1; });
      for (const k in lv){ const v = Math.max(0, Math.min(7, f[k] | 0)); lv[k][v] = (lv[k][v] || 0) + 1; }
      let any = 0;
      if (r.code[1] === "6"){ for (let i = 0; i < 77; i++) if (r.code[2 + i] !== "0"){ area[i + 1]++; any = 1; } }
      else for (let i = 0; i < 39; i++){ const v = parseInt(r.code[2 + i], 25); if (Math.floor(v / 5)){ area[1 + 2 * i]++; any = 1; } if (v % 5 && 2 + 2 * i <= 77){ area[2 + 2 * i]++; any = 1; } }
      hoods += any;
    }
    const sims = {};
    for (const k of Object.keys(SIM)) sims[k] = this.sql.exec("SELECT code, stats FROM splans WHERE kind = ? ORDER BY ts DESC LIMIT 500", k).toArray().map(r => { let s = {}; try { s = JSON.parse(r.stats); } catch (e) {} return [r.code, k === "transit" ? {shape: s.shape || []} : s]; });
    for (const k in lv) for (let i = 0; i < lv[k].length; i++) lv[k][i] = lv[k][i] || 0;
    const d = {housing: {n, on, lv, area, hoods}, transit: sims.transit, budget: sims.budget, pensions: sims.pensions, t: Date.now()};
    this.comm = {t: Date.now(), d};
    return json(d, 200, {"cache-control": "public, max-age=300"});
  }

  async addFeedback(b, who){
    const text = String(b.text || "").trim().slice(0, 2000), page = String(b.page || "").replace(/[^a-z/-]/g, "").slice(0, 40);
    if (text.length < 3) return json({error: "empty"}, 400);
    if (this.sql.exec("SELECT COUNT(*) AS n FROM feedback WHERE who = ?", who).one().n >= 10) return json({error: "slow down"}, 429);
    this.sql.exec("INSERT INTO feedback (text, page, who, ts) VALUES (?, ?, ?, ?)", text, page, who, Date.now());
    await this.mail(page === "advertise" ? "Advertising inquiry" : `Feedback from ${page || "the site"}`, `${text}\n\nPage: ${page || "(none)"}\nSent: ${new Date().toISOString()}\nAll notes: https://shapechicago.city/feedback/`);
    return json({ok: true});
  }

  // A campaign's plan: read it, save the draft, or send it. "rev" goes up with every save; saving over a newer copy (two people on one link)
  // is refused with that copy, so the page can put the two together.
  async camp(tok, b){
    const r = this.sql.exec("SELECT key, rev, draft, ts, sent, sent_ts FROM camps WHERE tok = ?", String(tok)).toArray()[0];
    if (!r) return json({error: "link"}, 404);
    const now = {key: r.key, name: CAMPS[r.key] || "", rev: r.rev, ts: r.ts, plan: r.draft ? JSON.parse(r.draft) : null, sent_ts: r.sent_ts, changed: !!r.sent_ts && r.draft !== r.sent};
    if (!b) return json({...now, sent: r.sent ? JSON.parse(r.sent) : null});
    if (Math.round(+b.rev) !== r.rev) return json({error: "newer", ...now}, 409);
    const p = campPlan(b.plan || {}); if (!p) return json({error: "invalid"}, 400);
    const d = JSON.stringify(p), t = Date.now(), rev = r.rev + (d === r.draft ? 0 : 1), send = b.send === true;
    this.sql.exec("UPDATE camps SET draft = ?, rev = ?, ts = ? WHERE tok = ?", d, rev, t, String(tok));
    if (send){
      this.sql.exec("UPDATE camps SET sent = ?, sent_ts = ? WHERE tok = ?", d, t, String(tok));
      await this.mail(`Plan from the ${now.name} campaign`, `The ${now.name} campaign sent its plan${r.sent_ts ? " again, with changes" : ""}.\n\nRead it and publish it at https://shapechicago.city/feedback/${p.priv ? "\n\nPrivate note to us:\n" + p.priv.slice(0, 4000) : ""}`);
    }
    return json({ok: true, rev, ts: t, sent_ts: send ? t : r.sent_ts, changed: send ? false : !!r.sent_ts && d !== r.sent});
  }
  // what the public pages read: which campaigns' plans are up, or one of them
  campPub(k){
    if (!k) return json({up: Object.fromEntries(this.sql.exec("SELECT key, pub_ts FROM camps WHERE pub IS NOT NULL").toArray().map(r => [r.key, r.pub_ts]))}, 200, {"cache-control": "public, max-age=60"});
    const r = CAMPS[k] && this.sql.exec("SELECT pub, pub_ts, sent_ts FROM camps WHERE key = ? AND pub IS NOT NULL", String(k)).toArray()[0];
    return r ? json({key: k, name: CAMPS[k], ts: r.pub_ts, plan: JSON.parse(r.pub)}, 200, {"cache-control": "public, max-age=60"}) : CAMPS[k] ? json({key: k, name: CAMPS[k], plan: null}, 200, {"cache-control": "public, max-age=60"}) : json({error: "none"}, 404);
  }
  // the owner's list of links (made the first time it's asked for). "renew" swaps one campaign's link for a new one, keeping its plan;
  // "publish" puts a finished sheet on that campaign's page (the page that shows it treats every word as plain text); "hide" takes it down
  campList(b){
    const mk = () => [...crypto.getRandomValues(new Uint8Array(12))].map(x => x.toString(16).padStart(2, "0")).join("");
    for (const k in CAMPS) this.sql.exec("INSERT OR IGNORE INTO camps (key, tok) VALUES (?, ?)", k, mk());
    if (b && CAMPS[b.renew]) this.sql.exec("UPDATE camps SET tok = ? WHERE key = ?", mk(), b.renew);
    if (b && CAMPS[b.hide]) this.sql.exec("UPDATE camps SET pub = NULL, pub_ts = NULL WHERE key = ?", b.hide);
    if (b && CAMPS[b.publish]){ const s = JSON.stringify(obj(b.sheet)), r = this.sql.exec("SELECT sent_ts FROM camps WHERE key = ?", b.publish).toArray()[0];
      if (s.length < 20 || s.length > CBIG) return json({error: "invalid"}, 400); if (!r.sent_ts || r.sent_ts !== Math.round(+b.sent_ts)) return json({error: "newer"}, 409);
      this.sql.exec("UPDATE camps SET pub = ?, pub_ts = ? WHERE key = ?", s, r.sent_ts, b.publish); }
    const R = Object.fromEntries(this.sql.exec("SELECT key, tok, rev, ts, sent, sent_ts, pub_ts FROM camps").toArray().map(r => [r.key, r]));
    return json({camps: Object.keys(CAMPS).map(k => ({key: k, name: CAMPS[k], tok: R[k].tok, rev: R[k].rev, ts: R[k].ts, sent_ts: R[k].sent_ts, pub_ts: R[k].pub_ts, priv: R[k].sent ? JSON.parse(R[k].sent).priv || "" : ""}))});
  }

  // A page broke for someone. The same problem is one row however many people hit it; the third person sends one email.
  // Everything is checked and trimmed again here, because anyone can post to this address.
  async addOops(b, who){
    const what = String(b.what || ""), page = String(b.page || ""), at = String(b.at || "").replace(/[^\w\/.:@-]/g, "").slice(0, 90), by = String(b.by || "").replace(/[^\w .]/g, "").slice(0, 50);
    let msg = String(b.msg || "").replace(/[?#]\S*/g, "").replace(/\S+@\S+/g, "…").replace(/[^\x20-\x7e…’“”]/g, " ").replace(/\s+/g, " ").trim().slice(0, 180);
    if (!/^(js|data|script|api)$/.test(what) || !/^\/[\w\/.-]{0,80}$/.test(page) || msg.length < 3) return json({error: "invalid"}, 400);
    if (what === "data" || what === "api") msg = msg.replace(/\d{3,}/g, "N");   // map tiles are numbered: one missing tile and its neighbor are the same problem
    const now = Date.now(), key = (await hash("oops|" + [what, page, msg, at].join("|"))).slice(0, 12);
    this.sql.exec("DELETE FROM oops_seen WHERE ts < ?", now - 2 * 864e5); this.sql.exec("DELETE FROM oops WHERE last < ?", now - 60 * 864e5);
    if (this.sql.exec("SELECT COUNT(*) AS n FROM oops_seen WHERE who = ?", who).one().n >= 12) return json({error: "slow down"}, 429);
    const seen = this.sql.exec("SELECT 1 FROM oops_seen WHERE key = ? AND who = ?", key, who).toArray().length;
    let r = this.sql.exec("SELECT bys, people, told FROM oops WHERE key = ?", key).toArray()[0];
    if (!r){
      if (this.sql.exec("SELECT COUNT(*) AS n FROM oops").one().n >= 300) return json({ok: true});
      this.sql.exec("INSERT INTO oops (key, what, page, msg, at, bys, n, people, first, last) VALUES (?, ?, ?, ?, ?, '{}', 0, 0, ?, ?)", key, what, page, msg, at, now, now); r = {bys: "{}", people: 0, told: 0};
    }
    if (!seen) this.sql.exec("INSERT INTO oops_seen (key, who, ts) VALUES (?, ?, ?)", key, who, now);
    const B = JSON.parse(r.bys), people = r.people + (seen ? 0 : 1); if (!seen && (B[by] || Object.keys(B).length < 12)) B[by] = (B[by] || 0) + 1;
    this.sql.exec("UPDATE oops SET n = n + 1, people = ?, bys = ?, last = ? WHERE key = ?", people, JSON.stringify(B), now, key);
    if (people >= 3 && !r.told){ this.sql.exec("UPDATE oops SET told = 1 WHERE key = ?", key); await this.mail(`A page is breaking: ${page}`, `${people} people hit the same problem on https://shapechicago.city${page}\n\n${msg}\n${at}\n\nDetails: https://shapechicago.city/feedback/`); }
    return json({ok: true});
  }

  // Email a copy to the owner (owner, Nov. 16, 2026). Needs the send_email binding EMAIL (Cloudflare Email Service) in wrangler.jsonc;
  // without it, notes are only kept in the inbox at /feedback/. Plain text only: the note is whatever a visitor typed.
  async mail(subject, text){
    if (!this.env.EMAIL) return;
    try {
      await this.env.EMAIL.send({to: this.env.FEEDBACK_TO || "hello@shapechicago.city", from: {email: "feedback@shapechicago.city", name: "Shape Chicago feedback"}, subject: subject.slice(0, 120), text});
    } catch (e) { console.log("feedback email failed", String(e && e.message || e)); }
  }

  like(id, who){
    const row = this.sql.exec("SELECT id FROM plans WHERE id = ? AND gallery = 1", id).toArray()[0];
    if (!row) return json({error: "not found"}, 404);
    const had = this.sql.exec("SELECT 1 FROM likes WHERE plan = ? AND who = ?", id, who).toArray().length;
    if (!had){ this.sql.exec("INSERT INTO likes (plan, who) VALUES (?, ?)", id, who); this.sql.exec("UPDATE plans SET likes = likes + 1 WHERE id = ?", id); }
    return json({ok: true, likes: this.sql.exec("SELECT likes FROM plans WHERE id = ?", id).one().likes});
  }

  gallery(sort, hood, limit){
    const where = "gallery = 1" + (hood ? " AND hood = " + Math.round(hood) : "");
    const order = sort === "top" ? "likes DESC, homes DESC" : "ts DESC";
    const rows = this.sql.exec(`SELECT ${COLS} FROM plans WHERE ${where} ORDER BY ${order} LIMIT ${Math.max(1, Math.min(60, Math.round(limit) || 30))}`).toArray();
    return json({plans: rows});
  }

  stats(hood){
    const now = Date.now();
    if (!this.cache || now - this.cache.t > 60000){
      const rows = this.sql.exec("SELECT code, homes, hood FROM plans ORDER BY ts DESC LIMIT 20000").toArray();
      this.cache = {t: now, rows: rows.map(r => ({homes: r.homes, hood: r.hood, f: features(r.code)}))};
    }
    const summarize = (rows) => {
      const n = rows.length; if (!n) return {n: 0};
      const on = {}; BIT_KEYS.forEach(k => on[k] = rows.filter(r => r.f[k]).length / n);
      const lv = (k, m = 5) => [...Array(m).keys()].map(t => rows.filter(r => r.f[k] === t).length / n);
      const homes = rows.map(r => r.homes).sort((a, b) => a - b);
      return {n, avgHomes: Math.round(homes.reduce((a, b) => a + b, 0) / n), medianHomes: homes[Math.floor(n / 2)], policies: on,
        str: [0,1,2].map(t => rows.filter(r => r.f.str === t).length / n), aro: [0,1,2,3].map(t => rows.filter(r => r.f.aro === t).length / n),
        tod: lv("tod", 7), metra: lv("metra"), sub: lv("sub"), corr: lv("corr")};
    };
    const all = this.cache.rows;
    return json({all: summarize(all), hood: hood ? summarize(all.filter(r => r.hood === hood)) : null}, 200, {"cache-control": "public, max-age=60"});
  }
}
