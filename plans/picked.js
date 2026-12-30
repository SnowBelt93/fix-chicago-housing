/* Most common choices: the choices that turn up most in the plans, drawn above the plans themselves on /plans/. */
(() => {
const MORE = '<details class="srcf pmore"><summary>Everything people picked</summary>';
const S = window.SCPlans, $ = id => document.getElementById(id), esc = S.esc, fmt = S.fmt;
const MIN = 3;   // fewer plans than this: say so instead of drawing shares of almost nothing
let D = null, G = null, LVS = [], kind = "housing", got = null;
const pct = (n, of) => of ? Math.round(n / of * 100) : 0;
const pctTxt = (n, of) => { const p = of ? n / of * 100 : 0; return p > 0 && p < 1 ? "<1%" : Math.round(p) + "%"; };
const bar = (label, n, of, o) => { o = o || {}; const w = of ? Math.max(n ? 1.5 : 0, n / (o.max || of) * 100) : 0;
  return '<li class="' + (o.cls || "") + '"' + (o.a ? ' data-a="' + o.a + '" tabindex="0"' : "") + '><span class="t">' + esc(label) + (o.small ? '<small>' + esc(o.small) + '</small>' : "") + '</span><span class="v">' + (o.v != null ? esc(o.v) : pctTxt(n, of)) + '</span><span class="track"><i style="width:' + w.toFixed(1) + '%"></i></span></li>'; };
const tops = a => '<div class="tops">' + a.map(([b, s]) => '<div><b>' + esc(b) + '</b><span>' + esc(s) + '</span></div>').join("") + '</div>';

/* ---------- housing: every finished run ---------- */
function shade(t){ // 0..1 → light gray to deep navy
  const st = [[231,235,239],[156,196,230],[43,93,160],[20,51,95]], x = Math.max(0, Math.min(1, t)) * 3, i = Math.min(2, Math.floor(x)), f = x - i;
  return "rgb(" + st[i].map((v, k) => Math.round(v + (st[i + 1][k] - v) * f)).join(",") + ")";
}
function housing(){
  const H = D.housing, n = H.n;
  if (n < MIN) return "";
  const ar = H.area.map((c, i) => [i, c]).slice(1).filter(x => x[1]).sort((a, b) => b[1] - a[1]), mx = ar.length ? ar[0][1] : 1;
  const on = S.BIT_KEYS.map(k => [k, H.on[k] || 0]), good = on.filter(([k]) => !S.CUT.has(k)).sort((a, b) => b[1] - a[1]), cut = on.filter(([k]) => S.CUT.has(k)).sort((a, b) => b[1] - a[1]);
  const lv = H.lv, near = lv.tod.slice(1).reduce((s, v) => s + v, 0);
  const topTier = lv.tod.map((v, i) => [i, v]).slice(1).sort((a, b) => b[1] - a[1])[0];
  let h = '<p class="basis">Based on <b>' + fmt(n) + '</b> plans run to 2041.</p>';
  h += tops([[pctTxt(H.hoods, n), "rezoned at least one neighborhood"], [pctTxt(near, n), "allowed more homes near the L"], [good[0] && good[0][1] ? S.SHORT[good[0][0]] : "–", good[0] && good[0][1] ? "most turned-on policy (" + pctTxt(good[0][1], n) + " of plans)" : "no policy turned on yet"]]);
  // map + list
  let m = '<svg viewBox="-10 -10 ' + (G.w + 20) + ' 1020" role="img" aria-label="Map: share of plans that rezoned each neighborhood">';
  for (const a in G.areas){ const c = H.area[a] || 0; m += '<path class="a" data-a="' + a + '" d="' + G.areas[a] + '" fill="' + shade(c / mx) + '" stroke="#fff" stroke-width="3"><title>' + esc(S.AREAS[a]) + ': ' + pctTxt(c, n) + ' of plans</title></path>'; }
  for (const [x, y] of G.L) m += '<circle cx="' + x + '" cy="' + y + '" r="4" fill="#fff" stroke="#5a6069" stroke-width="1.5" pointer-events="none"/>';
  m += '</svg>';
  h += MORE + '<div class="grid"><section class="card"><h2>Neighborhoods people rezoned</h2><p class="sub">Darker means more plans changed its zoning.</p><div class="mapw">' + m + '<p class="cap" id="cap" aria-live="polite">Tap a neighborhood</p>' + scKy([["ramp", ["#e7ebef", "#a9c3e6", "#2b5da0", "#1d4580"], "0% to " + pctTxt(mx, n) + " of plans"], ["ring", "#5a6069", "L station"]]) + '</div></section>';
  h += '<section class="card"><h2>Rezoned most</h2><p class="sub">Share of plans that changed each neighborhood.</p><ul class="bars" id="hoodList">' + (ar.length ? ar.slice(0, 12).map(([a, c]) => bar(S.AREAS[a], c, n, {max: mx, a})).join("") : '<li>No neighborhood rezoned yet.</li>') + '</ul></section>';
  // policies
  h += '<section class="card"><h2>Policies people turned on</h2><p class="sub">Share of plans with each policy on.</p><ul class="bars">' + good.map(([k, c]) => bar(S.SHORT[k], c, n)).join("") + '</ul>';
  h += '<h3>Policies that cut housing</h3><ul class="bars">' + cut.map(([k, c]) => bar(S.SHORT[k], c, n, {cls: "cut"})).join("") + '</ul></section>';
  // how far people went
  const tierBar = (title, arr, maxT) => { const tot = arr.reduce((s, v) => s + v, 0) || 1; let b = ""; for (let t = 0; t <= maxT; t++) if (arr[t]) b += '<i style="width:' + (arr[t] / tot * 100).toFixed(2) + '%;background:' + (t ? S.COLOR[t] : "#dfe3e8") + '" title="' + (t ? S.TIER[t] : "No change") + ': ' + pctTxt(arr[t], tot) + '"></i>';
    const best = arr.map((v, i) => [i, v]).sort((a, b) => b[1] - a[1])[0];
    return '<div class="row"><b>' + title + '</b><div class="bar" role="img" aria-label="' + title + ': ' + arr.map((v, i) => v ? (i ? S.TIER[i] : "no change") + " " + pctTxt(v, tot) : "").filter(Boolean).join(", ") + '">' + b + '</div><p>Most common: ' + (best[0] ? S.TIER[best[0]] : "no change") + ' (' + pctTxt(best[1], tot) + ')</p></div>'; };
  const optBar = (title, arr, labels, cols) => { const tot = arr.reduce((s, v) => s + v, 0) || 1; let b = "", lg = []; arr.forEach((v, i) => { if (v){ b += '<i style="width:' + (v / tot * 100).toFixed(2) + '%;background:' + cols[i] + '"></i>'; lg.push(labels[i] + " " + pctTxt(v, tot)); } });
    return '<div class="row"><b>' + title + '</b><div class="bar" role="img" aria-label="' + title + ': ' + lg.join(", ") + '">' + b + '</div><p>' + lg.map(x => { const i = x.lastIndexOf(" "); return '<span><span>' + esc(x.slice(0, i)) + '</span> ' + esc(x.slice(i + 1)) + '</span>'; }).join(" · ") + '</p></div>'; };
  h += '<section class="card"><h2>How far people went</h2><p class="sub">The tallest buildings each plan allowed, by place.</p><div class="stk">' + tierBar("Near the L", lv.tod, 6) + tierBar("Near Metra", lv.metra, 4) + tierBar("On main streets", lv.corr, 4) + '</div>'
    + '<div class="lg"><span><i style="background:#dfe3e8"></i>No change</span>' + [1, 2, 3, 4, 5, 6].map(t => '<span><i style="background:' + S.COLOR[t] + '"></i>' + S.TIER[t] + '</span>').join("") + '</div>'
    + '<h3>Other choices</h3><div class="stk">' + optBar("Old offices turned into homes", lv.office, ["None", "10%", "25%", "50%"], ["#dfe3e8", "#a9c3e6", "#2b5da0", "#1d4580"])
    + optBar("Short-term rentals", lv.str, ["No limit", "Limits", "Tight limits"], ["#dfe3e8", "#a9c3e6", "#2b5da0"])
    + optBar("Affordable homes required", [lv.aro[3] || 0, lv.aro[0] || 0, lv.aro[1] || 0, lv.aro[2] || 0], ["None", "10%", "20% (today)", "30%"], ["#e8b7bf", "#a9c3e6", "#dfe3e8", "#2b5da0"]) + '</div></section></div></details>';
  return h;
}
function wireHousing(){
  const cap = $("cap"), list = $("hoodList"), H = D.housing; if (!cap) return;
  const svg = cap.previousElementSibling;
  const show = a => { svg.querySelectorAll("path.a").forEach(p => p.classList.toggle("hl", p.dataset.a === String(a))); list && list.querySelectorAll("li[data-a]").forEach(l => l.classList.toggle("on", l.dataset.a === String(a)));
    cap.textContent = a ? S.AREAS[a] + ": " + pctTxt(H.area[a] || 0, H.n) + " of plans rezoned it" : "Tap a neighborhood"; };
  svg.querySelectorAll("path.a").forEach(p => { p.addEventListener("mouseenter", () => show(p.dataset.a)); p.addEventListener("click", () => show(p.dataset.a)); });
  svg.addEventListener("mouseleave", () => show(0));
  list && list.querySelectorAll("li[data-a]").forEach(l => { l.addEventListener("mouseenter", () => show(l.dataset.a)); l.addEventListener("focus", () => show(l.dataset.a)); l.addEventListener("click", () => show(l.dataset.a)); });
}

/* ---------- transit: shared plans ---------- */
function transit(){
  const T = D.transit || [], n = T.length;
  if (n < MIN) return "";
  const named = {}, modes = {}, metra = {}, clean = {}; let fresh = 0, lines = 0;
  const MN = {s:"Subway lines", e:"Elevated lines", st:"Streetcar lines", b:"Bus rapid transit lines", i:"New stations on L lines", l:"Bus lanes"};
  for (const [code] of T){
    const t = S.tparse(code), seenN = new Set(t.named), seenM = new Set(t.metra), seenC = new Set(t.clean);
    seenN.forEach(x => named[x] = (named[x] || 0) + 1); seenM.forEach(x => metra[x] = (metra[x] || 0) + 1); seenC.forEach(x => clean[x] = (clean[x] || 0) + 1);
    if (t.fresh) fresh++; if (t.allEl) clean["Electric Metra"] = (clean["Electric Metra"] || 0) + 1;
    for (const kk in t.n) modes[kk] = (modes[kk] || 0) + 1;   // lines people drew (not one of the site's proposals)
  }
  const sort = o => Object.entries(o).sort((a, b) => b[1] - a[1]);
  const N = sort(named), M = sort(metra), C = sort(clean), Mo = sort(modes);
  // every shared line on one map
  const [x0, y0, x1, y1] = G.b, k = Math.cos((y0 + y1) / 2 * Math.PI / 180), sc = 1000 / (y1 - y0), X = lon => (lon - x0) * k * sc, Y = lat => (y1 - lat) * sc;
  let m = '<svg viewBox="-10 -10 ' + (G.w + 20) + ' 1020" role="img" aria-label="Map of every line in the shared transit plans">';
  for (const a in G.areas) m += '<path d="' + G.areas[a] + '" fill="#e7ebef" stroke="#fff" stroke-width="3"/>';
  for (const [x, y] of G.L) m += '<circle cx="' + x + '" cy="' + y + '" r="4" fill="#aab2ba"/>';
  const op = Math.max(0.12, Math.min(0.7, 3 / Math.sqrt(n)));
  for (const [, st] of T) for (const L of (st && st.shape) || []){ let d = ""; for (let i = 1; i + 1 < L.length; i += 2){ d += (i === 1 ? "M" : "L") + X(L[i]).toFixed(0) + " " + Y(L[i + 1]).toFixed(0); lines++; }
    if (d) m += '<path d="' + d + '" fill="none" stroke="' + S.TCOL[L[0]] + '" stroke-opacity="' + op.toFixed(2) + '" stroke-width="12" stroke-linecap="round" stroke-linejoin="round"/>'; }
  m += '</svg>';
  let h = '<p class="basis">Based on <b>' + fmt(n) + '</b> shared transit plans.</p>';
  h += tops([[N[0] ? N[0][0] : "–", N[0] ? "added most (" + pctTxt(N[0][1], n) + " of plans)" : "no proposal added yet"], [pctTxt(T.filter(([c]) => S.tparse(c).metra.length).length, n), "upgraded at least one Metra line"], [pctTxt(T.filter(([c]) => S.tparse(c).clean.length).length, n), "made the fleet cleaner"]]);
  h += MORE + '<div class="grid"><section class="card"><h2>Every line people shared</h2><p class="sub">Where lines overlap the color gets stronger, so the darkest routes are the ones people drew or added most.</p><div class="mapw">' + m
    + '<div class="lg"><span><i style="background:' + S.TCOL[0] + '"></i>Rail</span><span><i style="background:' + S.TCOL[2] + '"></i>Streetcar</span><span><i style="background:' + S.TCOL[3] + '"></i>Bus rapid transit</span><span><i style="background:' + S.TCOL[4] + '"></i>Metra</span><span><i style="background:' + S.TCOL[5] + '"></i>Bus lane</span><span><i style="background:#aab2ba;border-radius:50%"></i>L stations today</span></div></div></section>';
  h += '<section class="card"><h2>Proposals added most</h2><p class="sub">Share of plans that switched each one on.</p><ul class="bars">' + (N.length ? N.slice(0, 12).map(([t, c]) => bar(t, c, n)).join("") : "<li>None yet.</li>") + '</ul>'
    + (Mo.length ? '<h3>Lines people drew themselves</h3><ul class="bars">' + Mo.map(([kk, c]) => bar(MN[kk], c, n)).join("") + '</ul>' : "") + '</section>';
  h += '<section class="card"><h2>Metra upgrades</h2><p class="sub">Share of plans with each one.</p><ul class="bars">' + (M.length ? M.map(([t, c]) => bar(t.replace(/ (all-day|faster) trains$/, ""), c, n)).join("") : "<li>None yet.</li>") + '</ul></section>';
  h += '<section class="card"><h2>Cleaner transit</h2><p class="sub">Share of plans with each switch on.</p><ul class="bars">' + ["Electric buses", "Electric Metra", "Clean power grid"].map(t => bar(t, clean[t] || 0, n)).join("") + '</ul>'
    + (fresh ? '<p class="note">' + pctTxt(fresh, n) + ' of plans started from scratch, redrawing the network.</p>' : "") + '</section></div></details>';
  return h;
}

/* ---------- budget: shared plans ---------- */
function budget(){
  const all = D.budget || [], b28 = all.filter(([c]) => /^b3/.test(c)), yr = b28.length >= MIN ? 2028 : 2027, B = yr === 2028 ? b28 : all.filter(([c]) => /^b2/.test(c)), n = B.length, LV = yr === 2028 ? LVS[0] : LVS[1];   // the tool moved to the 2028 budget; 2027 plans show until three 2028 ones are shared
  if (n < MIN) return "";
  if (!LV) return "";
  const Ls = LV.levers, ch = Ls.map(() => ({n: 0, v: {}})), dep = {};
  for (const [code] of B){
    const m = code.match(/^b[23]\.([-\d.]+)~([-\d:,]*)$/); if (!m) continue;
    const v = m[1].split(".");
    Ls.forEach((l, i) => { const raw = v[i]; if (raw === undefined) return;
      let val = l.type === "income" ? (raw.slice(1).split("").some(d => d !== "0") ? 1 : 0) : +raw;
      if (!isFinite(val) || val === (l.type === "income" ? 0 : l.start)) return;
      ch[i].n++; ch[i].v[val] = (ch[i].v[val] || 0) + 1; });
    for (const kv of m[2].split(",").filter(Boolean)){ const [id, p] = kv.split(":"); const q = +p; if (!q) continue; const o = dep[id] || (dep[id] = {cut: 0, add: 0}); q < 0 ? o.cut++ : o.add++; }
  }
  const choiceTxt = (l, c) => { const best = Object.entries(c.v).sort((a, b) => b[1] - a[1])[0]; if (!best) return "";
    const val = +best[0], share = " (" + pctTxt(best[1], c.n) + " of those)";
    if (l.type === "opts") return "Most picked: " + l.opts[val] + share;
    if (l.type === "range") return "Most picked: " + (val > 0 ? "+" : "−") + "$" + Math.abs(val) + " million" + share;
    if (l.type === "income") return "Some city income tax";
    return ""; };
  const rows = Ls.map((l, i) => [l, ch[i]]).filter(([l, c]) => c.n && !l.gone).sort((a, b) => b[1].n - a[1].n);
  const GRP = {tax:"Taxes", dept:"Savings", one:"One-time", else:"Ideas", state:"Ask Springfield", add:"Spending"};
  const st = B.map(([, s]) => s || {}), bal = st.filter(s => s.left != null && s.left <= 0.05).length, spr = st.filter(s => (s.state || 0) > 0.05).length, oneT = st.filter(s => (s.one || 0) > 0.05).length;
  const ptax = Ls.findIndex(l => l.id === "ptax");
  let h = '<p class="basis">Based on <b>' + fmt(n) + '</b> shared budget plans.</p>';
  h += tops([[pctTxt(bal, n), "close the whole " + yr + " gap"], [pctTxt(oneT, n), "use some one-time money"], [pctTxt(spr, n), "count on Springfield or the voters"]]);
  h += MORE + '<div class="grid"><section class="card"><h2>Options people changed most</h2><p class="sub">Share of plans that moved each option away from today.</p><ul class="bars">' + (rows.length ? rows.slice(0, 16).map(([l, c]) => bar(l.t, c.n, n, {small: [GRP[l.g], choiceTxt(l, c)].filter(Boolean).join(" · ")})).join("") : "<li>No changes yet.</li>") + '</ul></section>';
  const D2 = Object.entries(dep).map(([id, o]) => [id, o, o.cut + o.add]).sort((a, b) => b[2] - a[2]), dm = D2.length ? Math.max(...D2.map(([, o]) => Math.max(o.cut, o.add))) : 1;
  const nm = id => { const t = (LV.depts && LV.depts[id]) || "Department " + id; return t[0].toUpperCase() + t.slice(1); };
  h += '<section class="card"><h2>Departments people funded up or down</h2><p class="sub">How many plans cut or raised each department’s budget.</p>' + (D2.length
    ? '<ul class="dbars"><li class="hd"><span></span><span>Cut</span><span>Raised</span></li>' + D2.slice(0, 14).map(([id, o]) => '<li><span>' + esc(nm(id)) + '<span class="n">' + (o.cut ? o.cut + " cut" : "") + (o.cut && o.add ? ", " : "") + (o.add ? o.add + " raised" : "") + '</span></span><span class="l" aria-hidden="true"><i style="width:' + (o.cut / dm * 100).toFixed(1) + '%"></i></span><span class="r" aria-hidden="true"><i style="width:' + (o.add / dm * 100).toFixed(1) + '%"></i></span></li>').join("") + '</ul>'
    : '<p class="note">No plan has changed a department yet.</p>');
  if (ptax >= 0 && ch[ptax].n){ const up = Object.entries(ch[ptax].v).filter(([v]) => +v > 0).reduce((s, [, c]) => s + c, 0); h += '<p class="note">Property tax: ' + pctTxt(up, n) + ' of plans raised the levy and ' + pctTxt(ch[ptax].n - up, n) + ' cut it.</p>'; }
  h += '</section></div></details>';
  return h;
}

/* ---------- pensions: shared plans ---------- */
function pensions(){
  const P = D.pensions || [], n = P.length;
  if (n < MIN) return "";
  const cnt = (f, k) => { const o = new Array(k).fill(0); for (const [code] of P){ const p = S.pparse(code); if (p) o[f(p)]++; } return o; };
  const opt = (title, arr, labels, cols) => { const tot = arr.reduce((s, v) => s + v, 0) || 1, lg = []; let b = ""; arr.forEach((v, i) => { if (v){ b += '<i style="width:' + (v / tot * 100).toFixed(2) + '%;background:' + cols[i] + '"></i>'; lg.push(labels[i] + " " + pctTxt(v, tot)); } });
    return '<div class="row"><b>' + title + '</b><div class="bar" role="img" aria-label="' + title + ': ' + lg.join(", ") + '">' + b + '</div><p>' + lg.map(x => { const i = x.lastIndexOf(" "); return '<span><span>' + esc(x.slice(0, i)) + '</span> ' + esc(x.slice(i + 1)) + '</span>'; }).join(" · ") + '</p></div>'; };
  const C3 = ["#dfe3e8", "#2b5da0", "#c8354a"], C4 = ["#dfe3e8", "#a9c3e6", "#2b5da0", "#1d4580"];
  const pay = cnt(p => p.pay, 3), by = cnt(p => p.by, 4), bond = cnt(p => p.bond, 3), pool = cnt(p => p.pool, 3), ret = cnt(p => p.ret, 4), extra = cnt(p => p.extra > 0 ? 1 : 0, 2);
  const y = P.map(([, s]) => s && s.y90).filter(Boolean).sort((a, b) => a - b), med = y.length ? y[Math.floor(y.length / 2)] : null, broke = P.filter(([, s]) => s && s.broke).length;
  let h = '<p class="basis">Based on <b>' + fmt(n) + '</b> shared pension plans.</p>';
  h += tops([[med ? String(med) : "–", "middle year plans reach 90% funded (state law: 2058)"], [pctTxt(pay[1] + pay[2], n), "changed the payment schedule"], [pctTxt(bond[1] + bond[2], n), "borrowed with a pension bond"]]);
  h += MORE + '<div class="grid"><section class="card full"><h2>What people chose</h2><p class="sub">Share of shared plans picking each option.</p><div class="stk">'
    + opt("How much the city pays", pay, ["State law", "Pay it off fully", "Freeze at 2026"], C3)
    + opt("Reach 90% funded by", by, ["The law’s dates", "2050", "2045", "2040"], C4)
    + opt("Extra money every year", extra, ["None", "Some"], ["#dfe3e8", "#2b5da0"])
    + opt("Pension bond", bond, ["No", "$5B", "$10B"], ["#dfe3e8", "#a9c3e6", "#2b5da0"])
    + opt("Pool the funds’ investments", pool, ["No", "+0.25% a year", "+0.5% a year"], ["#dfe3e8", "#a9c3e6", "#2b5da0"])
    + opt("What the investments earn", ret, ["4%", "5.5%", "The funds’ own assumption", "8%"], ["#c8354a", "#e8b7bf", "#dfe3e8", "#2b5da0"])
    + '</div>' + (broke ? '<p class="note">' + pctTxt(broke, n) + ' of plans had a fund run out of money.</p>' : "") + '</section></div></details>';
  return h;
}

/* draw(simulator): fills #picked, or hides it while there are too few plans to say anything */
window.SCPicked = {async draw(k){
  kind = k; const host = $("picked");
  got = got || Promise.all([fetch("/api/community").then(r => r.ok ? r.json() : null).catch(() => null), S.geo(), Promise.all(["levers", "levers-2027"].map(f => fetch("/budget/data/" + f + ".json").then(r => r.json()).catch(() => null)))]);
  [D, G, LVS] = await got; if (kind !== k) return;
  let h = ""; try { h = D ? ({housing, transit, budget, pensions})[k]() : ""; } catch (e) { console.error(e); }
  host.hidden = !h; host.innerHTML = h ? '<h2>Most common choices</h2>' + h : ""; if (h && k === "housing") wireHousing();
}};
})();
