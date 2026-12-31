/* What's new (home page, Dec. 31, 2026): one story for each subject, with our number and the tool behind it. They play across the city picture (shape/home.js) and are listed under it with the next date.
   The numbers and dates come from progress/data/home.json (tools/progress/build.py, every day), the stories from news/data/top.json (tools/news/tryit.py, through the day).
   The subject with the newest story comes first; from early voting to Election Day the race for mayor does. tools/site/hubs.py runs html() in node, so the page is complete before this script runs. */
(function(root){
  const MON = "Jan. Feb. March April May June July Aug. Sept. Oct. Nov. Dec.".split(" "), esc = s => String(s).replace(/[&<>"]/g, c => ({"&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;"}[c]));
  const ct = d => new Intl.DateTimeFormat("en-CA", {timeZone: "America/Chicago"}).format(d), days = (a, b) => Math.round((Date.parse(b + "T12:00Z") - Date.parse(a + "T12:00Z")) / 864e5), md = d => MON[+d.slice(5, 7) - 1] + " " + +d.slice(8, 10);
  const RACE = ["2027-01-21", "2027-02-23", "2027-04-06"];
  /* one entry a subject: its newest story (n), our number with the tool behind it (y) and the next date (e); newest story first */
  function list(H, T, now, o = {}){
    const out = [];
    for (const s of H.subjects){
      if (s.k === "race" && now > RACE[2]) continue;
      const N = (T && T[s.k] || []).map(x => ({...x, day: ct(new Date(x.d.replace("Z", ":00Z")))})).filter(x => days(x.day, now) <= 30), own = (s.own || []).filter(x => days(x[0], now) <= 21 && x[0] <= now).map(x => ({day: x[0], t: x[1], s: x[2], u: x[3], own: 1}));
      let n = N[0], m = N[1]; if (own[0] && (!n || own[0].day > n.day)){ m = n; n = own[0]; }
      const y = n && n.y && !["lot", "gap", "b-all"].includes(n.y.k) ? n.y : s.k === "race" ? race(now) : s.y;
      out.push({k: s.k, t: s.t, u: s.u, i: s.i, n, m, y, day: n ? n.day : "", e: (s.next || []).find(x => x[0] >= now && !(x[3] && x[3] * 1000 < Date.now() - 36e5))});
    }
    const first = now >= RACE[0] && now <= RACE[1] ? "race" : "";
    return out.sort((a, b) => (b.k === first) - (a.k === first) || b.day.localeCompare(a.day));
  }
  const day = (d, now, o) => { const n = days(d, now), t = o.plain ? md(d) : n === 0 ? "Today" : n === 1 ? "Yesterday" : md(d); return `<span class="n-d"${t === "Today" ? ' data-i="Today, the date"' : ""}>${t}</span>`; };
  const link = n => `<a href="${esc(n.u)}"${n.own ? "" : ' target="_blank" rel="noopener" translate="no" lang="en"'}>${esc(n.t)}</a>`, src = (n, now, o) => `<span${n.own ? "" : ' translate="no"'}>${esc(n.s)}</span>${day(n.day, now, o)}${!n.own && o.seen && n.d > o.seen ? '<em class="n-new">New</em>' : ""}`;
  /* the stories that move across the picture, the bars that count them, and the list under it. The picture rests on the first story, so its line in the list has that subject's second one. */
  function html(H, T, now, o = {}){
    const L = list(H, T, now, o), S = L.filter(x => x.n);
    return {st: S.map(x => `<article class="st" data-k="${x.k}"><div class="st-in"><p class="st-k">${x.t}</p><h2>${link(x.n)}</h2><p class="st-m">${src(x.n, now, o)}</p><div class="st-y"><p><b>${esc(x.y.n)}</b><span>${esc(x.y.l)}</span></p><a class="sc-btn" href="${esc(x.y.u)}">${esc(x.y.b)}</a></div></div></article>`).join(""),
      bars: S.map(x => `<button type="button" data-k="${x.k}"><i><b></b></i><span>${x.t}</span></button>`).join(""),
      rows: L.map((x, j) => [x, !j && x.m || x.n]).map(([x, n]) => `<li class="r" data-k="${x.k}"><a class="r-s" href="${x.u}"><img src="/shape/art/${x.i}.webp" alt="" width="64" height="48"><b>${x.t}</b></a><div class="r-n">${n ? link(n) + `<p>${src(n, now, o)}</p>` : ""}</div>`
        + (x.e ? `<a class="r-e" href="${esc(x.e[2])}"${/^http/.test(x.e[2]) ? ' target="_blank" rel="noopener"' : ""}><b>${md(x.e[0])}</b><span>${esc(x.e[1])}</span></a>` : '<span class="r-e"></span>') + "</li>").join("")};
  }
  function race(now){ const d = now <= RACE[1] ? RACE[1] : RACE[2], n = days(now, d), L = now <= RACE[1] ? `to Election Day, ${md(d)}` : "to the runoff, if one is needed";
    return {n: n === 0 ? "Today" : n === 1 ? "1 day" : n + " days", l: n === 0 ? "is Election Day" : L, b: "Compare candidates", u: "/mayor/"}; }
  root.scToday = html; if (typeof document === "undefined") return;   // node, writing the first version of the page
  const E = i => document.getElementById(i); if (!E("new6")) return;
  const q = new URLSearchParams(location.search).get("day"), now = /^\d{4}-\d\d-\d\d$/.test(q || "") ? q : ct(new Date()); let seen = ""; try { seen = localStorage.getItem("sc-home-seen") || ""; } catch (e){}
  const dl = document.getElementById("hD"); if (dl) dl.textContent = new Date(now + "T12:00Z").toLocaleDateString("en-US", {weekday: "long", timeZone: "UTC"}) + ", " + md(now);
  const J = u => fetch(u).then(r => r.ok ? r.json() : null).catch(() => null);
  Promise.all([J("/progress/data/home.json"), J("/news/data/top.json")]).then(([H, T]) => { if (!H) return; const h = html(H, T, now, {seen: seen.length > 10 ? seen : ""}); [["new6", h.rows], ["trk", h.st], ["bars", h.bars]].forEach(([i, x]) => { E(i).innerHTML = x; if (window.scWalk) scWalk(E(i)); }); if (window.scReel) scReel();
    const up = document.getElementById("hU"); if (up && T && T.updated && window.scFmt){ const t = scFmt.dateTime(T.updated); up.textContent = " Updated " + (ct(new Date(T.updated)) === now ? t.split(", ").pop() : t); up.hidden = false; }
    try { localStorage.setItem("sc-home-seen", new Date().toISOString().slice(0, 16) + "Z"); } catch (e){} });
})(typeof window === "undefined" ? globalThis : window);
