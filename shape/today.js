/* What's new (home page, Dec. 30, 2026): one card for each subject with its newest story, something from our own records, our number with the tool behind it, and the next date.
   The numbers and dates come from progress/data/home.json (tools/progress/build.py, every day), the stories from news/data/top.json (tools/news/tryit.py, through the day).
   The subject with the newest story comes first; from early voting to Election Day the race for mayor does. tools/site/hubs.py runs cards() in node, so the page is complete before this script runs. */
(function(root){
  const MON = "Jan. Feb. March April May June July Aug. Sept. Oct. Nov. Dec.".split(" "), esc = s => String(s).replace(/[&<>"]/g, c => ({"&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;"}[c]));
  const ct = d => new Intl.DateTimeFormat("en-CA", {timeZone: "America/Chicago"}).format(d), days = (a, b) => Math.round((Date.parse(b + "T12:00Z") - Date.parse(a + "T12:00Z")) / 864e5), md = d => MON[+d.slice(5, 7) - 1] + " " + +d.slice(8, 10);
  const RACE = ["2027-01-21", "2027-02-23", "2027-04-06"];
  function cards(H, T, now, o = {}){
    const when = d => { const n = days(d, now); return o.plain ? md(d) : n === 0 ? "Today" : n === 1 ? "Yesterday" : md(d); }, out = [];
    for (const s of H.subjects){
      if (s.k === "race" && now > RACE[2]) continue;
      const N = (T && T[s.k] || []).map(x => ({...x, day: ct(new Date(x.d.replace("Z", ":00Z")))})).filter(x => days(x.day, now) <= 30), own = (s.own || []).filter(x => days(x[0], now) <= 21 && x[0] <= now).map(x => ({day: x[0], t: x[1], s: x[2], u: x[3], x: x[4], own: 1}));
      let L = [N[0], own[0] || N.slice(1).find(x => days(x.day, now) <= (N[0].x ? 7 : 14))].filter(Boolean); if (own[0] && N[0] && own[0].day > N[0].day) L.reverse(); if (L[1] && days(L[1].day, now) > 14) L.pop();   // old news doesn't fill space
      const y = L[0] && L[0].y && !["lot", "gap", "b-all"].includes(L[0].y.k) ? L[0].y : s.k === "race" ? race(now) : s.y;
      const e = (s.next || []).find(x => x[0] >= now && !(x[3] && x[3] * 1000 < Date.now() - 36e5));
      out.push({k: s.k, day: L[0] ? L[0].day : "", h: `<section class="h-card n-c" data-k="${s.k}"><a class="n-h" href="${s.u}"><img src="/shape/art/${s.i}.webp" alt="" width="64" height="48"><h2>${s.t}</h2><i aria-hidden="true">›</i></a>`
        + [0, 1].map(i => { const x = L[i]; if (!x) return L[0] && L[0].x ? `<p class="n-x"${L[0].own ? "" : ' translate="no" lang="en"'}>${esc(L[0].x)}</p>` : '<p class="n-x"></p>'; const fresh = o.seen && !x.own && x.d > o.seen;
            return `<div class="n-s${x.own ? " own" : ""}"><a href="${esc(x.u)}"${x.own ? "" : ' target="_blank" rel="noopener" translate="no" lang="en"'}>${esc(x.t)}</a><p><span${x.own ? "" : ' translate="no"'}>${esc(x.s)}</span><span class="n-d"${when(x.day) === "Today" ? ' data-i="Today, the date"' : ""}>${when(x.day)}</span>${fresh ? '<em class="n-new">New</em>' : ""}</p></div>`; }).join("")
        + `<div class="n-y"><p><b>${esc(y.n)}</b><span>${esc(y.l)}</span></p><a class="sc-btn" href="${esc(y.u)}">${esc(y.b)}</a></div>`
        + (e ? `<a class="n-n" href="${esc(e[2])}"${/^http/.test(e[2]) ? ' target="_blank" rel="noopener"' : ""}><small>Next</small><b>${md(e[0])}</b><span>${esc(e[1])}</span></a>` : '<span class="n-n"></span>') + "</section>"});
    }
    const first = now >= RACE[0] && now <= RACE[1] ? "race" : "";
    return out.sort((a, b) => (b.k === first) - (a.k === first) || b.day.localeCompare(a.day)).map(x => x.h).join("");
  }
  function race(now){ const d = now <= RACE[1] ? RACE[1] : RACE[2], n = days(now, d), L = now <= RACE[1] ? `to Election Day, ${md(d)}` : "to the runoff, if one is needed";
    return {n: n === 0 ? "Today" : n === 1 ? "1 day" : n + " days", l: n === 0 ? "is Election Day" : L, b: "Compare candidates", u: "/mayor/"}; }
  root.scToday = cards; if (typeof document === "undefined") return;   // node, writing the first version of the page
  const box = document.getElementById("new6"); if (!box) return;
  const q = new URLSearchParams(location.search).get("day"), now = /^\d{4}-\d\d-\d\d$/.test(q || "") ? q : ct(new Date()); let seen = ""; try { seen = localStorage.getItem("sc-home-seen") || ""; } catch (e){}
  const dl = document.getElementById("hD"); if (dl) dl.textContent = new Date(now + "T12:00Z").toLocaleDateString("en-US", {weekday: "long", timeZone: "UTC"}) + ", " + md(now);
  const J = u => fetch(u).then(r => r.ok ? r.json() : null).catch(() => null);
  Promise.all([J("/progress/data/home.json"), J("/news/data/top.json")]).then(([H, T]) => { if (!H) return; const h = cards(H, T, now, {seen: seen.length > 10 ? seen : ""}); box.innerHTML = h; if (window.scWalk) scWalk(box);
    const up = document.getElementById("hU"); if (up && T && T.updated && window.scFmt){ const t = scFmt.dateTime(T.updated); up.textContent = " Updated " + (ct(new Date(T.updated)) === now ? t.split(", ").pop() : t); up.hidden = false; }
    try { localStorage.setItem("sc-home-seen", new Date().toISOString().slice(0, 16) + "Z"); } catch (e){} });
})(typeof window === "undefined" ? globalThis : window);
