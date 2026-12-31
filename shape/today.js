/* The news on the home page (Dec. 31, 2026): the newest stories, moving one at a time across the city picture (shape/home.js). Stories come from news/data/top.json (tools/news/tryit.py, through the day)
   and our own records (progress/data/home.json, every day). Newest first, two a subject at most, never the same subject twice in a row, so the picture has somewhere to go.
   tools/site/hubs.py runs html() in node, so the page is complete before this script runs. */
(function(root){
  const MON = "Jan. Feb. March April May June July Aug. Sept. Oct. Nov. Dec.".split(" "), esc = s => String(s).replace(/[&<>"]/g, c => ({"&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;"}[c]));
  const ct = d => new Intl.DateTimeFormat("en-CA", {timeZone: "America/Chicago"}).format(d), days = (a, b) => Math.round((Date.parse(b + "T12:00Z") - Date.parse(a + "T12:00Z")) / 864e5), md = d => MON[+d.slice(5, 7) - 1] + " " + +d.slice(8, 10);
  const RACE = ["2027-01-21", "2027-02-23", "2027-04-06"];
  const MOST = 7, EACH = 2, OLD = 14;      // stories, stories a subject, days
  function list(H, T, now){
    let L = []; for (const s of H.subjects){ if (s.k === "race" && now > RACE[2]) continue; const x = {k: s.k, t: s.t};
      for (const n of T && T[s.k] || []) L.push({...n, ...x, h: n.t, day: ct(new Date(n.d.replace("Z", ":00Z")))});
      for (const n of s.own || []) if (n[0] <= now) L.push({...x, h: n[1], s: n[2], u: n[3], d: n[0] + "T12:00Z", day: n[0], own: 1}); }
    L = L.filter(x => days(x.day, now) <= OLD).sort((a, b) => b.d.localeCompare(a.d));
    const out = [], c = {}, take = i => { const x = L.splice(i, 1)[0]; c[x.k] = (c[x.k] || 0) + 1; out.push(x); };
    if (now >= RACE[0] && now <= RACE[1]){ const i = L.findIndex(x => x.k === "race"); if (i >= 0) take(i); }      // from early voting to Election Day the race for mayor leads
    while (out.length < MOST){ const ok = x => (c[x.k] || 0) < EACH; let i = L.findIndex(x => ok(x) && x.k !== (out.length ? out[out.length - 1].k : "")); if (i < 0) i = L.findIndex(ok); if (i < 0) break; take(i); }
    const o = turn(H.st, now, 1)[0]; out.splice(Math.min(2, out.length), 0, {k: "", t: "Our analysis", h: o.t, s: "Shape Chicago", u: o.u, d: "", day: "", own: 1});      // one of our own always runs third
    return out;
  }
  const day = (d, now, o) => { const n = days(d, now), t = o.plain ? md(d) : n === 0 ? "Today" : n === 1 ? "Yesterday" : md(d); return `<span class="n-d"${t === "Today" ? ' data-i="Today, the date"' : ""}>${t}</span>`; };
  const BUILD = /develop|tower|zoning|construct|apartment|homes|units|build|stories|high-rise|permit/i;      // only a story about building goes to The 78's plan; the rest keep the whole city
  const TOPIC = {budget: "Budget", transit: "Transit"};
  function html(H, T, now, o = {}){
    const L = list(H, T, now);
    return {fo: follow(H, now), an: ours(H, now), st: L.map(x => `<article class="st" data-k="${x.k === "housing" && !BUILD.test(x.h) ? "" : x.k}"><div class="st-in"><p class="st-k">${x.k === "housing" && BUILD.test(x.h) ? "Projects" : TOPIC[x.k] || x.t}</p><h2><a href="${esc(x.u)}"${x.own ? "" : ' target="_blank" rel="noopener" translate="no" lang="en"'}>${esc(x.h)}</a></h2><p class="st-m"><span${x.own ? "" : ' translate="no"'}>${esc(x.s)}</span>${x.day ? day(x.day, now, o) : ""}${!x.own && o.seen && x.d > o.seen ? '<em class="n-new">New</em>' : ""}</p></div></article>`).join(""),
      bars: L.map((x, j) => `<button type="button" aria-label="Story ${j + 1} of ${L.length}"><i><b></b></i></button>`).join("")};
  }
  /* Follow the city: six cards, each a small drawing made from today's numbers */
  function follow(H, now){
    const S = Object.fromEntries(H.subjects.map(s => [s.k, s])), F = H.fol, f = n => n.toLocaleString("en-US"), up = e => e[0] >= now && !(e[3] && e[3] * 1000 < Date.now() - 36e5), own = e => e[2].includes("2027-budget/"), B = (S.budget.next || []).filter(e => up(e) && own(e))[0];
    const seenE = {}, E = H.subjects.filter(s => s.k !== "race").flatMap(s => s.next || []).filter(e => up(e) && !own(e) && !seenE[e[0] + e[1]] && (seenE[e[0] + e[1]] = 1)).sort((a, b) => a[0].localeCompare(b[0])).slice(0, 6);
    const ax = (a, b) => `<span class="axs" aria-hidden="true"><i>${a}</i><i>${b}</i></span>`, cols = (Y, goal, l) => { const top = goal * 1.04; return `<span class="cols" aria-hidden="true"><em style="top:${(100 - 100 * goal / top).toFixed(1)}%"><span>${l}</span></em>${Y.map(([y, v], i) => `<i${i === Y.length - 1 ? ' class="a"' : ""} style="height:${100 * v / top}%;--i:${i}"></i>`).join("")}</span>` + ax(Y[0][0], Y[Y.length - 1][0]); },
      area = Y => { const m = Math.max(...Y.map(r => r[1])) * 1.04, P = Y.map(([, v], i) => `${(100 * i / (Y.length - 1)).toFixed(1)} ${(100 - 100 * v / m).toFixed(1)}`); return `<span class="area" aria-hidden="true"><svg viewBox="0 0 100 100" preserveAspectRatio="none"><path d="M0 100L${P.join("L")}L100 100Z"/><path class="ln" d="M${P.join("L")}"/></svg></span>` + ax(Y[0][0], Y[Y.length - 1][0]); };
    const card = (c, u, t, body) => `<a class="fc ${c}" href="${u}"><strong>${t}</strong>${body}</a>`, big = (n, l) => `<p><b class="n">${n}</b> <span>${l}</span></p>`, dots = (n, on, mid = 0) => `<span class="dots" aria-hidden="true">${Array.from({length: n}, (_, i) => `<i${i < on ? ' class="a"' : i < on + mid ? ' class="b"' : ""} style="--i:${i}"></i>`).join("")}</span>`;
    let race = ""; if (now <= RACE[2]){ const d = now <= RACE[1] ? RACE[1] : RACE[2], from = d === RACE[1] ? "2026-12-01" : RACE[1], n = days(now, d), at = x => (100 * days(from, x) / days(from, d)).toFixed(1), N = (S.race.next || []).filter(e => up(e) && e[0] < d);
      race = card("c-race", "/mayor/", "Race for mayor", big(n ? n + (n === 1 ? " day" : " days") : "Today", d === RACE[2] ? "to the runoff, if one is needed" : n ? "to Election Day, " + md(d) : "is Election Day")
        + `<span class="run" aria-hidden="true"><i class="done" style="width:${at(now)}%"></i>${N.map(e => `<i class="ev" style="left:${at(e[0])}%"></i>`).join("")}<i class="me" style="left:${at(now)}%"></i><svg viewBox="0 0 24 24"><path d="M12 1 L14.4 7.84 L21.53 6.5 L16.8 12 L21.53 17.5 L14.4 16.16 L12 23 L9.6 16.16 L2.47 17.5 L7.2 12 L2.47 6.5 L9.6 7.84 Z"/></svg></span>` + (N[0] ? `<span class="evs">${N.slice(0, 3).map(e => `<em><b>${md(e[0])}</b> <span>${esc(e[1])}</span></em>`).join("")}</span>` : "")); }
    const old = days(F.vote[0], now) > 60, budget = card("c-bud", "/2027-budget/", old ? "City budget" : "2027 budget", old ? big(esc(S.budget.y.n), esc(S.budget.y.l)) : big(F.vote[1] + "–" + F.vote[2], "City Council vote, " + md(F.vote[0])) + dots(F.vote[1] + F.vote[2], F.vote[1]) + (B ? `<em><b>${md(B[0])}</b> <span>${esc(B[1].replace(/^The 2027 budget takes/, "Takes"))}</span></em>` : ""));
    return race + budget + card("c-home", "/progress/housing/", "New homes", big(f(F.homes[0]), "permitted in the past year") + cols(F.homes[2], F.homes[1], `<b>${f(F.homes[1])}</b> <span>needed a year</span>`))
      + (E.length ? card("c-next", "/progress/decisions/", "What’s next", `<span class="dts">${E.map(e => `<span><small>${md(e[0]).split(" ")[0]}</small><b>${md(e[0]).split(" ")[1]}</b><span>${esc(e[1])}</span></span>`).join("")}</span>`) : "")
      + card("c-spr", "/progress/springfield/", "Springfield", big(F.bills[2], "bills that affect Chicago") + dots(F.bills[2], F.bills[0], F.bills[1]) + `<em><b>${F.bills[0]}</b> <span>became law</span></em>`)
      + card("c-cta", "/progress/around/", "CTA riders", big(F.cta[0] + "%", "of 2019’s riders are back") + area(F.cta[1]) + (F.cta[2] ? `<em><b>${F.cta[2] > 0 ? "+" : "−"}${Math.abs(F.cta[2])}%</b> <span>so far this year</span></em>` : ""));
  }
  /* Our analysis: a different story leads each day, the others beside it */
  const turn = (L, now, k = 0) => { const n = (Math.floor(Date.parse(now) / 864e5) + k) % L.length; return [...L.slice(n), ...L.slice(0, n)]; };
  function ours(H, now){
    const [a, ...r] = turn(H.st, now), im = (i, c = "") => `<img src="${i}" alt="" loading="lazy"${c}>`, say = x => `<span class="say"><b>${esc(x.n)}</b> <span>${esc(x.l)}</span></span>`;
    return `<a class="an-l${a.i[1] ? " two" : ""}" href="${a.u}"><span class="an-p">${im(a.i[0])}${a.i[1] ? im(a.i[1], ' class="aft"') + '<em class="was">2013</em><em class="is">Today</em>' : ""}</span><span class="an-t"><strong>${esc(a.t)}</strong>${say(a)}<i class="sc-btn primary">Read the story</i></span></a><span class="an-r">` + r.map(x => `<a class="an-s" href="${x.u}"><span class="an-p">${im(x.i[x.i.length - 1])}</span><span><strong>${esc(x.t)}</strong>${say(x)}</span></a>`).join("") + "</span>";
  }
  root.scToday = html; if (typeof document === "undefined") return;   // node, writing the first version of the page
  const E = i => document.getElementById(i); if (!E("trk")) return;
  const q = new URLSearchParams(location.search).get("day"), now = /^\d{4}-\d\d-\d\d$/.test(q || "") ? q : ct(new Date()); let seen = ""; try { seen = localStorage.getItem("sc-home-seen") || ""; } catch (e){}
  const J = u => fetch(u).then(r => r.ok ? r.json() : null).catch(() => null);
  Promise.all([J("/progress/data/home.json"), J("/news/data/top.json")]).then(([H, T]) => { if (!H) return; const h = html(H, T, now, {seen: seen.length > 10 ? seen : ""}); [["trk", h.st], ["bars", h.bars], ["fol", h.fo], ["ana", h.an]].forEach(([i, x]) => { E(i).innerHTML = x; if (window.scWalk) scWalk(E(i)); }); if (window.scReel) scReel(); draw();
    try { localStorage.setItem("sc-home-seen", new Date().toISOString().slice(0, 16) + "Z"); } catch (e){} });
  /* the cards draw themselves the first time they come on screen; with motion off they are simply there */
  function draw(){ const L = [...E("fol").children]; if (matchMedia("(prefers-reduced-motion: reduce)").matches || !("IntersectionObserver" in window)) return;
    const up = e => { const m = e.textContent.match(/^([\d,]+)(.*)$/s); if (!m || /–/.test(m[2])) return; const n = +m[1].replace(/,/g, ""), t0 = performance.now(), nd = e.firstChild; (function f(t){ const u = Math.min(1, (t - t0) / 900), v = Math.round(n * (1 - (1 - u) ** 3)); nd.nodeValue = v.toLocaleString("en-US") + m[2]; if (u < 1) requestAnimationFrame(f); })(t0); };
    const io = new IntersectionObserver(es => es.forEach(x => { if (x.isIntersecting){ io.unobserve(x.target); x.target.classList.remove("wait"); const b = x.target.querySelector("b.n"); if (b) up(b); } }), {threshold: .4}); L.forEach(c => { if (c.getBoundingClientRect().top > innerHeight * .8) c.classList.add("wait"); io.observe(c); }); }
})(typeof window === "undefined" ? globalThis : window);
