/* A campaign's plan, drawn from its finished sheet (Dec. 29, 2026). The same drawing is used in three places, so what a campaign reviews is what the public sees:
   the last step of the campaigns' form (form.js), the owner's "See it" view, and that person's page, /mayor/<key>/.
   SCPlan.draw(box, sheet, {ts, all}) ; everything in a sheet is someone else's words, so it is always escaped, and a link must start with http.
   Amounts, homes and trips in a sheet are ours, frozen on the day it was published. Nothing is scored, and nothing is left out: long texts fold, they aren't cut. */
"use strict";
window.SCPlan = (() => {
  const E = s => String(s == null ? "" : s).replace(/[&<>"]/g, c => ({"&":"&amp;", "<":"&lt;", ">":"&gt;", '"':"&quot;"}[c])), n0 = v => Math.round(v).toLocaleString("en-US");
  const mil = v => { const a = Math.abs(v); return a >= 1000 ? `$${(a / 1000).toFixed(a >= 1e4 ? 1 : 2).replace(/\.?0+$/, "")} billion` : `$${a >= 100 ? Math.round(a) : a.toFixed(1).replace(/\.0$/, "")} million`; },
    sm = v => mil(v).replace(" billion", "B").replace(" million", "M").replace("$0M", "$0"), col = c => /^#[0-9a-f]{3,8}$/i.test(c) ? c : "#c3cbd4", big = v => mil(v / 1e6);
  /* ---- what they wrote: paragraphs, lists and links as typed ---- */
  const LINK = /https?:\/\/[^\s<>"]+[^\s<>".,;:!?)\]’']/g;
  const inline = s => { let o = "", i = 0; for (const m of s.matchAll(LINK)){ let h = ""; try { h = new URL(m[0]).href; } catch (e){} o += E(s.slice(i, m.index)) + (h ? `<a href="${E(h)}" target="_blank" rel="nofollow noopener">${E(m[0].replace(/^https?:\/\/(www\.)?/, "").replace(/\/$/, ""))}</a>` : E(m[0])); i = m.index + m[0].length; } return o + E(s.slice(i)); };
  function blocks(s){ const B = []; let L = null; for (const x of String(s || "").trim().split(/\n/)){ const t = x.trim(), m = t.match(/^(?:[-*•–]|\d{1,2}[.)])\s+(.*)$/), num = /^\d/.test(t); if (m){ if (!L || L.num !== num){ L = {num, a:[]}; B.push(L); } L.a.push(m[1]); } else { L = null; if (t) B.push(t); } }
    return B.map(b => typeof b === "string" ? [b.length, `<p>${inline(b)}</p>`] : [b.a.join("").length, `<${b.num ? "ol" : "ul"}>${b.a.map(x => `<li>${inline(x)}</li>`).join("")}</${b.num ? "ol" : "ul"}>`]); }
  let uid = 0;
  function words(s, max = 900){               // show the start of a long text; one tap shows the rest
    const B = blocks(s), all = B.reduce((t, b) => t + b[0], 0); if (!B.length) return ""; if (all <= max * 1.35) return `<div class="cp-w" translate="no">${B.map(b => b[1]).join("")}</div>`;
    let i = 0, t = 0; while (i < B.length - 1 && (i === 0 || t + B[i][0] <= max)) t += B[i++][0]; if (i === 0 || i >= B.length) return `<div class="cp-w" translate="no">${B.map(b => b[1]).join("")}</div>`;
    const id = "cpw" + ++uid; return `<div class="cp-w" translate="no">${B.slice(0, i).map(b => b[1]).join("")}<div class="cp-rest" id="${id}" hidden>${B.slice(i).map(b => b[1]).join("")}</div></div><button type="button" class="cp-tx" data-more="${id}" aria-expanded="false" aria-controls="${id}">Read the rest</button>`; }
  /* ---- our facts about an idea ---- */
  function facts(f){ if (!f) return ""; const o = [], h = f.homes, c = f.cost;
    if (f.lv){ const [l, n, a] = f.lv; o.push(E(l)); if (a != null) o.push(a ? `About ${n0(n)} homes by 2041, ${n0(a)} of them affordable` : `About ${n0(n)} homes by 2041, none of them required to be affordable`); else if (n != null) o.push(`About ${n0(n)} homes by 2041`); }
    if (h != null) o.push(f.more ? `About ${n0(h)} more homes by 2041 if six-story buildings are allowed near the L` : h < 0 ? `About ${n0(-h)} fewer homes by 2041` : `About ${n0(h)} homes by 2041`);
    if (f.trips != null) o.push(`About ${n0(f.trips)} new transit trips a weekday`);
    if (c && c.length) o.push((c.length > 1 ? `${big(c[0])} to ${big(c[1])}` : big(c[0])) + (f.each ? " for each line" : ""));
    return o.length ? `<small class="cp-f">${o.map(x => `<span>${x}</span>`).join("")}</small>` : ""; }
  const MARK = {y:'<path d="m3.5 8.4 3 3 6-6.6"/>', n:'<path d="m4.4 4.4 7.2 7.2m0-7.2-7.2 7.2"/>', d:'<path d="M3.4 8.9c1.5-2.2 3-2.2 4.6-.9s3.1 1.3 4.6-.9"/>'}, mark = p => `<svg class="cp-m ${p}" viewBox="0 0 16 16" aria-hidden="true">${MARK[p] || ""}</svg>`;
  const sec = (h, b, sub = "") => b ? `<section class="cp-s"><h4>${h}</h4>${sub ? `<p class="cp-n">${sub}</p>` : ""}${b}</section>` : "", ul = L => L.length ? `<ul class="cp-l">${L.join("")}</ul>` : "";
  const say = s => s ? `<div class="cp-say">${words(s, 1100)}</div>` : "", source = s => { if (!s) return ""; const h = inline(s); return `<p class="cp-n"><span>Source:</span> <span translate="no">${h}</span></p>`; };
  /* ---- the three parts ---- */
  const verdict = v => v > .05 ? `${mil(v)} short` : v < -.05 ? `Balanced, with ${mil(-v)} extra` : "Balanced";
  const chip = (c, once) => `<i class="cp-c${once ? " one" : ""}" style="--c:${col(c)}" aria-hidden="true"></i>`;
  function budget(b){
    const row = x => `<li><div class="cp-r">${chip(x.c, x.once)}<div><b>${E(x.t)}</b>${x.d ? ` <span class="cp-d">${E(x.d)}</span>` : ""}${x.w ? `<small><span>${E(x.w)}</span>${x.once ? "<span>One-time</span>" : ""}</small>` : ""}</div><em>${x.cost ? "−" : ""}${mil(x.v)}</em></div>${x.n ? words(x.n, 600) : ""}</li>`;
    const long = L => { if (L.length < 11) return ul(L.map(row)); const top = L.filter((x, i) => i < 8 || x.n), rest = L.filter(x => !top.includes(x)); return ul(top.map(row)) + (rest.length ? `<details class="cp-more"><summary>${rest.length} smaller ones, ${mil(rest.reduce((t, x) => t + x.v, 0))} in all</summary>${ul(rest.map(row))}</details>` : ""); };
    return `<p class="cp-q">How the campaign would close the city’s ${mil(b.gap)} gap for ${+b.yr}</p><div class="cp-br" role="img" aria-label="${b.left > .05 ? `A bridge standing open: ${Math.round(100 * (b.rec + b.one) / Math.max(1, b.need))}% of the gap is closed` : "A closed bridge: the plan balances"}"></div>
      <p class="cp-v">${verdict(b.left)}</p>${b.own$ ? `<p class="cp-n">With the campaign’s own ideas: ${verdict(b.left2).replace("Balanced", "balanced")}</p>` : ""}${b.state > .05 ? `<p class="cp-n">${mil(b.state)} of it needs a yes from Springfield or the voters.</p>` : ""}
      <div class="cp-st"><div><b>${sm(b.rec)}</b><span>lasting</span></div><div><b>${sm(b.one)}</b><span>one-time</span></div><div><b>${sm(b.cost)}</b><span>new costs</span></div></div>${say(b.say)}
      <div class="cp-2">${sec("Raises or saves money", long(b.up))}${sec("Costs money", long(b.dn.map(x => ({...x, cost:1}))))}</div>
      ${sec("The campaign’s own ideas", ul(b.own.map(o => `<li><div class="cp-r">${chip("#c3cbd4")}<div translate="no"><b>${E(o.t)}</b></div><em>${o.v ? (o.cost ? "−" : "") + mil(o.v) : "No amount given"}</em></div>${words(o.how, 600)}${source(o.src)}</li>`)), "The campaign’s estimates. We haven’t checked them.")}
      ${sec("Left out on purpose", ul(b.out.map(o => `<li><div class="cp-r">${mark("n")}<div><b>${E(o.t)}</b></div></div>${words(o.n, 600)}</li>`)))}`; }
  const TOOL = {t:["/transit/", "transit", "Transit"], h:["/housing/", "housing", "Housing"]};
  function part(q, k){
    const row = x => `<li><div class="cp-r">${x.p ? mark(x.p) : '<i class="cp-c" style="--c:#c3cbd4" aria-hidden="true"></i>'}<div><b>${E(x.t)}</b>${facts(x.f)}</div></div>${x.n ? words(x.n, 600) : ""}</li>`, of = p => q.a.filter(x => (x.p || "") === p).map(row), m = q.map, s = m && m.stats || {};
    const nums = !m ? "" : k === "t" ? [s.riders != null && [n0(s.riders), "new transit trips a weekday"], s.cap != null && [big(s.cap), "to build"]] : [s.homes != null && [n0(s.homes), "more homes by 2041"], s.aff > 0 && [n0(s.aff), "of them affordable"]];
    return say(q.say) + (m ? `<div class="cp-map"><div class="cp-art" data-art="${k}"></div><div><h4>${k === "t" ? "Their transit map" : "Their housing map"}</h4>${nums.filter(Boolean).map(x => `<p class="cp-num"><b>${x[0]}</b><span>${x[1]}</span></p>`).join("")}<a class="sc-btn" href="${TOOL[k][0]}#${k === "t" ? "p=" : ""}${encodeURI(m.code)}">Open it in the ${TOOL[k][1]} tool</a></div></div>` : "") +
      `<div class="cp-2">${sec("Would do", ul(of("y")))}${(x => x ? `<div>${x}</div>` : "")(sec("Wouldn’t do", ul(of("n"))) + sec("It depends", ul(of("d"))) + sec("Comments", ul(of(""))))}</div>` +
      sec("The campaign’s own ideas", ul(q.own.map(o => `<li><div class="cp-r"><i class="cp-c" style="--c:#c3cbd4" aria-hidden="true"></i><div translate="no"><b>${E(o.t)}</b></div></div>${words(o.how, 600)}${o.amt ? `<p class="cp-n"><span>Cost:</span> <span translate="no">${inline(o.amt)}</span></p>` : ""}${source(o.src)}</li>`)), "In the campaign’s words. We haven’t checked them."); }
  /* ---- pieces drawn with other pages' code, loaded only when a plan has them ---- */
  const got = {}, load = (src, ok) => ok() ? Promise.resolve() : got[src] = got[src] || new Promise((y, n) => { const s = document.createElement("script"); s.src = src; s.onload = y; s.onerror = n; document.head.append(s); });
  function bridge(box, b){ const el = box.querySelector(".cp-br"); if (el && el.clientWidth) load("/budget/bridge.js", () => window.Bridge).then(() => Bridge.draw(el, {need:b.left <= .05 ? Math.min(b.need, b.rec + b.one) : b.need, last:b.last.map(x => [+x[0], col(x[1])]), once:b.once.map(x => [+x[0], col(x[1])]), mini:true})).catch(() => {}); }
  function maps(box, S){ box.querySelectorAll("[data-art]").forEach(el => { if (el.firstChild) return; const k = el.dataset.art, m = S[k].map; load("/shape/plans.js", () => window.SCPlans).then(() => SCPlans.geo()).then(G => { el.innerHTML = k === "t" ? SCPlans.SIMS.transit.art({code:m.code, stats:m.stats}, G, true) : SCPlans.map(SCPlans.decode(m.code), G, "big"); }).catch(() => {}); }); }
  const TABS = [["b", "Budget"], ["t", "Transit"], ["h", "Housing"]];
  function draw(box, S, o = {}){
    const T = TABS.filter(([k]) => S[k]), html = {b:budget, t:q => part(q, "t"), h:q => part(q, "h")}, id = "cp" + ++uid;
    box.classList.add("cpl"); box.innerHTML = (S.intro ? `<div class="cp-in">${words(S.intro, 1400)}</div>` : "") + (T.length > 1 ? `<div class="sc-seg cp-tabs" role="group" aria-label="Parts of the plan">${T.map(([k, t]) => `<button type="button" aria-controls="${id}-${k}" data-k="${k}">${t}</button>`).join("")}</div>` : "") +
      T.map(([k, t]) => `<div class="cp-p" id="${id}-${k}" data-p="${k}"><h3 class="cp-h">${t}</h3>${html[k](S[k])}</div>`).join("") + `<p class="cp-ft">Dollar amounts, homes and trips are Shape Chicago’s estimates. The words are the campaign’s, as they wrote them.</p>`;
    const B = [...box.querySelectorAll(".cp-tabs button")], show = k => { box.dataset.on = k; B.forEach(b => b.setAttribute("aria-pressed", b.dataset.k === k)); box.querySelectorAll(".cp-p").forEach(p => p.hidden = p.dataset.p !== k); if (k === "b") bridge(box, S.b); maps(box, S); };
    B.forEach(b => b.onclick = () => show(b.dataset.k));
    box.onclick = e => { const b = e.target.closest("[data-more]"); if (!b) return; const r = document.getElementById(b.dataset.more), on = r.hidden; r.hidden = !on; b.setAttribute("aria-expanded", on); b.textContent = on ? "Show less" : "Read the rest"; if (window.scWalk) scWalk(b); };
    if (T.length) show(T.some(([k]) => k === o.tab) ? o.tab : T[0][0]);
    if (!box.dataset.rs){ box.dataset.rs = 1; let w = innerWidth; addEventListener("resize", () => { if (innerWidth === w) return; w = innerWidth; if (box._s && box._s.b && box.dataset.on === "b") bridge(box, box._s.b); }); } box._s = S;
    return {open(){ box.querySelectorAll(".cp-p,.cp-rest").forEach(x => x.hidden = false); box.querySelectorAll(".cp-tx").forEach(x => x.hidden = true); box.querySelectorAll("details").forEach(d => d.open = true); if (S.b) bridge(box, S.b); maps(box, S); }};
  }
  return {draw, facts, verdict, mil, E, inline};
})();
