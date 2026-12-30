/* One way to write dates and numbers on every page (Nov. 12, 2026):
     scFmt.date("2026-11-12")      → "Nov. 12, 2026"   (AP months: March–July spelled out, Sept.)
     scFmt.date(d, {year:false})   → "Nov. 12";  {weekday:true} → "Thursday, Nov. 12, 2026" ("short" → "Thu., …")
     scFmt.month(d)                → "Nov. 2025"   (all dates are shown in Chicago time)
     scFmt.dateTime(d)             → "Nov. 12, 2026, 9:05 p.m."
     scFmt.money(882.4e6)          → "$882M"; 1.24e9 → "$1.2B"; 4.5e6 → "$4.5M"; 45000 → "$45,000"
     scFmt.num(3916)               → "3,916"
     scFmt.pct(0.334)              → "33%"   (pct(x, 1) keeps one decimal) */
window.scFmt = window.scFmt || (function(){
  const MON = ["Jan.", "Feb.", "March", "April", "May", "June", "July", "Aug.", "Sept.", "Oct.", "Nov.", "Dec."];
  const toD = d => d instanceof Date ? d : typeof d === "number" ? new Date(d) : /^\d{4}-\d{2}-\d{2}$/.test(d) ? new Date(d + "T12:00:00") : new Date(String(d).replace(/T(\d\d:\d\d)Z$/, "T$1:00Z"));
  const P = (d, o) => { const f = new Intl.DateTimeFormat("en-US", Object.assign({timeZone: "America/Chicago"}, o)); const r = {}; f.formatToParts(d).forEach(x => r[x.type] = x.value); return r; };
  const WD = {Mon: "Mon.", Tue: "Tue.", Wed: "Wed.", Thu: "Thu.", Fri: "Fri.", Sat: "Sat.", Sun: "Sun."};
  const date = (d, o) => { d = toD(d); if (isNaN(d)) return ""; o = o || {};
    const r = P(d, {year: "numeric", month: "numeric", day: "numeric", weekday: o.weekday === "short" ? "short" : "long"});
    const w = o.weekday ? (o.weekday === "short" ? WD[r.weekday] || r.weekday : r.weekday) + ", " : "";
    return w + MON[+r.month - 1] + " " + (+r.day) + (o.year === false ? "" : ", " + r.year); };
  const month = d => { d = toD(d); if (isNaN(d)) return ""; const r = P(d, {year: "numeric", month: "numeric"}); return MON[+r.month - 1] + " " + r.year; };
  const time = d => { d = toD(d); const r = P(d, {hour: "numeric", minute: "2-digit", hour12: true}); return (+r.hour) + (r.minute !== "00" ? ":" + r.minute : "") + " " + (r.dayPeriod === "AM" ? "a.m." : "p.m."); };
  const num = (n, dp) => n == null || isNaN(n) ? "–" : Number(n).toLocaleString("en-US", {maximumFractionDigits: dp || 0, minimumFractionDigits: dp || 0});
  const money = n => { if (n == null || isNaN(n)) return "–"; const s = n < 0 ? "−" : "", a = Math.abs(n);
    if (a >= 1e9) return s + "$" + (a / 1e9).toFixed(a >= 1e10 ? 0 : 1).replace(/\.0$/, "") + "B";
    if (a >= 1e6) return s + "$" + (a / 1e6).toFixed(a >= 1e7 ? 0 : 1).replace(/\.0$/, "") + "M";
    return s + "$" + num(a); };
  return {date, month, time, dateTime: d => date(d) + ", " + time(d), num, money, pct: (x, dp) => x == null || isNaN(x) ? "–" : (x * 100).toFixed(dp || 0) + "%", MON};
})();

/* Which way a page slides in (Dec. 26, 2026): a link moves you forward; Back, "Previous" and the trail at the top of a page
   ("Home › Progress") move you the other way. shape.css has both (search "back"). This has to run before the page is first drawn. */
(function(){
  let away = false; const KEY = "sc-way";
  // the browser asks for this rule the moment the page appears, sometimes before shape.css (which has it too) is ready
  if (!matchMedia("(prefers-reduced-motion: reduce)").matches){ const st = document.createElement("style"); st.textContent = "@view-transition{navigation:auto}"; document.head.appendChild(st); }
  addEventListener("click", e => { const a = e.target.closest && e.target.closest("a[href]"); if (a && (a.closest(".sc-trail") || a.closest(".pn") && !a.classList.contains("nx") || /^\s*‹/.test(a.textContent))) try { sessionStorage.setItem(KEY, Date.now()); } catch (x) {} }, true);
  addEventListener("pagehide", () => { away = true; });
  addEventListener("pagereveal", e => {
    const a = window.navigation && navigation.activation, n = performance.getEntriesByType("navigation")[0]; let back = a && a.from ? a.navigationType === "traverse" && a.entry.index < a.from.index : away || !!n && n.type === "back_forward"; away = false;
    try { const t = +sessionStorage.getItem(KEY); sessionStorage.removeItem(KEY); if (t && Date.now() - t < 6000) back = true; } catch (x) {}
    if (back && e.viewTransition && e.viewTransition.types) e.viewTransition.types.add("back");
  });
})();

/* When something on a page breaks (Dec. 27, 2026), a short anonymous note goes to the private feedback inbox so it can be fixed.
   Sent: the page, what broke, where in our own code, and the kind of browser. Never sent: anything typed, an address, a plan, or
   whatever comes after ? or # in the page's link. Skipped: lost connections, robots, browser extensions, pages being left.
     scOops("js", "what happened", "/file.js:12") */
window.scOops = (function(){
  const on = /(^|\.)shapechicago\.city$/.test(location.hostname) || window.__oops, ua = navigator.userAgent, send = window.fetch, sent = {}; let gone = false, n = 0;
  if (!on || !send || !window.__oops && (navigator.webdriver || /bot|crawl|spider|slurp|headless|lighthouse|preview|facebookexternal/i.test(ua))) return () => {};
  addEventListener("pagehide", () => { gone = true; }); addEventListener("pageshow", () => { gone = false; });
  addEventListener("beforeunload", () => { gone = true; setTimeout(() => { gone = false; }, 5000); });
  const kind = (() => { const v = r => (ua.match(r) || [])[1], os = /iPhone|iPod/.test(ua) ? "iPhone" : /iPad/.test(ua) || /Macintosh/.test(ua) && navigator.maxTouchPoints > 1 ? "iPad" : /Android/.test(ua) ? "Android" : /CrOS/.test(ua) ? "Chromebook" : /Windows/.test(ua) ? "Windows" : /Macintosh/.test(ua) ? "Mac" : /Linux/.test(ua) ? "Linux" : "other";
    const app = /Instagram|FBAN|FBAV|Reddit|Twitter|LinkedInApp|TikTok|musical_ly/i.test(ua) ? " in an app" : "";
    const b = [["Edge", /Edg(?:iOS|A)?\/(\d+)/], ["Samsung Internet", /SamsungBrowser\/(\d+)/], ["Firefox", /(?:Firefox|FxiOS)\/(\d+)/], ["Chrome", /(?:Chrome|CriOS)\/(\d+)/], ["Safari", /Version\/(\d+(?:\.\d+)?)/]].find(x => x[1].test(ua));
    return (b ? b[0] + " " + v(b[1]) : os === "iPhone" || os === "iPad" ? "Safari" + (v(/OS (\d+)_/) ? " " + v(/OS (\d+)_/) : "") : "a browser") + " on " + os + app; })();
  const tidy = (t, k) => String(t || "").split(location.origin).join("").replace(/[?#][^\s:)]*/g, "").replace(/"[^"]{12,}("|$)/g, '"…"').replace(/\s+/g, " ").trim().slice(0, k);
  return function(what, msg, at){
    msg = tidy(msg, 180); at = tidy(at, 90); const key = what + msg + at;
    if (!msg || gone || sent[key] || n >= 4) return; sent[key] = 1;
    // wait a moment: a page that is being left breaks its own downloads, and that isn't news
    setTimeout(() => { if (gone || navigator.onLine === false || n >= 4) return; n++;
      try { const d = new Date().toISOString().slice(0, 10), o = JSON.parse(localStorage.getItem("sc-oops") || "{}"), m = o.d === d ? o.k : []; if (m.includes(key)) return; localStorage.setItem("sc-oops", JSON.stringify({d, k: m.concat(key).slice(-20)})); } catch (e) {}
      send.call(window, "/api/oops", {method: "POST", keepalive: true, headers: {"content-type": "application/json"}, body: JSON.stringify({what, page: location.pathname, msg, at, by: kind})}).catch(() => {}); }, 1500);
  };
})();
(function(){
  // errors that come from extensions, in-app browsers and the browser itself, not from this site
  const NOISE = /^Script error|ResizeObserver loop|AbortError|aborted|Autofill|messageHandlers|__firefox__|Java object is gone|ethereum|solana|view ?transition|transition was|play\(\) request|user gesture|Failed to fetch|NetworkError|Load failed|network connection|cancell?ed|timed out|QuotaExceeded/i;
  const ours = u => { try { const x = new URL(u); return x.origin === location.origin || /^(unpkg\.com|cdn\.jsdelivr\.net)$/.test(x.hostname); } catch (e) { return false; } };
  addEventListener("error", e => { if (e.message && ours(e.filename) && !NOISE.test(e.message)) scOops("js", e.message, e.filename + ":" + e.lineno); });
  addEventListener("unhandledrejection", e => { const r = e.reason, m = String(r && r.message || ""), k = String(r && r.stack || "");
    if (!m || r.name === "AbortError" || NOISE.test(m) || /extension:\/\//.test(k)) return;
    const w = (k.match(/https?:\/\/[^\s)]+?:\d+(?=:\d+)/g) || []).find(ours); if (w) scOops("js", m, w); });
})();

/* Data guard, loaded first on every page that reads data files. If one of this site's data files (JSON, building files) fails to
   load, or a page chokes on one, the reader gets one plain note with a Refresh button instead of a blank or frozen page.
   Calls to /api/ (plans, endorsements) are optional extras, so their failures are left to each page. */
(function(){
  let shown = false;
  const own = u => { try { const x = new URL(u, location.href); return x.origin === location.origin && !/^\/api\//.test(x.pathname) && /\.(json|wasm|bin|xml)$/.test(x.pathname); } catch (e) { return false; } };
  function note(){
    if (shown) return; shown = true;
    const go = () => {
      const d = document.createElement("div"); d.className = "sc-dataerr"; d.setAttribute("role", "alert");
      d.innerHTML = '<span>Some of this page\'s data didn\'t load. Check your connection, then refresh.</span><button type="button">Refresh</button><button type="button" aria-label="Close">×</button>';
      d.style.cssText = "position:fixed;left:50%;bottom:16px;transform:translateX(-50%);z-index:99;display:flex;gap:10px;align-items:center;flex-wrap:wrap;justify-content:center;" +
        "max-width:calc(100vw - 24px);background:#fff;border:1px solid #d7dce2;border-radius:14px;box-shadow:0 10px 30px rgba(20,30,50,.18);padding:10px 12px 10px 16px;" +
        "font:14px/1.4 'Instrument Sans',system-ui,sans-serif;color:#1a1d21";
      const [, r, x] = d.children;
      r.style.cssText = "font:600 14px 'Instrument Sans',system-ui,sans-serif;background:#2b5da0;color:#fff;border:0;border-radius:999px;padding:9px 16px;min-height:40px;cursor:pointer";
      x.style.cssText = "font:20px/1 system-ui;background:none;border:0;color:#5a6069;min-width:40px;min-height:40px;cursor:pointer";
      r.onclick = () => location.reload(); x.onclick = () => d.remove();
      document.body.appendChild(d);
    };
    // wait a moment: if the page already explains the failure itself, don't add a second note
    const later = () => setTimeout(() => { if (!/didn.t load|couldn.t load/i.test(document.body.innerText)) go(); }, 1200);
    document.body ? later() : document.addEventListener("DOMContentLoaded", later);
  }
  const f = window.fetch;
  if (f) window.fetch = function(input){
    const u = typeof input === "string" ? input : input && input.url;
    const p = f.apply(this, arguments);
    // tiles (lot, rules, grants, street, address shards) are fetched by position and some simply don't exist: a 404 there is normal
    if (u && own(u)) p.then(r => { if (!r.ok && r.status !== 304 && !(r.status === 404 && /\/data\/(t|r|g|a)\//.test(u))){ note(); scOops("data", new URL(u, location.href).pathname, String(r.status)); } }, e => { if (!e || e.name !== "AbortError") note(); });
    else if (u && /^\/api\/|\/\/[^/]*shapechicago\.city\/api\//.test(u)) p.then(r => { if (r.status >= 500) scOops("api", new URL(u, location.href).pathname, String(r.status)); }, () => {});
    return p;
  };
  addEventListener("unhandledrejection", e => { const m = String(e.reason && e.reason.message || e.reason || ""); if (/JSON|Failed to fetch|NetworkError|Load failed/i.test(m)) note(); });
  // a map or chart library from the CDN that fails to load
  addEventListener("error", e => { const t = e.target; if (t && t.tagName === "SCRIPT" && t.src && !/cloudflareinsights/.test(t.src)){ note(); scOops("script", t.src.replace(/^https?:\/\//, "")); } }, true);
  window.scDataError = note;
})();

/* ONE MAP KEY (Dec. 29, 2026, the owner: "Every map needs to describe what the icons, dots, and gradients mean").
   rows = [kind, color, words]; kinds: box, dot, size (a small and a big dot), ring, line, dash, road, ramp (color = a list), hatch, num, star; ["h", words] = a heading. Styles: "ONE MAP KEY" in shape.css.
   scKy() writes the list; scKeyBox() keeps it in a box over a full-screen map that folds to a button. */
window.scKy = (rows, cls) => `<ul class="sc-ky${cls ? " " + cls : ""}">` + rows.filter(Boolean).map(([k, c, t]) => k === "h" ? `<li class="h">${c}</li>` : `<li><i class="${k}" style="${Array.isArray(c) ? "--g:" + c.join(",") : "--k:" + c}"${k === "num" ? "" : ' aria-hidden="true"'}>${k === "num" ? "1" : ""}</i><span>${t}</span></li>`).join("") + "</ul>";
window.scKeyBox = (el, rows) => {
  rows = rows.filter(Boolean); let d = el.querySelector("details");
  if (!d){ el.classList.add("sc-mapkey", "sc-kyb"); el.innerHTML = "<details><summary>Map key</summary><div></div></details>"; d = el.firstChild; let o = null; try { o = localStorage.getItem("sc-key"); } catch (e){}
    d.open = innerWidth >= 860 ? o !== "0" : false; d.firstChild.addEventListener("click", () => { if (innerWidth >= 860) try { localStorage.setItem("sc-key", d.open ? "0" : "1"); } catch (e){} }); }
  const h = scKy(rows, "col"); if (d._h !== h){ d._h = h; d.children[1].innerHTML = h; } el.hidden = !rows.length;
  // on phones the list stays inside the open part of the map, and scrolls
  const fit = () => { const b = d.children[1], top = q => { const e = document.querySelector(q); return e ? e.getBoundingClientRect() : null; }; b.style.maxHeight = ""; if (!d.open || innerWidth >= 860) return;
    const t1 = el.getBoundingClientRect().top; b.style.maxHeight = "0px"; const r0 = el.getBoundingClientRect(), t0 = b.getBoundingClientRect().top;
    if (r0.top - t1 > 4){ const h = top("#hud") || top(".sc-head"); b.style.maxHeight = Math.max(60, r0.top - (h ? h.bottom : 0) - 12) + "px"; return; }   // hangs from the bottom of the map
    let y = innerHeight; for (const q of document.querySelectorAll("#panel,#sheet,.sheet,#strip")){ const r = q.getBoundingClientRect(); if (r.height && r.width > innerWidth * .6 && r.top > t0 + 40) y = Math.min(y, r.top); }
    b.style.maxHeight = Math.max(96, y - t0 - 18) + "px"; };
  if (!d._f){ d._f = 1; d.addEventListener("toggle", fit); addEventListener("resize", fit); el._fit = fit; } fit();
};
/* a story on another page opened this tool at one option, such as /budget/?try=head. Read here because the tools start before shape.js does. */
window.scTryQ = (new URLSearchParams(location.search).get("try") || "").match(/^[\w:,+-]{1,60}$/) ? new URLSearchParams(location.search).get("try").split(",").map(x => x.split(":")) : null;
/* our own number beside a story, with the tool behind it (tools/news/tryit.py chooses it). seen = a Set, so a list shows each general one once */
window.scTry = (y, seen) => { if (!y || seen && y.k !== "lot" && seen.has(y.k)) return ""; if (seen) seen.add(y.k); const e = s => String(s).replace(/[&<>"]/g, c => ({"&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;"}[c])); return `<a class="sc-try" href="${e(y.u)}"><b>${e(y.n)}</b><span>${e(y.l)}</span><em>${e(y.b)}</em></a>`; };
