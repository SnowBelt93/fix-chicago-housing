/* The form each campaign for mayor fills in (Dec. 29, 2026): what they'd do on the budget, transit and housing. It becomes the top of their page, /mayor/<key>/.
   /campaign/#<private link> opens it (that page sends people here: /budget/?campaign#<link>, because the budget part is the budget tool itself, with the same
   options and numbers everyone gets). Transit and housing are plain lists, campaign/items.json; a map can come from either simulator (campaign/map.js).
   Everything is optional and nothing has a word limit (owner, Dec. 29). The draft saves itself through /api/camp (worker/index.js), never into the address bar;
   two people can work on one link at once, and their changes are put together. ?campaign&view#<link> is the owner's view of what was sent, where he publishes it.
   Loaded by budget/index.html after its own script, so st, dpct, L, totals(), moves(), costs(), update() and the rest are the tool's. */
"use strict";
{
const YR = 2027, FIRST = 8, GAPT = `$${GAP} million`, MAIL = "hello@shapechicago.city";       // YR: change it when the tool moves to another year (old choices are cleared, words stay)
const TOK = (location.hash.match(/^#([0-9a-f]{24})$/) || [])[1] || "", VIEW = /[?&]view\b/.test(location.search), KEEP = "sc-camp-" + TOK.slice(0, 8);
const E = SCPlan.E, num = s => { const v = parseFloat(String(s || "").replace(/[$,\s]|million|m$/gi, "")); return isFinite(v) && v > 0 && v <= 20000 ? v : 0; };
const at = t => (window.scFmt ? scFmt.dateTime(t) : new Date(t).toLocaleString("en-US")).replace(/\.$/, "");
const part0 = () => ({say:"", a:{}, own:[], map:null}), blank = () => ({intro:"", say:"", notes:{}, out:[], own:[], t:part0(), h:part0(), priv:""});
let P = blank(), C = {rev:0}, view = "start", ready = false, last = "", base = null, busy = false, again = false, timer = 0, IT = null;
housingLink = () => null;                       // "my housing plan" reads this browser's own housing plan, so it can't be part of a shared draft
const NAV = [["start", "Start"], ["budget", "Budget"], ["transit", "Transit"], ["housing", "Housing"], ["send", "Send"]], PART = {t:"transit", h:"housing"}, KEY = {transit:"t", housing:"h"};

/* ---------- the page around the tool ---------- */
const main = document.querySelector("main"); main.querySelector("h1.sc-vh").remove();
const seg = on => `<div class="sc-seg cseg" role="group" aria-label="Budget">${[["budget", "Choose options"], ["why", "Add comments"]].map(([v, t]) => `<button type="button" data-v="${v}" aria-pressed="${v === on}">${t}</button>`).join("")}</div>`;
const box = (v, id, h, sub, body, side) => `<section class="cx cform" data-v="${v}" aria-labelledby="${id}"><div class="chd"><h2 class="chead" id="${id}" tabindex="-1">${h}</h2>${v === "why" ? seg("why") : ""}</div>${sub ? `<p class="csub">${sub}</p>` : ""}${body}</section><div class="side cx" data-v="${v}">${side}</div>`;
main.insertAdjacentHTML("beforebegin", `<div class="ctop" role="region" aria-label="About this page"><div class="sc-pghead"><div><p class="sc-trail" id="cWho"></p><h1>Your plan for Chicago</h1>
  <p class="sc-lede">Tell voters what you’d do on the budget, transit and housing. It goes on your page here exactly as you write it. Only people with this link can see your draft.</p></div><img class="sc-pgart" src="/shape/art/mayor.webp" alt="" width="340" height="190"></div></div>
<div class="cbar" role="region" aria-label="Progress"><nav aria-label="Parts of your plan"><ol>${NAV.map(([v, t]) => `<li><button type="button" data-s="${v}">${t}</button></li>`).join("")}</ol></nav>
  <p class="cgap"><b id="cGap"></b> <span id="cGapL"></span></p><p class="csave" id="cSave"></p></div>
<div role="region" aria-label="Messages"><div class="cwarn" id="cWarn" role="alert" hidden></div><p class="sc-vh" id="cLive" aria-live="polite"></p></div>`);
const opt = main.querySelector(".opt"), h1 = opt.querySelector("h2"); h1.className = "chead"; h1.tabIndex = -1; h1.id = "h-budget"; h1.textContent = "Close the budget gap";
{ const w = document.createElement("div"); w.className = "chd"; h1.before(w); w.append(h1); w.insertAdjacentHTML("beforeend", seg("budget")); w.insertAdjacentHTML("afterend", `<p class="csub">The city is ${GAPT} short for ${YR}. Pick what you’d do. You can send a plan that doesn’t close the whole gap.</p><div id="cFrom"></div><p class="cundo" id="cUndo" role="status" hidden></p>`); }
$("cFrom").append(document.querySelector("#bar .from")); $("finish").textContent = "Next: add comments"; $("finish").onclick = () => show("why");
main.insertAdjacentHTML("beforeend",
  box("start", "h-start", "Start with a few words", "", `<div class="card" id="cIntro"></div><div class="cgo3" id="cGo3"></div>`, `<aside class="card cside" aria-label="How this works"><h3>How this works</h3><ul class="chow">
    <li><b>Everything is optional.</b> Fill in one part or all three, and write as much as you like.</li>
    <li><b>We publish your words as you wrote them.</b> We don’t score or rank anyone, and all 14 campaigns get the same form.</li>
    <li><b>It saves as you go.</b> Several people on your team can work on it at once with this link.</li>
    <li><b>The numbers are ours.</b> The (i) beside each idea has its source. If one looks wrong, tell us before you send.</li>
    <li><b>You don’t have to use this form.</b> Email your plan to <a href="mailto:${MAIL}">${MAIL}</a> in any format and we’ll publish it the same way.</li></ul><p class="ch" id="cPg"></p></aside>`) +
  box("why", "h-why", "Explain your budget", "", `<div class="card" id="cSay"></div><div class="card" id="cPicks"></div><div class="card" id="cOut"></div><div class="card" id="own-b"></div>`, `<aside class="card cside" id="cSum" aria-label="Your budget so far"></aside>`) +
  Object.entries(PART).map(([k, v]) => box(v, "h-" + v, k === "t" ? "Your transit plan" : "Your housing plan", "For each idea, say whether you’d do it. Skip any you like.", `<div class="card" id="say-${k}"></div><div id="its-${k}"></div><div class="card" id="own-${k}"></div><div class="card" id="map-${k}"></div>`, `<aside class="card cside" id="sum-${k}" aria-label="Your ${v} plan so far"></aside>`)).join("") +
  box("send", "h-send", "Review it", "This is what your page will show.", `<article class="card csheet"><h3 class="cname" id="cName" translate="no"></h3><div id="cSheet"></div></article>`, `<aside class="card cside" id="cSend" aria-label="Send your plan"></aside>`));

/* ---------- the budget part ---------- */
const lev = k => L.find(l => l.id === k.slice(2)), key = k => k.replace(":", "-");
const nameOf = k => k === "l:inc" ? "City income tax" : k[0] === "d" ? short((deptById(k.slice(2)) || {name:"Department"}).name) : (lev(k) || {t:"Option"}).t;
function detail(k){
  if (k[0] === "d"){ const p = dpct[k.slice(2)] || 0; return p ? `${Math.abs(p)}% ${p < 0 ? "less" : "more"} money` : ""; }
  const l = lev(k); if (!l) return "";
  if (l.type === "income") return SLICES.map(([t], i) => RATES[st.inc[i]] ? `${RATES[st.inc[i]]}% on ${t[0].toLowerCase() + t.slice(1)}` : "").filter(Boolean).join(", ");
  return l.type === "opts" ? l.opts[st[l.id]][0] : "";
}
function picks(){ const G = new Map();
  for (const [R, cost] of [[moves(), 0], [costs(), 1]]) for (const r of R){ const k = r[4]; if (G.has(k)) G.get(k).v += r[1]; else G.set(k, {k, t:nameOf(k), d:detail(k), v:r[1], who:r[2], kind:r[3], cost}); }
  return [...G.values()].sort((a, b) => a.cost - b.cost || b.v - a.v); }
const outs = X => { const on = new Set(X.map(x => x.k)); return P.out.filter(k => !on.has(k)); };
function sums(){ const T = totals(), raw = T.need - T.rec - T.one, own = P.own.reduce((t, o) => t + num(o.amt) * (o.dir === "cost" ? -1 : 1), 0), r2 = raw - own; return {T, left:T.left, own, left2:Math.abs(r2) <= ROUND ? 0 : r2}; }
const {verdict} = SCPlan, color = x => x.cost ? "#b3001e" : (WHO[x.who] || WHO.unk)[1], chip = x => `<i class="pk${x.kind === "one" ? " one" : ""}" style="--c:${color(x)}" aria-hidden="true"></i>`;
function bridge(el){ if (!el || !el.clientWidth) return; const T = totals(), {last, once} = laid(); Bridge.draw(el, {need:T.left <= .05 ? Math.min(T.need, T.rec + T.one) : T.need, last, once, mini:true}); }
addEventListener("resize", () => bridge($("cSum").querySelector(".cbr")));

/* ---------- fields: one listener saves whatever is typed, wherever it is ---------- */
const area = (f, id, label, v, rows = 3, hint = "") => `<label class="cl" for="${id}">${label}</label>${hint ? `<p class="ch" id="${id}-h">${hint}</p>` : ""}<textarea id="${id}" data-f="${f}" rows="${rows}" maxlength="60000" translate="no"${hint ? ` aria-describedby="${id}-h"` : ""}>${E(v)}</textarea>`;
const line = (f, id, label, v, more = "") => `<label class="cl" for="${id}">${label}</label><input type="text" id="${id}" data-f="${f}" value="${E(v)}" translate="no" ${more}>`;
const GROW = !(window.CSS && CSS.supports("field-sizing", "content")), grow = e => { if (GROW && e.tagName === "TEXTAREA"){ e.style.height = "auto"; e.style.height = Math.min(e.scrollHeight + 4, innerHeight * .7) + "px"; } }, growAll = () => GROW && main.querySelectorAll("textarea").forEach(e => e.offsetParent && grow(e));
let liveT = 0; const live = s => { clearTimeout(liveT); liveT = setTimeout(() => { $("cLive").textContent = ""; $("cLive").textContent = s; }, 500); };
const owns = k => k === "b" ? P.own : P[k].own, item = (k, id) => P[k].a[id] = P[k].a[id] || {};
document.addEventListener("input", e => { const f = e.target.dataset && e.target.dataset.f; if (!f) return; const [a, b, c, d] = f.split("|"), v = e.target.value;
  if (a === "note") v.trim() ? P.notes[b] = v : delete P.notes[b]; else if (a === "own"){ const o = owns(b).find(o => o.id === c); if (o) o[d] = v; } else if (a === "item"){ item(b, c).n = v; tidy(b, c); } else if (a === "psay") P[b].say = v; else P[a] = v;
  grow(e.target); if (a === "own" && b === "b") sum(); if (view in KEY) side(KEY[view]); changed(); });
const tidy = (k, id) => { const o = P[k].a[id]; if (o && !o.p && !(o.n || "").trim()) delete P[k].a[id]; };

/* ---------- start ---------- */
const answered = k => Object.values(P[k].a).filter(o => o.p || (o.n || "").trim()).length, many = (n, a, b) => `${n} ${n === 1 ? a : b}`;
const some = k => k === "b" ? !!(picks().length || P.say.trim() || P.own.length) : !!(answered(k) || P[k].say.trim() || P[k].own.length || P[k].map);
const state = k => !some(k) ? "Not started" : k === "b" ? (picks().length ? verdict(totals().left) : "Started") : [answered(k) && many(answered(k), "idea answered", "ideas answered"), P[k].own.length && many(P[k].own.length, "idea of your own", "ideas of your own"), P[k].map && "map added"].filter(Boolean).join(", ") || "Started";
function drawStart(){
  $("cIntro").innerHTML = area("intro", "intro", "What should voters know about you and your plan?", P.intro, 6, "This goes at the top of your page. Write as much as you like.");
  $("cGo3").innerHTML = [["budget", "b", "Budget", `Close the city’s ${GAPT} gap your way`, "budget"], ["transit", "t", "Transit", "Buses, the L and Metra", "transit"], ["housing", "h", "Housing", "Where new homes go and who can afford them", "housing"]].map(([v, k, t, d, img]) => `<button type="button" class="card cgo" data-go="${v}"><img src="/shape/art/${img}.webp" alt="" width="200" height="95"><b>${t}</b><span>${d}</span><em class="${some(k) ? "on" : ""}">${state(k)}</em></button>`).join("");
  $("cGo3").querySelectorAll("button").forEach(b => b.onclick = () => show(b.dataset.go));
  $("cPg").innerHTML = `<a href="/mayor/${C.key}/" target="_blank">See your page as it looks now</a>`;
}

/* ---------- budget: comments ---------- */
let all = false;
const noteRow = (x, out) => { const id = "n-" + key(x.k), v = P.notes[x.k] || "", open = out || !!v; return `<li data-k="${x.k}"><div class="cr">${out ? "" : chip(x)}<div><b>${x.t}${x.d ? ` <span>${x.d}</span>` : ""}</b></div>${out ? `<button type="button" class="ctx" data-rm="${x.k}" aria-label="Remove ${x.t}">Remove</button>` : `<em>${x.cost ? "−" : ""}${m(x.v)}</em>`}</div>
  ${out ? "" : `<button type="button" class="ctx cadd" aria-expanded="${open}" aria-controls="f-${id}"${open ? " hidden" : ""}>Add a comment<span class="sc-vh"> on ${x.t}</span></button>`}<div class="cf" id="f-${id}"${open ? "" : " hidden"}>${area("note|" + x.k, id, `${out ? "Why not?" : "Comment"}<span class="sc-vh"> ${x.t}</span>`, v, 2)}</div></li>`; };
const adders = el => el.querySelectorAll(".cadd").forEach(b => b.onclick = () => { b.hidden = true; b.setAttribute("aria-expanded", "true"); const f = $(b.getAttribute("aria-controls")); f.hidden = false; f.querySelector("textarea").focus(); });
function drawWhy(){
  const X = picks(), top = all || X.length < FIRST + 3 ? X : X.filter((x, i) => i < FIRST || P.notes[x.k]);
  $("cSay").innerHTML = area("say", "say", "What should voters know about your budget?", P.say, 5);
  $("cPicks").innerHTML = `<h3>Your choices</h3>` + (X.length ? `<ul class="clist">${top.map(x => noteRow(x)).join("")}</ul>${top.length < X.length ? `<button type="button" class="sc-btn" id="cAll">Show ${X.length - top.length} smaller choices</button>` : ""}` : `<p class="ch">Nothing chosen yet.</p><button type="button" class="sc-btn" id="cGo1">Choose options</button>`);
  if ($("cAll")) $("cAll").onclick = () => { const k = top.length; all = true; drawWhy(); $("cPicks").querySelectorAll("li")[k].querySelector("button,textarea").focus(); };
  if ($("cGo1")) $("cGo1").onclick = () => show("budget");
  adders($("cPicks")); drawOut(X); drawOwn("b"); sum();
}
function drawOut(X = picks()){
  const O = outs(X), on = new Set(X.map(x => x.k).concat(O)), free = GROUPS.map(([g, t]) => [t, g === "dept" ? DGROUPS.flatMap(d => d[1]).map(i => "d:" + i).filter(k => deptById(k.slice(2)) && corp27(deptById(k.slice(2))) >= 4) : L.filter(l => l.g === g && !l.gone).map(l => "l:" + l.id)]);
  $("cOut").innerHTML = `<h3>Left out on purpose</h3><p class="ch">Is there something you wouldn’t do? Add it and say why.</p>${O.length ? `<ul class="clist">${O.map(k => noteRow({k, t:nameOf(k), d:""}, 1)).join("")}</ul>` : ""}
  <div class="cpick"><label class="sc-vh" for="cSel">Option you left out</label><select id="cSel"><option value="">Pick an option</option>${free.map(([t, K]) => `<optgroup label="${t}">${K.filter(k => !on.has(k)).map(k => `<option value="${k}">${nameOf(k)}</option>`).join("")}</optgroup>`).join("")}</select><button type="button" class="sc-btn" id="cSelGo">Add</button></div>`;
  $("cSelGo").onclick = () => { const k = $("cSel").value; if (!k){ $("cSel").focus(); return; } P.out = P.out.filter(x => x !== k).concat(k); drawOut(); $("n-" + key(k)).focus(); changed(); };
  $("cOut").querySelectorAll("[data-rm]").forEach(b => b.onclick = () => { P.out = P.out.filter(k => k !== b.dataset.rm); delete P.notes[b.dataset.rm]; drawOut(); $("cSel").focus(); changed(); });
}
/* ---------- their own ideas, in any part ---------- */
function drawOwn(k){
  const el = $("own-" + k), O = owns(k), id = (o, x) => `o-${k}-${o.id}-${x}`, f = (o, x) => `own|${k}|${o.id}|${x}`;
  el.innerHTML = `<h3>An idea we don’t list</h3><p class="ch">${k === "b" ? "It’s published as your own estimate, and your total is shown with and without it." : "Add as many as you like."}</p>` + O.map((o, i) => `<fieldset class="cown"><legend>Your idea${O.length > 1 ? " " + (i + 1) : ""}</legend>
    ${line(f(o, "t"), id(o, "t"), "What is it?", o.t, 'maxlength="300"')}
    ${k === "b" ? `<div class="crad" role="radiogroup" aria-label="Does it raise or cost money?">${[["save", "Raises or saves money"], ["cost", "Costs money"]].map(([v, t]) => `<label><input type="radio" name="${id(o, "d")}" data-o="${o.id}" value="${v}"${(o.dir || "save") === v ? " checked" : ""}><span>${t}</span></label>`).join("")}</div>
    <label class="cl" for="${id(o, "a")}">Amount in ${YR}, in millions <span>(leave blank if you don’t have one)</span></label><div class="camt"><span aria-hidden="true">$</span><input type="text" inputmode="decimal" id="${id(o, "a")}" data-f="${f(o, "amt")}" value="${E(o.amt)}" maxlength="10"><span aria-hidden="true">million</span></div>` : ""}
    ${area(f(o, "how"), id(o, "h"), "How would it work?", o.how, 3)}
    ${k === "b" ? "" : line(f(o, "amt"), id(o, "a"), "What would it cost, and who pays? <span>(if you know)</span>", o.amt, 'maxlength="600"')}
    ${line(f(o, "src"), id(o, "s"), `${k === "b" ? "Where does the number come from?" : "Where can people read more?"} <span>(a link or a document)</span>`, o.src, 'maxlength="1000"')}
    <button type="button" class="ctx" data-x="${o.id}">Remove this idea</button></fieldset>`).join("") + `<button type="button" class="sc-btn" data-add>${O.length ? "Add another idea" : "Add an idea"}</button>`;
  const again = () => { drawOwn(k); k === "b" ? sum() : side(k); changed(); };
  el.querySelector("[data-add]").onclick = () => { const o = {id:Math.random().toString(36).slice(2, 10).padEnd(8, "0"), t:"", ...(k === "b" ? {dir:"save"} : {}), amt:"", how:"", src:""}; O.push(o); again(); $(id(o, "t")).focus(); };
  el.querySelectorAll("[data-x]").forEach(b => b.onclick = () => { O.splice(O.findIndex(o => o.id === b.dataset.x), 1); again(); el.querySelector("[data-add]").focus(); });
  el.querySelectorAll("input[type=radio]").forEach(r => r.onchange = () => { O.find(o => o.id === r.dataset.o).dir = r.value; sum(); changed(); });
}
const stats = T => `<div class="cst"><div><b>${m(T.rec)}</b><span>lasting</span></div><div><b>${m(T.one)}</b><span>one-time</span></div><div><b>${m(T.cost)}</b><span>new costs</span></div></div>`;
function sum(){
  if (view !== "why") return; const s = sums(), el = $("cSum");
  if (!$("cSumB")){ el.innerHTML = `<div class="cbr"></div><div id="cSumB"></div><button type="button" class="sc-btn sc-primary" data-go="transit">Next: transit</button><button type="button" class="ctx" data-go="budget">Back to your choices</button>`; goes(el); }
  $("cSumB").innerHTML = `<p class="cv">${verdict(s.left)}</p>${s.own ? `<p class="ch">With your own ideas: ${verdict(s.left2).replace("Balanced", "balanced")}</p>` : ""}${stats(s.T)}`; bridge(el.querySelector(".cbr"));
}
const goes = el => el.querySelectorAll("[data-go]").forEach(b => b.onclick = () => show(b.dataset.go));

/* ---------- transit and housing: would you do it? ---------- */
const SAYS = [["y", "Yes"], ["n", "No"], ["d", "It depends"]], ALL = k => IT[k].flatMap(g => g[1]);
/* our numbers for one idea; with several levels, the range until one is picked */
function factOf(x, o = {}){ const f = {}; for (const q of ["homes", "more", "trips", "cost", "each"]) if (x[q] != null) f[q] = x[q]; if (x.lv && o.l != null && x.lv[o.l] && o.p !== "n") f.lv = x.lv[o.l]; return f; }
const spread = x => { const V = x.lv.map(l => l[1]), a = Math.min(...V), b = Math.max(...V), n = v => v.toLocaleString("en-US"); return `<small class="cp-f"><span>About ${n(a)} to ${n(b)} homes by 2041${x.id === "aro" ? ", with six-story buildings near the L" : ""}</span></small>`; };
function rest(k, x){                            // what opens under an idea once it has an answer
  const o = P[k].a[x.id] || {}, id = `${k}-${x.id}`, open = !!(o.n || "") || o.p === "d" || (o.p && x.ask), lv = x.lv && (o.p === "y" || o.p === "d");
  return `${lv ? `<div class="clv"><label for="l-${id}">${x.q}</label><select id="l-${id}" data-l="${x.id}"><option value="">Pick one</option>${x.lv.map((l, i) => `<option value="${i}"${o.l === i ? " selected" : ""}>${E(l[0])}</option>`).join("")}</select>${o.l != null && x.lv[o.l] ? SCPlan.facts({lv:["", ...x.lv[o.l].slice(1)]}).replace("<span></span>", "") : ""}</div>` : ""}
    <div class="cbt"><button type="button" class="ctx cadd" aria-expanded="${!!open}" aria-controls="f-${id}"${open ? " hidden" : ""}>Add a comment<span class="sc-vh"> on ${E(x.t)}</span></button>${o.p ? `<button type="button" class="ctx cclr" data-c="${x.id}">Clear answer<span class="sc-vh"> on ${E(x.t)}</span></button>` : ""}</div>
    <div class="cf" id="f-${id}"${open ? "" : " hidden"}>${area(`item|${k}|${x.id}`, "n-" + id, `${x.ask ? E(x.ask) : o.p === "n" ? "Why not?" : o.p === "d" ? "What does it depend on?" : "Comment"}<span class="sc-vh"> ${E(x.t)}</span>`, o.n || "", 2)}</div>`; }
function drawPart(k){
  $("say-" + k).innerHTML = area("psay|" + k, "psay-" + k, k === "t" ? "What should voters know about your transit plan?" : "What should voters know about your housing plan?", P[k].say, 5);
  $("its-" + k).innerHTML = IT[k].map(([g, X]) => `<div class="card"><h3>${g}</h3><p class="ch">Would you do it?</p><ul class="clist">${X.map(x => { const o = P[k].a[x.id] || {}, id = `${k}-${x.id}`; return `<li data-i="${x.id}"><div class="cit"><div><b id="t-${id}">${E(x.t)}</b> <button type="button" class="ib" aria-label="About this idea: ${E(x.t)}">i</button>${x.lv ? spread(x) : SCPlan.facts(factOf(x))}</div>
    <div class="cyn" role="radiogroup" aria-labelledby="t-${id}">${SAYS.map(([v, t]) => `<label><input type="radio" name="p-${id}" value="${v}"${o.p === v ? " checked" : ""}><span>${t}</span></label>`).join("")}</div></div><div class="cxr" id="x-${id}">${rest(k, x)}</div></li>`; }).join("")}</ul></div>`).join("");
  const wire = li => { const x = ALL(k).find(x => x.id === li.dataset.i), R = $(`x-${k}-${x.id}`), again = () => { tidy(k, x.id); R.innerHTML = rest(k, x); wire(li); side(k); changed(); };
    adders(R); growAll(); const s = R.querySelector("select"), c = R.querySelector(".cclr");
    if (s) s.onchange = () => { const o = item(k, x.id); s.value === "" ? delete o.l : o.l = +s.value; again(); $(s.id).focus(); };
    if (c) c.onclick = () => { const o = item(k, x.id); delete o.p; delete o.l; const r = li.querySelectorAll(".cyn input"); r.forEach(i => i.checked = false); again(); r[0].focus(); };
    li.querySelectorAll(".cyn input").forEach(r => r.onchange = () => { const o = item(k, x.id); o.p = r.value; if (o.p === "n") delete o.l; again(); });
    li.querySelector(".ib").onclick = () => scInfo(E(x.t), x.i.map(p => `<p>${E(p)}</p>`).join("") + (x.s.length ? `<p>Sources: ${x.s.map(([t, u]) => `<a href="${E(u)}" target="_blank" rel="noopener">${E(t)}</a>`).join(", ")}</p>` : "")); };
  $("its-" + k).querySelectorAll("li[data-i]").forEach(wire); drawOwn(k); drawMap(k); side(k);
}
function side(k){
  const el = $("sum-" + k), n = ALL(k).length, v = PART[k], next = k === "t" ? ["housing", "Next: housing"] : ["send", "Next: review and send"], c = p => Object.values(P[k].a).filter(o => o.p === p).length;
  if (!el.firstChild){ el.innerHTML = `<img src="/shape/art/${v}.webp" alt="" width="300" height="142"><div class="csb"></div><button type="button" class="sc-btn sc-primary" data-go="${next[0]}">${next[1]}</button><button type="button" class="ctx" data-go="${k === "t" ? "why" : "transit"}">${k === "t" ? "Back to the budget" : "Back to transit"}</button>`; goes(el); }
  const h = `<p class="cv">${answered(k)} of ${n} answered</p>` + `<div class="cst"><div><b>${c("y")}</b><span>yes</span></div><div><b>${c("n")}</b><span>no</span></div><div><b>${c("d")}</b><span>depends</span></div></div>`, q = el.querySelector(".csb"); if (q.innerHTML !== h) q.innerHTML = h; }
/* a map from one of the simulators: it opens in a new tab, and its "Add to your plan" button (campaign/map.js) hands it back through this browser */
const ASK = "sc-camp-ask", GOT = "sc-camp-map";
function drawMap(k){
  const el = $("map-" + k), M = P[k].map, tool = PART[k], href = `/${tool}/?plan${M ? `#${k === "t" ? "p=" : ""}${encodeURI(M.code)}` : ""}`;
  el.innerHTML = `<h3>Show it on a map</h3><p class="ch">${k === "t" ? "Draw your lines in our transit tool, then add them here." : "Set your zoning in our housing tool, then add it here."} It opens in a new tab.</p>${M ? `<div class="cmap" id="art-${k}"></div>` : ""}
    <div class="cbt"><a class="sc-btn" target="_blank" href="${href}">${M ? "Change it in the" : "Open the"} ${tool} tool</a>${M ? `<button type="button" class="ctx" data-rmm>Remove the map</button>` : ""}</div><p class="ch" role="status" id="mst-${k}"></p>`;
  el.querySelector("a").onclick = () => { try { localStorage.setItem(ASK, JSON.stringify({k, t:Date.now()})); } catch (e){} };
  if (M){ el.querySelector("[data-rmm]").onclick = () => { P[k].map = null; drawMap(k); el.querySelector("a").focus(); side(k); changed(); };
    SCPlans.geo().then(G => { const a = $("art-" + k); if (a) a.innerHTML = k === "t" ? SCPlans.SIMS.transit.art({code:M.code, stats:M.stats}, G, true) : SCPlans.map(SCPlans.decode(M.code), G, "big"); }); }
}
function gotMap(){ let g = null; try { g = JSON.parse(localStorage.getItem(GOT) || "null"); } catch (e){} if (!g || !P[g.k] || !ready || VIEW) return; try { localStorage.removeItem(GOT); } catch (e){}
  P[g.k].map = {code:g.code, stats:g.stats || {}}; if (view === PART[g.k]){ drawMap(g.k); side(g.k); $("mst-" + g.k).textContent = "Map added."; } live("Map added to your plan"); changed(); }
addEventListener("storage", e => { if (e.key === GOT && e.newValue) gotMap(); });

/* ---------- send: the finished sheet, drawn by campaign/plan.js ---------- */
const tx = s => String(s || "").trim();
function sheet(){
  const X = picks(), s = sums(), T = s.T, w = x => ({t:x.t, d:x.d, v:x.v, c:color(x), ...(x.cost ? {} : {w:(WHO[x.who] || WHO.unk)[0], once:x.kind === "one"}), n:tx(P.notes[x.k])}), {last:la, once} = laid();
  const b = some("b") ? {yr:YR, gap:GAP, need:T.need, rec:T.rec, one:T.one, cost:T.cost, state:T.state, left:T.left, left2:s.left2, own$:!!s.own, last:la, once, say:tx(P.say), up:X.filter(x => !x.cost).map(w), dn:X.filter(x => x.cost).map(w),
    own:P.own.filter(o => tx(o.t)).map(o => ({t:tx(o.t), cost:o.dir === "cost", v:num(o.amt), how:tx(o.how), src:tx(o.src)})), out:outs(X).filter(k => tx(P.notes[k])).map(k => ({t:nameOf(k), n:tx(P.notes[k])}))} : null;
  const q = k => some(k) ? {say:tx(P[k].say), a:ALL(k).filter(x => P[k].a[x.id]).map(x => { const o = P[k].a[x.id]; return {id:x.id, t:x.t, p:o.p || "", f:factOf(x, o), n:tx(o.n)}; }), own:P[k].own.filter(o => tx(o.t)).map(o => ({t:tx(o.t), amt:tx(o.amt), how:tx(o.how), src:tx(o.src)})), map:P[k].map} : null;
  return {v:1, name:C.name, yr:YR, intro:tx(P.intro), b, t:q("t"), h:q("h")};
}
let drawn = null;
function drawSheet(){ $("cName").textContent = C.name; const S = sheet(); drawn = S.intro || S.b || S.t || S.h ? SCPlan.draw($("cSheet"), S) : null; if (!drawn){ $("cSheet").className = ""; $("cSheet").innerHTML = `<p class="ch">Nothing here yet. Start with any part.</p>`; } }
function problems(){
  const B = [], go = (v, id) => () => { show(v, true); const e = $(id); if (e){ const f = e.closest(".cf"); if (f) f.hidden = false; e.focus(); } };
  if (!P.intro.trim() && !some("b") && !some("t") && !some("h")) B.push(["Your plan is empty. Answer one idea, or write a few words.", () => show("start")]);
  for (const [k, v] of [["b", "why"], ["t", "transit"], ["h", "housing"]]) owns(k).forEach((o, i, O) => { const n = `Your ${k === "b" ? "budget" : PART[k]} idea${O.length > 1 ? " " + (i + 1) : ""}`; if (!o.t.trim()) B.push([`${n} needs a name.`, go(v, `o-${k}-${o.id}-t`)]); if (k === "b" && o.amt.trim() && !num(o.amt)) B.push([`The amount for ${n.toLowerCase()} isn’t a number we can read.`, go(v, `o-b-${o.id}-a`)]); });
  if (!$("cOk").checked) B.push(["Tick the box to say you’re sending this for the campaign.", () => $("cOk").focus()]);
  return B;
}
function drawSend(done){
  const sent = C.sent_ts;
  $("cSend").innerHTML = (done ? `<h3 id="cDone" tabindex="-1">Sent. Thank you.</h3><p>We got your plan on ${at(sent)}. We’ll put it on <a href="/mayor/${C.key}/" target="_blank">your page</a> as you wrote it.</p><p>To change something later, edit it and send it again. We use the latest one.</p>` :
    `<h3>${sent ? "Send a new version" : "Send it to us"}</h3><p${sent ? "" : " hidden"}>You sent this on ${sent ? at(sent) : ""}. ${C.changed ? "It has changed since, so send it again for us to use the new one." : "Nothing has changed since."}</p>
    ${area("priv", "priv", "Anything we should know?", P.priv, 3, "A number that looks wrong, or something on your page to fix. This part is never published.")}
    <label class="cok"><input type="checkbox" id="cOk"><span>I’m sending this for the campaign, and Shape Chicago can publish it as written.</span></label><div class="cerr" id="cErr" role="alert" hidden></div>
    <button type="button" class="sc-btn sc-primary" id="cGoS">Send to Shape Chicago</button>`) +
    `<div class="cmore"><button type="button" class="sc-btn" id="cPr">Print or save as PDF</button><button type="button" class="sc-btn" id="cCp">Copy link for your team</button></div><p class="ch">Questions? <a href="mailto:${MAIL}">${MAIL}</a></p>`;
  $("cPr").onclick = () => { if (drawn) drawn.open(); setTimeout(() => { print(); drawSheet(); }, 120); };
  $("cCp").onclick = async e => { const b = e.currentTarget; try { await navigator.clipboard.writeText(location.origin + "/campaign/#" + TOK); b.textContent = "Copied"; live("Link copied"); } catch (x){ b.textContent = "Couldn’t copy. Use the address bar."; } setTimeout(() => b.textContent = "Copy link for your team", 2200); };
  if (done){ $("cDone").focus(); return; }
  $("cGoS").onclick = async () => {
    const B = problems(), box = $("cErr"); box.hidden = !B.length;
    if (B.length){ box.innerHTML = `<b>${B.length === 1 ? "One thing to fix first" : B.length + " things to fix first"}</b><ul>${B.map((b, i) => `<li><button type="button" class="ctx" data-i="${i}">${b[0]}</button></li>`).join("")}</ul>`; box.querySelectorAll("button").forEach(b => b.onclick = () => B[+b.dataset.i][1]()); box.querySelector("button").focus(); return; }
    const b = $("cGoS"); b.disabled = true; b.textContent = "Sending…"; const ok = await push(true);
    if (ok) drawSend(true); else if ($("cGoS")){ b.disabled = false; b.textContent = "Send to Shape Chicago"; if ($("cWarn").hidden) warn(`That didn’t send. Your plan is still here. Try again, or email it to <a href="mailto:${MAIL}">${MAIL}</a>.`); }
  };
}

/* ---------- moving between parts ---------- */
const DRAW = {start:drawStart, budget:() => renderLevers(), why:drawWhy, transit:() => drawPart("t"), housing:() => drawPart("h"), send:() => { drawSheet(); if (!VIEW) drawSend(); }};
function show(v, quiet){
  if (!DRAW[v]) v = "start"; const from = view; view = v; document.body.dataset.view = v; const tab = v === "why" ? "budget" : v;
  document.querySelectorAll(".cbar [data-s]").forEach(b => { const on = b.dataset.s === tab; on ? b.setAttribute("aria-current", "step") : b.removeAttribute("aria-current"); if (on && from !== v) b.scrollIntoView({block:"nearest", inline:"center"}); });
  DRAW[v](); growAll(); if (from !== v && !(history.state && history.state.s === v)) try { history.pushState({s:v}, "", location.href); } catch (e){}
  if (from === v || quiet) return; const T = document.querySelector(".ctop"), y = T.offsetTop + T.offsetHeight - document.querySelector(".sc-head").offsetHeight; if (scrollY > y || from !== "start") scrollTo({top:Math.max(0, y), behavior:"instant"});
  $("h-" + v).focus({preventScroll:true});
}
document.querySelectorAll(".cbar [data-s]").forEach(b => b.onclick = () => show(b.dataset.s)); main.querySelectorAll(".cseg button").forEach(b => b.onclick = () => show(b.dataset.v));
addEventListener("popstate", e => { if (ready) show(e.state && e.state.s || "start"); });
function redraw(){                              // after someone else's change arrives: same screen, same field, same place in the text
  const a = document.activeElement, id = a && a.id, s = a && "selectionStart" in a && a.type !== "radio" ? [a.selectionStart, a.selectionEnd] : null, y = scrollY; DRAW[view](); growAll(); scrollTo({top:y, behavior:"instant"}); const b = id && $(id); if (b && b !== document.activeElement){ b.focus({preventScroll:true}); if (s) try { b.setSelectionRange(...s); } catch (e){} } }
const bar = renderBar; renderBar = function(){ bar(); const v = totals().left; $("cGap").textContent = v > .05 ? m(v) : v < -.05 ? m(-v) : "Balanced"; $("cGap").className = v > .05 ? "" : "ok"; $("cGapL").textContent = v > .05 ? "to close" : v < -.05 ? "extra" : ""; };
/* starting from a real plan replaces everything, so it can be undone for as long as you like */
const start = loadPlan; loadPlan = function(k){ const was = planCode(); start(k); if (planCode() === was) return; const u = $("cUndo"); u.hidden = false;
  u.innerHTML = `<span>${k === "blank" ? "Your choices were cleared." : `Your choices are now the ${k === "mayor" ? "Mayor" : "Council"}’s plan.`}</span> <button type="button" class="ctx">Undo</button>`; u.querySelector("button").onclick = () => { fill(was); u.hidden = true; $("from").querySelector('[aria-checked="true"]')?.focus(); update(); }; };
function fill(code){ L.forEach(l => st[l.id] = startOf(l)); for (const k in dpct) delete dpct[k]; if (code) readCode(code); }

/* ---------- saving ---------- */
const plan = () => JSON.parse(JSON.stringify({yr:YR, code:planCode(), intro:P.intro, say:P.say, notes:P.notes, out:P.out, own:P.own, t:P.t, h:P.h, priv:P.priv}));
const api = b => fetch("/api/camp", {method:b ? "POST" : "GET", cache:"no-store", headers:{"x-camp":TOK, ...(b ? {"content-type":"application/json"} : {})}, body:b ? JSON.stringify(b) : undefined});
const said = t => $("cSave").textContent = t, warn = h => { $("cWarn").hidden = !h; $("cWarn").innerHTML = h || ""; };
const keep = d => { try { d ? localStorage.setItem(KEEP, JSON.stringify({rev:C.rev, plan:d, base, t:Date.now()})) : localStorage.removeItem(KEEP); } catch (e){} };
function changed(){ if (!ready || VIEW) return; const d = plan(); if (JSON.stringify(d) === last) return; keep(d); said("Saving…"); clearTimeout(timer); timer = setTimeout(push, 900); }
window.campChanged = changed;
async function push(send){
  if (send !== true) send = false; clearTimeout(timer);
  if (busy){ if (!send){ again = true; return false; } while (busy) await new Promise(r => setTimeout(r, 60)); }
  const d = plan(), s = JSON.stringify(d); if (!send && s === last){ said(savedAt()); return true; }
  busy = true; let r = null, j = null; try { r = await api({rev:C.rev, plan:d, send}); j = await r.json(); } catch (e){}
  busy = false;
  if (r && r.ok){ Object.assign(C, {rev:j.rev, ts:j.ts, sent_ts:j.sent_ts, changed:j.changed}); last = s; base = d; if (JSON.stringify(plan()) === s) keep(null); warn(""); said(savedAt()); if (again){ again = false; changed(); } return true; }
  if (r && r.status === 409) return join(j, send);
  if (r && r.status === 404){ said("Not saved"); warn(`This link was replaced, so changes made here can’t be saved. Write to <a href="mailto:${MAIL}">${MAIL}</a> for the new one.`); return false; }
  if (r && r.status === 413){ said("Not saved"); warn(`This is more than our form can hold. Email the long parts to <a href="mailto:${MAIL}">${MAIL}</a> and we’ll publish them the same way.`); return false; }
  said("Not saved yet"); warn("We can’t reach the site right now. Your work is safe on this device, and we’ll keep trying."); timer = setTimeout(push, 8000); return false;
}
const savedAt = () => C.ts ? "Saved " + new Date(C.ts).toLocaleTimeString("en-US", {hour:"numeric", minute:"2-digit"}) : "";
addEventListener("online", () => ready && changed());

/* ---------- several people on one link: put their changes together field by field, and ask only when two people changed the same one ---------- */
const O = v => v && typeof v === "object" && !Array.isArray(v), norm = v => typeof v === "string" ? v.replace(/\n{3,}/g, "\n\n").trim() || undefined : Array.isArray(v) ? (v.length ? v.map(norm) : undefined) : O(v) ? (() => { const o = {}; Object.keys(v).sort().forEach(k => { const x = norm(v[k]); if (x !== undefined && x !== null) o[k] = x; }); return Object.keys(o).length ? o : undefined; })() : v, same = (a, b) => JSON.stringify(norm(a)) === JSON.stringify(norm(b));
function mix(b, me, them, path, X, pick){
  if (same(me, them) || same(b, them)) return me; if (same(b, me)) return them;
  if (path === "code"){ const cut = c => { const m = String(c || "").match(/^b2\.([-\d.]+)~([-\d:,]*)$/); return m && [m[1].split("."), Object.fromEntries(m[2].split(",").filter(Boolean).map(x => x.split(":")))]; }, [B, M, T] = [b, me, them].map(cut);
    if (M && T && (!B || B[0].length === M[0].length) && M[0].length === T[0].length){ const l = M[0].map((v, i) => mix(B ? B[0][i] : undefined, v, T[0][i], "code.x", X, pick)), D = mix(B ? B[1] : {}, M[1], T[1], "code.d", X, pick) || {}; return "b2." + l.join(".") + "~" + Object.entries(D).map(x => x.join(":")).join(","); } }
  if (Array.isArray(me) && Array.isArray(them)){ b = Array.isArray(b) ? b : []; const id = x => O(x) ? x.id : x, has = (A, i) => A.find(x => id(x) === i), out = []; for (const i of new Set(them.map(id).concat(me.map(id)))){ const x = has(b, i), y = has(me, i), z = has(them, i); if (y && z) out.push(O(y) ? mix(x, y, z, path + "." + i, X, pick) : y); else if (!x || !same(x, y || z)) out.push(y || z); } return out; }
  if (O(me) && O(them) && !/\.map$/.test(path)){ const o = {}; for (const k of new Set(Object.keys(them).concat(Object.keys(me)))){ const v = mix(O(b) ? b[k] : undefined, me[k], them[k], path ? path + "." + k : k, X, pick); if (v !== undefined) o[k] = v; } return o; }
  X.push(path); return pick === "them" ? them : me; }
const WHERE = p => /^code|^notes|^out|^own|^say/.test(p) ? "the budget" : /^t\b/.test(p) ? "transit" : /^h\b/.test(p) ? "housing" : p === "intro" ? "the opening words" : "the note to us";
async function join(j, send){
  const me = plan(), X = [], M = mix(base || {}, me, j.plan || {}, "", X, "me"), was = base;
  const use = (Q, note) => { C = {...C, rev:j.rev, ts:j.ts, sent_ts:j.sent_ts, changed:j.changed}; base = j.plan; put(Q); last = JSON.stringify(j.plan); redraw(); if (note) live(note); warn(""); };
  if (!X.length){ use(M, "Updated with your team’s changes"); return push(send); }
  said("Not saved"); warn(`<b>Someone else with this link changed ${[...new Set(X.map(WHERE))].join(" and ")} at the same time, on ${at(j.ts)}.</b> Whose version do you want where they differ? <span class="cbs"><button type="button" class="sc-btn" id="cThe">Theirs</button><button type="button" class="sc-btn" id="cMi">Mine</button></span>`);
  $("cThe").onclick = () => { use(mix(was || {}, plan(), j.plan || {}, "", [], "them")); push(); }; $("cMi").onclick = () => { use(mix(was || {}, plan(), j.plan || {}, "", [], "me")); push(); }; return false;
}
function put(p){ p = p || {}; const fix = A => (A || []).map(o => ({t:"", amt:"", how:"", src:"", ...o, id:o.id || Math.random().toString(36).slice(2, 10).padEnd(8, "0")})), q = x => ({...part0(), ...(x || {}), a:{...((x || {}).a || {})}, own:fix((x || {}).own)});
  P = {...blank(), intro:p.intro || "", say:p.say || "", notes:{...(p.notes || {})}, out:[...(p.out || [])], own:fix(p.own), t:q(p.t), h:q(p.h), priv:p.priv || ""}; const was = ready; ready = false; fill(p.yr === YR ? p.code : ""); update(); ready = was; }
function take(j){                              // put a saved draft on the screen
  C = {...C, ...j}; const p = j.plan || {}; put(p); base = plan(); last = JSON.stringify(base); said(savedAt());
  if (p.code && p.yr !== YR) warn(`The tool has moved to the ${YR} budget since your last visit, so your budget choices were cleared. Your words are still here.`);
}
async function look(){                         // anything new from the rest of the team?
  if (!ready || VIEW || busy || document.hidden || JSON.stringify(plan()) !== last) return; try { const j = await (await api()).json(); if (j.rev > C.rev && JSON.stringify(plan()) === last){ take(j); redraw(); live("Updated with your team’s changes"); } } catch (e){} }
document.addEventListener("visibilitychange", () => { if (!ready || VIEW) return; if (document.hidden){ if (!busy && JSON.stringify(plan()) !== last) push(); } else { gotMap(); look(); } }); setInterval(look, 45000);

/* ---------- the owner's view: read what they sent, then put it on their page ---------- */
function owner(j){
  let k = ""; try { k = localStorage.getItem("sc-fb-key") || ""; } catch (e){} document.body.classList.add("cview"); const box = document.createElement("div"); box.className = "card cown2"; main.prepend(box);
  const post = b => fetch("/api/admin/camps", {method:"POST", headers:{"content-type":"application/json", "x-feedback-key":k}, body:JSON.stringify(b)}).then(async r => r.ok ? (await r.json()).camps.find(c => c.key === j.key) : Promise.reject((await r.json().catch(() => ({}))).error)), page = `<a href="/mayor/${j.key}/" target="_blank">their page</a>`;
  const draw = (c, msg) => { const up = c && c.pub_ts, fresh = up && up === j.sent_ts;
    box.innerHTML = !j.sent_ts ? `<p><b>A draft.</b> They haven’t sent it yet, so it can’t be published.</p>` : `<p><b>Sent ${at(j.sent_ts)}.</b> ${fresh ? `This version is on ${page}.` : up ? `An older version is on ${page}.` : "It isn’t on their page yet."}${msg ? ` ${msg}` : ""}</p>` + (c ? `<div class="cbt">${fresh ? "" : `<button type="button" class="sc-btn sc-primary" data-a="publish">${up ? "Put this version on their page" : "Put it on their page"}</button>`}${up ? `<button type="button" class="sc-btn" data-a="hide">Take it down</button>` : ""}</div>` : `<p class="ch">Open your <a href="/feedback/">feedback inbox</a> with the key first, then come back here to publish it.</p>`);
    box.querySelectorAll("[data-a]").forEach(b => b.onclick = async () => { b.disabled = true; try { draw(await post(b.dataset.a === "hide" ? {hide:j.key} : {publish:j.key, sent_ts:j.sent_ts, sheet:sheet()}), b.dataset.a === "hide" ? "Taken down." : "Done."); } catch (e){ draw(c, e === "newer" ? "They sent a newer version just now. Reload this page to read it." : "That didn’t work. Try again."); } }); };
  if (k && j.sent_ts) post({}).then(c => draw(c), () => draw(null)); else draw(null);
}

/* ---------- start ---------- */
function stop(h, b){ document.body.classList.add("cstopped"); main.insertAdjacentHTML("afterbegin", `<section class="card cstop"><h2>${h}</h2><p>${b}</p><p><a class="sc-btn" href="/mayor/">Open the race for mayor</a></p></section>`); document.body.classList.add("cready"); }
(async () => {
  document.title = "Campaign plan · Shape Chicago";
  if (!TOK) return stop("This link isn’t complete", `Check that you copied all of it from our email, or write to <a href="mailto:${MAIL}">${MAIL}</a>.`);
  let r = null, j = null; try { [r, IT] = await Promise.all([api(), fetch("/campaign/items.json").then(x => x.json())]); j = await r.json(); } catch (e){}
  if (r && r.status === 404) return stop("This link doesn’t work", `It may have been cut off or replaced. Write to <a href="mailto:${MAIL}">${MAIL}</a> and we’ll send a new one.`);
  if (!j || !r.ok || !IT) return stop("We can’t open your plan right now", "Nothing is lost. Try again in a few minutes.");
  for (let i = 0; !DATA && i < 150; i++) await new Promise(f => setTimeout(f, 100));
  $("cWho").innerHTML = `Private page for the <span translate="no">${E(j.name)}</span> campaign`; document.title = `Plan from the ${j.name} campaign · Shape Chicago`; try { history.replaceState({s:"start"}, "", location.href); } catch (e){}
  if (VIEW && j.sent) j.plan = j.sent; take(j); if (VIEW) owner(j); view = VIEW ? "send" : "start"; document.body.classList.add("cready"); show(view, true); ready = true;
  if (VIEW) return;
  try { const k = JSON.parse(localStorage.getItem(KEEP) || "null"); if (k && !same(k.plan, j.plan || {})){ const theirs = plan(); base = k.base || {}; put(k.plan); last = ""; if (k.rev === C.rev){ base = theirs; redraw(); changed(); } else { C.rev = j.rev; await join({...j, plan:theirs}); } } else if (k) keep(null); } catch (e){}
  gotMap();
})();
}
