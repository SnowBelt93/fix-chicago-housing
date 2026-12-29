/* The budget tool for campaigns (Dec. 29, 2026). /budget/?campaign#<private link>: the same options and numbers as everyone gets, in three steps:
   choose, explain, review and send. Comments are optional everywhere. The draft saves itself through /api/camp (worker/index.js), never into the
   address bar, and nothing is public until it's sent. ?campaign&view#<link> shows only the finished sheet (used from the feedback inbox).
   Loaded by index.html after its own script, so st, dpct, L, totals(), moves(), costs(), update() and the rest are the tool's. */
"use strict";
{
const YR = 2027, SAY = 100, NOTE = 50, IDEAS = 5, FIRST = 8, GAPT = `$${GAP} million`, MAIL = "hello@shapechicago.city";
const TOK = (location.hash.match(/^#([0-9a-f]{24})$/) || [])[1] || "", VIEW = /[?&]view\b/.test(location.search), KEEP = "sc-camp-" + TOK.slice(0, 8);
const E = s => String(s == null ? "" : s).replace(/[&<>"]/g, c => ({"&":"&amp;", "<":"&lt;", ">":"&gt;", '"':"&quot;"}[c]));
const words = s => (String(s || "").match(/\S+/g) || []).length, num = s => { const v = parseFloat(String(s || "").replace(/[$,\s]|million|m$/gi, "")); return isFinite(v) && v > 0 && v <= 20000 ? v : 0; };
const at = t => (window.scFmt ? scFmt.dateTime(t) : new Date(t).toLocaleString("en-US")).replace(/\.$/, ""), still = matchMedia("(prefers-reduced-motion:reduce)").matches;
const blank = () => ({say:"", notes:{}, out:[], own:[], priv:""});
let P = blank(), C = {rev:0}, step = 1, ready = false, last = "", busy = false, again = false, timer = 0;
housingLink = () => null;                       // "my housing plan" reads this browser's own housing plan, so it can't be part of a shared draft

/* ---------- the page around the tool ---------- */
const main = document.querySelector("main"), old = main.querySelector("h1.sc-vh"); old.remove();
main.insertAdjacentHTML("beforebegin", `<div class="ctop" role="region" aria-label="About this page"><div class="sc-pghead"><div><p class="sc-trail" id="cWho"></p><h1>Your budget plan</h1>
  <p class="sc-lede">Choose how you’d close the city’s ${GAPT} gap for ${YR}, say why where it matters, and send it to us. Only people with this link can see your draft.</p></div><img class="sc-pgart" src="/shape/art/budget.webp" alt="" width="340" height="190"></div>
  <details class="chow"><summary>How this works</summary><ul>
    <li><b>Every comment is optional.</b> You can also send a plan that doesn’t close the whole gap.</li>
    <li><b>We publish what you send, as you wrote it,</b> beside the other campaigns that reply. We don’t score or rank anyone.</li>
    <li><b>It saves as you go.</b> Anyone with this link can edit the draft, so share it only with your team. There’s no account and no time limit.</li>
    <li><b>The dollar amounts are ours,</b> from city documents. The (i) beside each option has its source. If one looks wrong, tell us before you send.</li>
    <li><b>You don’t have to use this page.</b> Send us your plan in any form at <a href="mailto:${MAIL}">${MAIL}</a> and we’ll publish it the same way.</li></ul></details></div>
<div class="cbar" role="region" aria-label="Progress"><nav aria-label="Steps"><ol>${["Choose", "Explain", "Send"].map((t, i) => `<li><button type="button" data-s="${i + 1}"><i aria-hidden="true">${i + 1}</i>${t}</button></li>`).join("")}</ol></nav>
  <p class="cgap"><b id="cGap"></b> <span id="cGapL"></span></p><p class="csave" id="cSave"></p></div>
<div role="region" aria-label="Messages"><div class="cwarn" id="cWarn" role="alert" hidden></div><p class="sc-vh" id="cLive" aria-live="polite"></p></div>`);
const opt = main.querySelector(".opt"), h1 = opt.querySelector("h2"); h1.className = "chead"; h1.tabIndex = -1; h1.textContent = "Choose your options";
h1.insertAdjacentHTML("afterend", `<div id="cFrom"></div><p class="cundo" id="cUndo" role="status" hidden></p>`); $("cFrom").append(document.querySelector("#bar .from"));
$("finish").textContent = "Next: explain your choices"; $("finish").onclick = () => show(2);
main.insertAdjacentHTML("beforeend", `<section class="c2 cform" aria-labelledby="c2h"><h2 class="chead" id="c2h" tabindex="-1">Explain your plan</h2>
  <div class="card" id="cSay"></div><div class="card" id="cPicks"></div><div class="card" id="cOut"></div><div class="card" id="cOwn"></div></section><div class="side c2"><aside class="card cside" id="cSum" aria-label="Your plan so far"></aside></div>
<section class="c3" aria-labelledby="c3h"><h2 class="chead" id="c3h" tabindex="-1">Review it</h2><p class="csub">This is what we’d publish.</p><article class="card csheet" id="cSheet"></article></section><div class="side c3"><aside class="card cside" id="cSend" aria-label="Send your plan"></aside></div>`);

/* ---------- what's in the plan ---------- */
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
const verdict = v => v > .05 ? `${m(v)} short` : v < -.05 ? `Balanced, with ${m(-v)} extra` : "Balanced";
const chip = x => `<i class="pk${x.kind === "one" ? " one" : ""}" style="--c:${x.cost ? "#b3001e" : (WHO[x.who] || WHO.unk)[1]}" aria-hidden="true"></i>`;
function bridge(el){ if (!el || !el.clientWidth) return; const T = totals(), {last, once} = laid(); Bridge.draw(el, {need:T.left <= .05 ? Math.min(T.need, T.rec + T.one) : T.need, last, once, mini:true}); }
addEventListener("resize", () => document.querySelectorAll(".cbr").forEach(bridge));

/* ---------- fields: one listener saves whatever is typed, wherever it is ---------- */
const left = (v, max) => { const n = max - words(v); return n < 0 ? `${-n} ${n === -1 ? "word" : "words"} over the limit` : `${n} ${n === 1 ? "word" : "words"} left`; };
const area = (f, id, label, v, max, rows = 3, hint = "") => `<label class="cl" for="${id}">${label}</label>${hint ? `<p class="ch" id="${id}-h">${hint}</p>` : ""}<textarea id="${id}" data-f="${f}"${max ? ` data-max="${max}"` : ""} rows="${rows}" maxlength="${max ? max * 14 : 2800}" translate="no" aria-describedby="${hint ? id + "-h " : ""}${id}-n">${E(v)}</textarea><p class="cn${max && words(v) > max ? " over" : ""}" id="${id}-n">${max ? left(v, max) : ""}</p>`;
const line = (f, id, label, v, more = "") => `<label class="cl" for="${id}">${label}</label><input type="text" id="${id}" data-f="${f}" value="${E(v)}" translate="no" ${more}>`;
let liveT = 0; const live = s => { clearTimeout(liveT); liveT = setTimeout(() => { $("cLive").textContent = ""; $("cLive").textContent = s; }, 700); };
document.addEventListener("input", e => { const f = e.target.dataset && e.target.dataset.f; if (!f) return; const [a, b, c] = f.split("|"), v = e.target.value;
  if (a === "note") v.trim() ? P.notes[b] = v : delete P.notes[b]; else if (a === "own") P.own[+b][c] = v; else P[a] = v;
  const max = +e.target.dataset.max; if (max){ const n = $(e.target.id + "-n"), over = words(v) > max; n.textContent = left(v, max); n.classList.toggle("over", over); e.target.setAttribute("aria-invalid", over); if (max - words(v) <= 10) live(left(v, max)); }
  if (a === "own") sum(); changed(); });

/* ---------- step 2 ---------- */
let all = false;
const noteRow = (x, out) => { const id = "n-" + key(x.k), v = P.notes[x.k] || "", open = out || !!v; return `<li data-k="${x.k}"><div class="cr">${out ? "" : chip(x)}<div><b>${x.t}${x.d ? ` <span>${x.d}</span>` : ""}</b></div>${out ? `<button type="button" class="ctx" data-rm="${x.k}" aria-label="Remove ${x.t}">Remove</button>` : `<em>${x.cost ? "−" : ""}${m(x.v)}</em>`}</div>
  ${out ? "" : `<button type="button" class="ctx cadd" aria-expanded="${open}" aria-controls="f-${id}"${open ? " hidden" : ""}>Add a comment<span class="sc-vh"> on ${x.t}</span></button>`}<div class="cf" id="f-${id}"${open ? "" : " hidden"}>${area("note|" + x.k, id, `${out ? "Why not?" : "Comment"}<span class="sc-vh"> ${x.t}</span>`, v, NOTE, 2)}</div></li>`; };
function drawExplain(){
  const X = picks(), top = all || X.length < FIRST + 3 ? X : X.filter((x, i) => i < FIRST || P.notes[x.k]);
  $("cSay").innerHTML = `<h3>In your own words</h3>${area("say", "say", "What should voters know about this plan?", P.say, SAY, 5)}`;
  $("cPicks").innerHTML = `<h3>Your choices</h3>` + (X.length ? `<ul class="clist">${top.map(x => noteRow(x)).join("")}</ul>${top.length < X.length ? `<button type="button" class="sc-btn" id="cAll">Show ${X.length - top.length} smaller choices</button>` : ""}` : `<p class="ch">Nothing chosen yet.</p><button type="button" class="sc-btn" id="cGo1">Choose options</button>`);
  if ($("cAll")) $("cAll").onclick = () => { const k = top.length; all = true; drawExplain(); $("cPicks").querySelectorAll("li")[k].querySelector("button,textarea").focus(); };
  if ($("cGo1")) $("cGo1").onclick = () => show(1);
  $("cPicks").querySelectorAll(".cadd").forEach(b => b.onclick = () => { b.hidden = true; b.setAttribute("aria-expanded", "true"); const f = $(b.getAttribute("aria-controls")); f.hidden = false; f.querySelector("textarea").focus(); });
  drawOut(X); drawOwn(); sum();
}
function drawOut(X = picks()){
  const O = outs(X), on = new Set(X.map(x => x.k).concat(O)), free = GROUPS.map(([g, t]) => [t, g === "dept" ? DGROUPS.flatMap(d => d[1]).map(i => "d:" + i).filter(k => deptById(k.slice(2)) && corp27(deptById(k.slice(2))) >= 4) : L.filter(l => l.g === g && !l.gone).map(l => "l:" + l.id)]);
  $("cOut").innerHTML = `<h3>Left out on purpose</h3><p class="ch">Is there something you wouldn’t do? Add it and say why.</p>${O.length ? `<ul class="clist">${O.map(k => noteRow({k, t:nameOf(k), d:""}, 1)).join("")}</ul>` : ""}
  <div class="cpick"><label class="sc-vh" for="cSel">Option you left out</label><select id="cSel"><option value="">Pick an option</option>${free.map(([t, K]) => `<optgroup label="${t}">${K.filter(k => !on.has(k)).map(k => `<option value="${k}">${nameOf(k)}</option>`).join("")}</optgroup>`).join("")}</select><button type="button" class="sc-btn" id="cSelGo">Add</button></div>`;
  $("cSelGo").onclick = () => { const k = $("cSel").value; if (!k){ $("cSel").focus(); return; } P.out = P.out.filter(x => x !== k).concat(k); drawOut(); $("n-" + key(k)).focus(); changed(); };
  $("cOut").querySelectorAll("[data-rm]").forEach(b => b.onclick = () => { P.out = P.out.filter(k => k !== b.dataset.rm); delete P.notes[b.dataset.rm]; drawOut(); $("cSel").focus(); changed(); });
}
function drawOwn(){
  $("cOwn").innerHTML = `<h3>An idea we don’t list</h3><p class="ch">It’s published as your own estimate, and your total is shown with and without it.</p>` + P.own.map((o, i) => `<fieldset class="cown"><legend>Your idea${P.own.length > 1 ? " " + (i + 1) : ""}</legend>
    ${line(`own|${i}|t`, `o${i}t`, "What is it?", o.t, 'maxlength="100"')}
    <div class="crad" role="radiogroup" aria-label="Does it raise or cost money?">${[["save", "Raises or saves money"], ["cost", "Costs money"]].map(([k, t]) => `<label><input type="radio" name="o${i}d" value="${k}"${(o.dir || "save") === k ? " checked" : ""}><span>${t}</span></label>`).join("")}</div>
    <label class="cl" for="o${i}a">Amount in ${YR}, in millions <span>(leave blank if you don’t have one)</span></label><div class="camt"><span aria-hidden="true">$</span><input type="text" inputmode="decimal" id="o${i}a" data-f="own|${i}|amt" value="${E(o.amt)}" maxlength="10"><span aria-hidden="true">million</span></div>
    ${area(`own|${i}|how`, `o${i}h`, "How would it work?", o.how, NOTE, 3)}
    ${line(`own|${i}|src`, `o${i}s`, "Where does the number come from? <span>(a link or a document)</span>", o.src, 'maxlength="300"')}
    <button type="button" class="ctx" data-x="${i}">Remove this idea</button></fieldset>`).join("") + (P.own.length < IDEAS ? `<button type="button" class="sc-btn" id="cOwnGo">${P.own.length ? "Add another idea" : "Add an idea"}</button>` : "");
  if ($("cOwnGo")) $("cOwnGo").onclick = () => { P.own.push({t:"", dir:"save", amt:"", how:"", src:""}); drawOwn(); $(`o${P.own.length - 1}t`).focus(); changed(); };
  $("cOwn").querySelectorAll("[data-x]").forEach(b => b.onclick = () => { P.own.splice(+b.dataset.x, 1); drawOwn(); ($("cOwnGo") || $("cOwn").querySelector("input")).focus(); sum(); changed(); });
  $("cOwn").querySelectorAll("input[type=radio]").forEach(r => r.onchange = () => { P.own[+r.name.match(/\d+/)[0]].dir = r.value; sum(); changed(); });
}
const stats = T => `<div class="cst"><div><b>${m(T.rec)}</b><span>lasting</span></div><div><b>${m(T.one)}</b><span>one-time</span></div><div><b>${m(T.cost)}</b><span>new costs</span></div></div>`;
function sum(){
  const s = sums(); if (step !== 2) return;
  if (!$("cSumB")){ $("cSum").innerHTML = `<div class="cbr"></div><div id="cSumB"></div><button type="button" class="sc-btn sc-primary" id="cGo3">Next: review and send</button><button type="button" class="ctx" id="cBk1">Back to your choices</button>`; $("cGo3").onclick = () => show(3); $("cBk1").onclick = () => show(1); }
  $("cSumB").innerHTML = `<p class="cv">${verdict(s.left)}</p>${s.own ? `<p class="ch">With your own ideas: ${verdict(s.left2).replace("Balanced", "balanced")}</p>` : ""}${stats(s.T)}`; bridge($("cSum").querySelector(".cbr"));
}

/* ---------- step 3: the sheet we'd publish, and the send box ---------- */
const para = s => E(s.trim()).split(/\n+/).map(x => `<p>${x}</p>`).join("");
const srcOf = s => { const t = s.trim(); try { const u = new URL(t); if (/^https?:$/.test(u.protocol)) return `<a href="${E(u.href)}" target="_blank" rel="nofollow noopener">${E(u.hostname.replace(/^www\./, ""))}</a>`; } catch (e){} return E(t); };
function drawSheet(){
  const X = picks(), s = sums(), T = s.T, up = X.filter(x => !x.cost), dn = X.filter(x => x.cost), O = outs(X).filter(k => (P.notes[k] || "").trim()), W = P.own.filter(o => (o.t || "").trim());
  const row = x => `<li><div class="cr">${chip(x)}<div><b>${x.t}${x.d ? ` <span>${x.d}</span>` : ""}</b>${x.cost ? "" : `<small>${(WHO[x.who] || WHO.unk)[0]}${x.kind === "one" ? ", one-time" : ""}</small>`}</div><em>${x.cost ? "−" : ""}${m(x.v)}</em></div>${(P.notes[x.k] || "").trim() ? `<div class="cq" translate="no">${para(P.notes[x.k])}</div>` : ""}</li>`;
  const sec = (h, b, sub = "") => b ? `<section><h4>${h}</h4>${sub ? `<p class="ch">${sub}</p>` : ""}${b}</section>` : "", list = R => R.length ? `<ul class="clist">${R.join("")}</ul>` : "",
    long = R => { if (R.length < FIRST + 3) return list(R.map(row)); const big = R.filter((x, i) => i < FIRST || (P.notes[x.k] || "").trim()), rest = R.filter(x => !big.includes(x)); return list(big.map(row)) + (rest.length ? `<details class="crest"><summary>${rest.length} smaller ones, ${m(rest.reduce((t, x) => t + x.v, 0))} in all</summary>${list(rest.map(row))}</details>` : ""); };
  $("cSheet").innerHTML = `<header><h3 translate="no">${E(C.name)}</h3><p class="ch">How the campaign would close the city’s ${GAPT} gap for ${YR}</p></header><div class="cbr" role="img" aria-label="${s.left > .05 ? `A bridge standing open: ${Math.round(100 * (T.rec + T.one) / Math.max(1, T.need))}% of the gap is closed` : "A closed bridge: the plan balances"}"></div>
  <p class="cv">${verdict(s.left)}</p>${s.own ? `<p class="ch">With the campaign’s own ideas: ${verdict(s.left2).replace("Balanced", "balanced")}</p>` : ""}${T.state > .05 ? `<p class="ch">${m(T.state)} of it needs a yes from Springfield or the voters.</p>` : ""}${stats(T)}
  ${sec("In the campaign’s words", P.say.trim() ? `<div class="csay" translate="no">${para(P.say)}</div>` : "")}
  ${sec("Raises or saves money", long(up))}${sec("Costs money", long(dn))}
  ${sec("The campaign’s own ideas", list(W.map(o => `<li><div class="cr"><i class="pk" style="--c:#c3cbd4" aria-hidden="true"></i><div translate="no"><b>${E(o.t)}</b></div><em>${num(o.amt) ? (o.dir === "cost" ? "−" : "") + m(num(o.amt)) : "No amount given"}</em></div>${o.how.trim() ? `<div class="cq" translate="no">${para(o.how)}</div>` : ""}${o.src.trim() ? `<p class="ch">Source: <span translate="no">${srcOf(o.src)}</span></p>` : ""}</li>`)), "The campaign’s estimates. We haven’t checked them.")}
  ${sec("Left out on purpose", list(O.map(k => `<li><div class="cr no"><div><b>${nameOf(k)}</b></div></div><div class="cq" translate="no">${para(P.notes[k])}</div></li>`)))}
  <footer class="ch">Dollar amounts are Shape Chicago’s, from city budget documents. Comments are the campaign’s, as written.</footer>`;
  bridge($("cSheet").querySelector(".cbr"));
}
function problems(){
  const B = [], over = (v, max) => words(v) - max, go2 = id => () => { show(2, true); const e = $(id); if (e){ const f = e.closest(".cf"); if (f) f.hidden = false; e.focus(); } }, w = n => `${n} ${n === 1 ? "word" : "words"}`, X = picks();
  if (!X.length && !P.say.trim() && !P.own.length) B.push(["Your plan is empty. Choose an option, or write a few words.", () => show(1)]);
  if (over(P.say, SAY) > 0) B.push([`Your statement is ${w(over(P.say, SAY))} over the limit.`, go2("say")]);
  for (const k of X.map(x => x.k).concat(outs(X))) if (over(P.notes[k], NOTE) > 0) B.push([`Your comment on “${nameOf(k)}” is ${w(over(P.notes[k], NOTE))} over the limit.`, go2("n-" + key(k))]);
  P.own.forEach((o, i) => { const n = P.own.length > 1 ? ` ${i + 1}` : ""; if (!o.t.trim()) B.push([`Your idea${n} needs a name.`, go2(`o${i}t`)]); if (o.amt.trim() && !num(o.amt)) B.push([`The amount for your idea${n} isn’t a number we can read.`, go2(`o${i}a`)]); if (over(o.how, NOTE) > 0) B.push([`Your idea${n} is ${w(over(o.how, NOTE))} over the limit.`, go2(`o${i}h`)]); });
  if (!$("cOk").checked) B.push(["Tick the box to say you’re sending this for the campaign.", () => $("cOk").focus()]);
  return B;
}
function drawSend(done){
  const sent = C.sent_ts;
  $("cSend").innerHTML = (done ? `<h3 id="cDone" tabindex="-1">Sent. Thank you.</h3><p>We got your plan on ${at(sent)}. We’ll publish it as you wrote it.</p><p>To change something, edit your plan and send it again. We use the latest one.</p>` :
    `<h3>${sent ? "Send a new version" : "Send it to us"}</h3><p id="cSentT"${sent ? "" : " hidden"}>You sent this on ${sent ? at(sent) : ""}. ${C.changed ? "It has changed since, so send it again for us to use the new one." : "Nothing has changed since."}</p>
    ${area("priv", "priv", "Anything we should know?", P.priv, 0, 3, "A number that looks wrong, or something we left out. This part is never published.")}
    <label class="cok"><input type="checkbox" id="cOk"><span>I’m sending this for the campaign, and Shape Chicago can publish it as written.</span></label><div class="cerr" id="cErr" role="alert" hidden></div>
    <button type="button" class="sc-btn sc-primary" id="cGoS">Send to Shape Chicago</button>`) +
    `<div class="cmore"><button type="button" class="sc-btn" id="cPr">Print or save as PDF</button><button type="button" class="sc-btn" id="cCp">Copy link for your team</button><button type="button" class="ctx" id="cBk2">Make changes</button></div><p class="ch">Questions? <a href="mailto:${MAIL}">${MAIL}</a></p>`;
  $("cPr").onclick = () => { $("cSheet").querySelectorAll("details").forEach(d => d.open = true); setTimeout(print, 60); }; $("cBk2").onclick = () => show(2);
  $("cCp").onclick = async e => { const b = e.currentTarget; try { await navigator.clipboard.writeText(location.href); b.textContent = "Copied"; live("Link copied"); } catch (x){ b.textContent = "Couldn’t copy. Use the address bar."; } setTimeout(() => b.textContent = "Copy link for your team", 2200); };
  if (done){ $("cDone").focus(); return; }
  $("cGoS").onclick = async () => {
    const B = problems(), box = $("cErr"); box.hidden = !B.length;
    if (B.length){ box.innerHTML = `<b>${B.length === 1 ? "One thing to fix first" : B.length + " things to fix first"}</b><ul>${B.map((b, i) => `<li><button type="button" class="ctx" data-i="${i}">${b[0]}</button></li>`).join("")}</ul>`; box.querySelectorAll("button").forEach(b => b.onclick = () => B[+b.dataset.i][1]()); box.querySelector("button").focus(); return; }
    const b = $("cGoS"); b.disabled = true; b.textContent = "Sending…"; const ok = await push(true);
    if (ok) drawSend(true); else if ($("cGoS")){ b.disabled = false; b.textContent = "Send to Shape Chicago"; if ($("cWarn").hidden) warn(`That didn’t send. Your plan is still here. Try again, or email it to <a href="mailto:${MAIL}">${MAIL}</a>.`); }
  };
}

/* ---------- moving between steps ---------- */
function show(n, quiet){
  const from = step; step = n; document.body.dataset.step = n;
  document.querySelectorAll(".cbar [data-s]").forEach(b => +b.dataset.s === n ? b.setAttribute("aria-current", "step") : b.removeAttribute("aria-current"));
  if (n === 1) renderLevers(); if (n === 2) drawExplain(); if (n === 3){ drawSheet(); drawSend(); }
  if (from !== n && !(history.state && history.state.s === n)) try { history.pushState({s:n}, "", location.href); } catch (e){}
  if (from === n || quiet) return; const y = document.querySelector(".ctop").offsetTop + document.querySelector(".ctop").offsetHeight - document.querySelector(".sc-head").offsetHeight; if (scrollY > y || from) scrollTo({top:Math.max(0, y), behavior:"instant"});
  (n === 1 ? h1 : $(`c${n}h`)).focus({preventScroll:true});
}
document.querySelectorAll(".cbar [data-s]").forEach(b => b.onclick = () => show(+b.dataset.s));
addEventListener("popstate", e => { if (ready) show(e.state && e.state.s || 1); });
const bar = renderBar; renderBar = function(){ bar(); const v = totals().left; $("cGap").textContent = v > .05 ? m(v) : v < -.05 ? m(-v) : "Balanced"; $("cGap").className = v > .05 ? "" : "ok"; $("cGapL").textContent = v > .05 ? "to close" : v < -.05 ? "extra" : ""; };
/* starting from a real plan replaces everything, so it can be undone for as long as you like */
const start = loadPlan; loadPlan = function(k){ const was = planCode(); start(k); if (planCode() === was) return; const u = $("cUndo"); u.hidden = false;
  u.innerHTML = `<span>${k === "blank" ? "Your choices were cleared." : `Your choices are now the ${k === "mayor" ? "Mayor" : "Council"}’s plan.`}</span> <button type="button" class="ctx">Undo</button>`; u.querySelector("button").onclick = () => { fill(was); u.hidden = true; $("from").querySelector('[aria-checked="true"]')?.focus(); update(); }; };
function fill(code){ L.forEach(l => st[l.id] = startOf(l)); for (const k in dpct) delete dpct[k]; if (code) readCode(code); }

/* ---------- saving ---------- */
const plan = () => ({yr:YR, code:planCode(), say:P.say, notes:P.notes, out:P.out, own:P.own, priv:P.priv});
const api = b => fetch("/api/camp", {method:b ? "POST" : "GET", cache:"no-store", headers:{"x-camp":TOK, ...(b ? {"content-type":"application/json"} : {})}, body:b ? JSON.stringify(b) : undefined, keepalive:!!(b && b.bye)});
const said = t => $("cSave").textContent = t, warn = h => { $("cWarn").hidden = !h; $("cWarn").innerHTML = h || ""; };
const keep = d => { try { d ? localStorage.setItem(KEEP, JSON.stringify({rev:C.rev, plan:d, t:Date.now()})) : localStorage.removeItem(KEEP); } catch (e){} };
function changed(){ if (!ready || VIEW) return; const d = plan(); if (JSON.stringify(d) === last) return; keep(d); said("Saving…"); clearTimeout(timer); timer = setTimeout(push, 900); }
window.campChanged = changed;
async function push(send){
  if (send !== true) send = false; clearTimeout(timer);
  if (busy){ if (!send){ again = true; return false; } while (busy) await new Promise(r => setTimeout(r, 60)); }
  const d = plan(), s = JSON.stringify(d); if (!send && s === last){ said(savedAt()); return true; }
  busy = true; let r = null, j = null; try { r = await api({rev:C.rev, plan:d, send}); j = await r.json(); } catch (e){}
  busy = false;
  if (r && r.ok){ Object.assign(C, {rev:j.rev, ts:j.ts, sent_ts:j.sent_ts, changed:j.changed}); last = s; if (JSON.stringify(plan()) === s) keep(null); warn(""); said(savedAt()); if (again){ again = false; changed(); } return true; }
  if (r && r.status === 409){ clash(j); return false; }
  if (r && r.status === 404){ said("Not saved"); warn(`This link was replaced, so changes made here can’t be saved. Write to <a href="mailto:${MAIL}">${MAIL}</a> for the new one.`); return false; }
  said("Not saved yet"); warn("We can’t reach the site right now. Your work is safe on this device, and we’ll keep trying."); timer = setTimeout(push, 8000); return false;
}
const savedAt = () => C.ts ? "Saved " + new Date(C.ts).toLocaleTimeString("en-US", {hour:"numeric", minute:"2-digit"}) : "";
addEventListener("online", () => ready && changed());
function clash(j){                             // two people on one link: never overwrite the other's work without asking
  said("Not saved"); warn(`<b>Someone else with this link saved changes on ${at(j.ts)}.</b> Which version do you want to keep? <span class="cbs"><button type="button" class="sc-btn" id="cThe">Use theirs</button><button type="button" class="sc-btn" id="cMi">Keep mine</button></span>`);
  $("cThe").onclick = () => { take(j); keep(null); warn(""); }; $("cMi").onclick = () => { C.rev = j.rev; last = ""; warn(""); push(); };
}
function take(j){                              // put a saved draft on the screen
  C = {...C, ...j}; const p = j.plan || {}; P = {...blank(), say:p.say || "", notes:{...(p.notes || {})}, out:[...(p.out || [])], own:(p.own || []).map(o => ({t:"", dir:"save", amt:"", how:"", src:"", ...o})), priv:p.priv || ""};
  const was = ready; ready = false; fill(p.yr === YR ? p.code : ""); update(); last = JSON.stringify(plan()); ready = was; said(savedAt()); if (step !== 1 || !was) show(step);
  if (p.code && p.yr !== YR) warn(`The tool has moved to the ${YR} budget since your last visit, so your choices were cleared. Your comments are still here.`);
}
document.addEventListener("visibilitychange", async () => { if (!ready || VIEW || busy) return; if (document.hidden){ if (JSON.stringify(plan()) !== last) push(); return; }
  if (JSON.stringify(plan()) !== last) return; try { const j = await (await api()).json(); if (j.rev > C.rev && JSON.stringify(plan()) === last){ take(j); live("Updated with your team’s latest changes"); } } catch (e){} });

/* ---------- start ---------- */
function stop(h, b){ document.body.classList.add("cstopped"); main.insertAdjacentHTML("afterbegin", `<section class="card cstop"><h2>${h}</h2><p>${b}</p><p><a class="sc-btn" href="/budget/">Open the public budget tool</a></p></section>`); document.body.classList.add("cready"); }
(async () => {
  document.title = "Campaign budget plan · Shape Chicago";
  if (!TOK) return stop("This link isn’t complete", `Check that you copied all of it from our email, or write to <a href="mailto:${MAIL}">${MAIL}</a>.`);
  let r = null, j = null; try { r = await api(); j = await r.json(); } catch (e){}
  if (r && r.status === 404) return stop("This link doesn’t work", `It may have been cut off or replaced. Write to <a href="mailto:${MAIL}">${MAIL}</a> and we’ll send a new one.`);
  if (!j || !r.ok) return stop("We can’t open your plan right now", "Nothing is lost. Try again in a few minutes.");
  for (let i = 0; !DATA && i < 150; i++) await new Promise(f => setTimeout(f, 100));
  if (VIEW){ document.body.classList.add("cview"); if (j.sent) j.plan = j.sent; }
  $("cWho").innerHTML = `Private page for the <span translate="no">${E(j.name)}</span> campaign`; document.title = `Budget plan for the ${j.name} campaign · Shape Chicago`; try { history.replaceState({s:1}, "", location.href); } catch (e){}
  if (VIEW) step = 3; take(j); ready = true; document.body.classList.add("cready");
  if (VIEW) return;
  try { const k = JSON.parse(localStorage.getItem(KEEP) || "null"); if (k && JSON.stringify(k.plan) !== last){ if (k.rev === C.rev){ const c = C; take({...j, plan:k.plan}); C = c; last = ""; changed(); } else { const mine = k.plan; warn(`<b>This device has changes from ${at(k.t)} that were never saved.</b> The saved version is newer. <span class="cbs"><button type="button" class="sc-btn" id="cThe">Use the saved one</button><button type="button" class="sc-btn" id="cMi">Use this device’s</button></span>`);
    $("cThe").onclick = () => { keep(null); warn(""); }; $("cMi").onclick = () => { const c = C; take({...j, plan:mine}); C = c; last = ""; warn(""); changed(); }; } } } catch (e){}
})();
}
