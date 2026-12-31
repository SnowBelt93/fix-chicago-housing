/* The news on the home page (Dec. 31, 2026): the newest stories, moving one at a time across the city picture (shape/home.js). Stories come from news/data/top.json (tools/news/tryit.py, through the day)
   and our own records (progress/data/home.json, every day). Newest first, two a subject at most, never the same subject twice in a row, so the picture has somewhere to go.
   tools/site/hubs.py runs html() in node, so the page is complete before this script runs. */
(function(root){
  const MON = "Jan. Feb. March April May June July Aug. Sept. Oct. Nov. Dec.".split(" "), esc = s => String(s).replace(/[&<>"]/g, c => ({"&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;"}[c]));
  const ct = d => new Intl.DateTimeFormat("en-CA", {timeZone: "America/Chicago"}).format(d), days = (a, b) => Math.round((Date.parse(b + "T12:00Z") - Date.parse(a + "T12:00Z")) / 864e5), md = d => MON[+d.slice(5, 7) - 1] + " " + +d.slice(8, 10);
  const RACE = ["2027-01-21", "2027-02-23", "2027-04-06"];
  const MOST = 8, EACH = 2, OLD = 14;      // stories, stories a subject, days
  function list(H, T, now){
    let L = []; for (const s of H.subjects){ if (s.k === "race" && now > RACE[2]) continue; const x = {k: s.k, t: s.t};
      for (const n of T && T[s.k] || []) L.push({...n, ...x, h: n.t, day: ct(new Date(n.d.replace("Z", ":00Z")))});
      for (const n of s.own || []) if (n[0] <= now) L.push({...x, h: n[1], s: n[2], u: n[3], d: n[0] + "T12:00Z", day: n[0], own: 1}); }
    L = L.filter(x => days(x.day, now) <= OLD).sort((a, b) => b.d.localeCompare(a.d));
    const out = [], c = {}, take = i => { const x = L.splice(i, 1)[0]; c[x.k] = (c[x.k] || 0) + 1; out.push(x); };
    if (now >= RACE[0] && now <= RACE[1]){ const i = L.findIndex(x => x.k === "race"); if (i >= 0) take(i); }      // from early voting to Election Day the race for mayor leads
    while (out.length < MOST){ const ok = x => (c[x.k] || 0) < EACH; let i = L.findIndex(x => ok(x) && x.k !== (out.length ? out[out.length - 1].k : "")); if (i < 0) i = L.findIndex(ok); if (i < 0) break; take(i); }
    return out;
  }
  const day = (d, now, o) => { const n = days(d, now), t = o.plain ? md(d) : n === 0 ? "Today" : n === 1 ? "Yesterday" : md(d); return `<span class="n-d"${t === "Today" ? ' data-i="Today, the date"' : ""}>${t}</span>`; };
  const BUILD = /develop|tower|zoning|construct|apartment|homes|units|build|stories|high-rise|permit/i;      // only a story about building goes to The 78's plan; the rest keep the whole city
  const TOPIC = {budget: "Budget", transit: "Transit"};
  function html(H, T, now, o = {}){
    const L = list(H, T, now);
    return {fo: follow(H, now), st: L.map(x => `<article class="st" data-k="${x.k === "housing" && !BUILD.test(x.h) ? "" : x.k}"><div class="st-in"><p class="st-k">${x.k === "housing" && BUILD.test(x.h) ? "Projects" : TOPIC[x.k] || x.t}</p><h2><a href="${esc(x.u)}"${x.own ? "" : ' target="_blank" rel="noopener" translate="no" lang="en"'}>${esc(x.h)}</a></h2><p class="st-m"><span${x.own ? "" : ' translate="no"'}>${esc(x.s)}</span>${day(x.day, now, o)}${!x.own && o.seen && x.d > o.seen ? '<em class="n-new">New</em>' : ""}</p></div></article>`).join(""),
      bars: L.map((x, j) => `<button type="button" aria-label="Story ${j + 1} of ${L.length}"><i><b></b></i></button>`).join("")};
  }
  /* Follow the city: six pages, each with what is current on it */
  function follow(H, now){
    const S = Object.fromEntries(H.subjects.map(s => [s.k, s])), up = e => e[0] >= now && !(e[3] && e[3] * 1000 < Date.now() - 36e5), B = (S.budget.next || []).filter(e => up(e) && e[2].startsWith("/2027-budget/"))[0];
    const E = H.subjects.flatMap(s => s.next || []).filter(e => up(e) && !e[2].startsWith("/2027-budget/")).sort((a, b) => a[0].localeCompare(b[0]))[0], y = k => [S[k].y.n, S[k].y.l.split(". ")[0]], d = now <= RACE[1] ? RACE[1] : RACE[2], n = days(now, d);
    const L = [now <= RACE[2] && ["Race for mayor", "/mayor/", n ? n + (n === 1 ? " day" : " days") : "Today", d === RACE[2] ? "to the runoff, if one is needed" : n ? "to Election Day, " + md(d) : "is Election Day"],
      ["2027 budget", "/2027-budget/", ...B ? [md(B[0]), B[1].replace(/^The 2027 budget takes/, "Takes")] : ["27–23", "City Council vote, Dec. 29"]], E && ["What’s next", "/progress/decisions/", md(E[0]), E[1]], ["Springfield", "/progress/springfield/", ...y("state")], ["City data", "/progress/", ...y("housing")], ["Our analysis", "/stories/", "", "Two-flats, empty shops and stalled projects"]].filter(Boolean);
    return L.map(([t, u, b, l]) => `<li><a href="${u}"><strong>${t}</strong><span>${b ? `<b>${esc(b)}</b> ` : ""}<span>${esc(l)}</span></span><i aria-hidden="true">›</i></a></li>`).join("");
  }
  root.scToday = html; if (typeof document === "undefined") return;   // node, writing the first version of the page
  const E = i => document.getElementById(i); if (!E("trk")) return;
  const q = new URLSearchParams(location.search).get("day"), now = /^\d{4}-\d\d-\d\d$/.test(q || "") ? q : ct(new Date()); let seen = ""; try { seen = localStorage.getItem("sc-home-seen") || ""; } catch (e){}
  const J = u => fetch(u).then(r => r.ok ? r.json() : null).catch(() => null);
  Promise.all([J("/progress/data/home.json"), J("/news/data/top.json")]).then(([H, T]) => { if (!H) return; const h = html(H, T, now, {seen: seen.length > 10 ? seen : ""}); [["trk", h.st], ["bars", h.bars], ["fol", h.fo]].forEach(([i, x]) => { E(i).innerHTML = x; if (window.scWalk) scWalk(E(i)); }); if (window.scReel) scReel();
    try { localStorage.setItem("sc-home-seen", new Date().toISOString().slice(0, 16) + "Z"); } catch (e){} });
})(typeof window === "undefined" ? globalThis : window);
