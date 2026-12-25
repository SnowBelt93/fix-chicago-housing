/* The race for mayor. Top: one yes-or-no question at a time, and the names move to the side they're on. Then: pick up to three issues and read all 14,
   pick one person and read every issue, or put two people side by side. No totals, no match score, no ranking: people are always in ballot order.
   The campaign money and changes cards are plain HTML from tools/mayor/page.py. */
(function(){
  const D = JSON.parse(document.getElementById("md").textContent), $ = id => document.getElementById(id), C = D.c, N = Object.fromEntries(C.map(c => [c[0], c])), O = Object.fromEntries(C.map((c, i) => [c[0], i])), J = Object.fromEntries(D.i.map(I => [I[0], I])), PH = matchMedia("(max-width:820px)"), CALM = matchMedia("(prefers-reduced-motion: reduce)").matches;
  const esc = t => String(t).replace(/[&<>"]/g, c => ({"&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;"}[c])), nm = k => `<span translate="no">${esc(N[k][1])}</span>`, lname = k => N[k][1].split(" ").pop(), last = k => `<span translate="no">${esc(lname(k))}</span>`;
  const glue = (txt, tail) => { const w = String(txt).split(" "), z = w.pop(); return esc(w.join(" ")) + ` <span class="nb">${esc(z)}${tail}</span>`; };
  const link = s => s.split(" ").map(s => `<a class="sl" href="${esc(D.s[s][1])}" target="_blank" rel="noopener" title="${esc(D.s[s][0])}" aria-label="Source: ${esc(D.s[s][0])}"><svg viewBox="0 0 12 12" aria-hidden="true"><path d="M4 2.5h5.5V8M9.5 2.5l-7 7"/></svg></a>`).join(""), ul = L => `<ul>${L.map(x => `<li>${glue(x[0], link(x[1]))}</li>`).join("")}</ul>`;
  const did = (k, i) => D.d[k].filter(x => i == null || x[0] === i), dl = L => `<ul>${L.map(x => `<li>${glue(x[1], link(x[2]))}</li>`).join("")}</ul>`, low = t => t.replace(/^(?!CTA)./, c => c.toLowerCase());
  const list = a => a.length < 2 ? a.join("") : a.slice(0, -1).join(", ") + (a.length > 2 ? "," : "") + " and " + a[a.length - 1];
  const icon = f => `<img src="/shape/art/icons/${f}.webp" alt="" width="64" height="64">`, ic = I => icon(I[5]), back = t => `<button type="button" class="bk" id="bk"><svg viewBox="0 0 10 16" aria-hidden="true"><path d="M8 2 2 8l6 6"/></svg>${t}</button>`;

  /* ---- where they split: the same 14 name tags the whole time, so you can watch who moves ---- */
  (function(){
    const Q = D.q, bar = $("qs"), say = $("say"), box = {y: $("sy"), n: $("sn"), o: $("so"), z: $("sz")}, tags = {}; let q = 0, held = null;
    C.forEach(c => { const b = document.createElement("button"); b.type = "button"; b.className = "tg"; b.translate = false; b.textContent = lname(c[0]); b.title = c[1]; b.onclick = () => tell(c[0]); tags[c[0]] = b; box.z.appendChild(b); });
    const where = k => { const c = Q[q]; for (const [s, L] of [["y", c[3]], ["n", c[4]], ["o", c[5]]]){ const x = L.find(x => x[0] === k); if (x) return [s, x]; } return ["z", null]; };
    function tell(k){ held = k; const [s, x] = where(k); C.forEach(c => tags[c[0]].setAttribute("aria-pressed", c[0] === k)); say.innerHTML = x ? `<b>${nm(k)}</b> ${glue(x[1], link(x[2]))}` : ""; if (x && !CALM) say.animate([{opacity: 0, transform: "translateY(6px)"}, {opacity: 1, transform: "none"}], {duration: 220, easing: "ease-out"}); }
    function place(move){
      const c = Q[q], from = Object.fromEntries(C.map(p => [p[0], tags[p[0]].getBoundingClientRect()]));
      $("qt").textContent = c[1]; $("qd").textContent = c[2]; bar.querySelectorAll("button").forEach((b, i) => b.setAttribute("aria-pressed", i === q));
      C.forEach(p => { const k = p[0], [s] = where(k), b = tags[k]; box[s].appendChild(b); b.disabled = s === "z"; b.dataset.s = s; }); $("other").hidden = !c[5].length;
      for (const s of "yn") { const n = box[s].children.length; $("c" + s).textContent = n; box[s].dataset.none = n ? "" : "1"; }
      held = null; C.forEach(p => tags[p[0]].setAttribute("aria-pressed", "false")); say.innerHTML = "<i>Tap a name to see what they said.</i>";
      if (move && !CALM) C.forEach((p, i) => { const b = tags[p[0]], a = from[p[0]], z = b.getBoundingClientRect(), dx = a.left - z.left, dy = a.top - z.top; if (Math.abs(dx) + Math.abs(dy) < 2) return;
        b.animate([{transform: `translate(${dx}px,${dy}px)`}, {transform: `translate(${dx * .35}px,${dy * .35 - 14}px) scale(1.07)`, offset: .5}, {transform: "none"}], {duration: 560, delay: i * 26, easing: "cubic-bezier(.3,.7,.25,1)", fill: "backwards"}); });
    }
    bar.innerHTML = Q.map(c => `<button type="button">${icon(c[6])}<b>${esc(c[7])}</b></button>`).join(""); bar.querySelectorAll("button").forEach((b, i) => b.onclick = () => { if (i !== q){ q = i; place(true); } });
    if (CALM || !("IntersectionObserver" in window)) place(); else { let gone = false; const go = () => { if (!gone){ gone = true; place(true); } }, o = new IntersectionObserver(e => { if (e[0].isIntersecting){ o.disconnect(); setTimeout(go, 450); } }, {threshold: .15}); $("qt").textContent = Q[0][1]; $("qd").textContent = Q[0][2]; bar.firstChild.setAttribute("aria-pressed", "true"); o.observe($("stage")); addEventListener("beforeprint", go); }
  })();

  /* ---- who pays: each bar fills once, left to right, when it comes on screen ---- */
  if (!CALM && "IntersectionObserver" in window){ const o = new IntersectionObserver(es => es.forEach(e => { if (!e.isIntersecting) return; o.unobserve(e.target); e.target.animate([{clipPath: "inset(0 100% 0 0)"}, {clipPath: "inset(0 0 0 0)"}], {duration: 900, easing: "cubic-bezier(.22,.8,.24,1)"}); }), {threshold: .6}); document.querySelectorAll(".my .fb").forEach(b => o.observe(b)); }

  /* ---- compare ---- */
  let v = "i", at = null, two = ["", ""], picks = [], open = false;      // at = the person being read; two = head to head; picks = up to three issues
  const all = k => `<button type="button" class="tx" data-c="${k}">Everything on ${last(k)}</button>`;
  // one issue: a row a person, says | has done
  function issue(I){
    const d = I[3], R = C.filter(c => d[c[0]] || did(c[0], I[0]).length), no = C.filter(c => !R.includes(c)), any = R.some(c => did(c[0], I[0]).length);
    return back("All issues") + `<div class="ph">${ic(I)}<div><h2 tabindex="-1">${esc(I[1])}</h2><p>${esc(I[2])}</p></div></div>${any ? `<div class="rh"><b></b><b>Says</b><b>Has done</b></div>` : ""}<div class="rows${any ? "" : " one"}">` +
      R.map(c => { const L = d[c[0]] || [], W = did(c[0], I[0]); return `<details class="r"><summary><b>${nm(c[0])}</b><span>${L.length ? esc(L[0][0]) : "<i>We found nothing said</i>"}${L.length > 1 ? ` <em>${L.length - 1} more</em>` : ""}</span><span class="dd">${W.length ? `<u>Has done</u>${esc(W[0][1])}` : ""}</span></summary><div class="ro"><div>${L.length ? ul(L) : '<p class="nn">We found nothing said</p>'}</div><div>${W.length ? `<h4>Has done</h4>${dl(W)}` : ""}</div>${all(c[0])}</div></details>`; }).join("") +
      `</div>${no.length ? `<p class="none">We found nothing from ${list(no.map(c => last(c[0])))}.</p>` : ""}`;
  }
  // two or three issues: a card a person
  function several(P){
    return back("Change issues") + `<div class="ph"><div><h2 tabindex="-1">${esc(list(P.map((I, n) => n ? low(I[4]) : I[4])))}</h2></div></div><div class="ppl">` +
      C.map(c => `<section><h3>${nm(c[0])}</h3>${P.map(I => { const L = I[3][c[0]] || [], W = did(c[0], I[0]); return `<div class="pi"><b class="pl">${ic(I)}${esc(I[4])}</b><div>${L.length ? ul(L) : '<p class="nn">Nothing found</p>'}${W.length ? `<details><summary>What they’ve done</summary>${dl(W)}</details>` : ""}</div></div>`; }).join("")}</section>`).join("") + "</div>";
  }
  function person(k){
    const c = N[k], L = D.i.filter(I => I[3][k]), no = D.i.filter(I => !L.includes(I));
    return back("All candidates") + `<div class="ph"><div><h2 tabindex="-1">${nm(k)}</h2><p>${esc(c[2])}. ${c[3] ? `<a href="${esc(c[3])}" target="_blank" rel="noopener">Campaign site</a>` : "We didn’t find a campaign site."}</p></div></div><div class="top"><div class="dn"><h3>What they’ve done</h3>${dl(did(k))}</div></div><h3 class="sy">What they say</h3>` +
      `<div class="iss">${L.map(I => `<section><h3>${ic(I)}${esc(I[1])}</h3><div>${ul(I[3][k])}</div></section>`).join("")}</div>${no.length ? `<p class="none">We found nothing on ${list(no.map(I => esc(I[4].toLowerCase().replace("cta", "the CTA"))))}.</p>` : ""}`;
  }
  // head to head: opposite answers first, then the issues both have spoken on, then what only one of them has
  function versus(){
    const sel = n => `<select id="v${n}" aria-label="${n ? "Second" : "First"} person"><option value="">Pick someone</option>${C.map(c => `<option translate="no" value="${c[0]}"${c[0] === two[n] ? " selected" : ""}${c[0] === two[1 - n] ? " disabled" : ""}>${esc(c[1])}</option>`).join("")}</select>`, [a, b] = two;
    let h = `<div class="hh"><div>${sel(0)}</div>${icon("m_vs")}<div>${sel(1)}</div></div>`;
    if (!a || !b) return h + `<p class="none mid">Pick two people to see where they part ways.</p>`;
    const ans = (q, k) => { for (const [s, L] of [["Yes", q[3]], ["No", q[4]]]){ const x = L.find(x => x[0] === k); if (x) return [s, x]; } }, opp = [], same = [];
    D.q.forEach(q => { const x = ans(q, a), y = ans(q, b); if (x && y) (x[0] === y[0] ? same : opp).push([q, x, y]); });
    const both = D.i.filter(I => I[3][a] && I[3][b]), only = k => D.i.filter(I => I[3][k] && !I[3][k === a ? b : a]), cell = (x, side) => `<div class="${side}"><em class="${x[0] === "Yes" ? "y" : "n"}">${x[0]}</em> ${glue(x[1][1], link(x[1][2]))}</div>`;
    h += `<div class="vh"><b>${last(a)}</b><b>${last(b)}</b></div>`;
    if (opp.length) h += `<h3 class="sy">Opposite answers</h3><div class="iss two">${opp.map(([q, x, y]) => `<section class="op"><h3>${icon(q[6])}${esc(q[1])}</h3>${cell(x, "sl0")}${cell(y, "sl1")}</section>`).join("")}</div>`;
    if (both.length) h += `<h3 class="sy">Issues they’ve both spoken on</h3><div class="iss two">${both.map(I => `<section><h3>${ic(I)}${esc(I[1])}</h3><div class="sl0">${ul(I[3][a])}</div><div class="sl1">${ul(I[3][b])}</div></section>`).join("")}</div>`;
    const P = []; if (same.length) P.push(`Same answer on ${list(same.map(s => esc(low(s[0][7]).replace("welcoming", "the Welcoming"))))}.`); [a, b].forEach(k => { const o = only(k); if (o.length) P.push(`Only ${last(k)} has spoken on ${list(o.map(I => esc(low(I[4]).replace("CTA", "the CTA"))))}.`); }); if (!opp.length && !both.length) P.unshift("We found no issue they’ve both spoken on.");
    return h + `<p class="none">${P.join(" ")}</p>`;
  }
  function draw(focus){
    const ph = PH.matches, cur = v === "c" ? at || (ph ? null : C[0][0]) : null, P = (v === "i" ? (picks.length || ph ? picks : [D.i[0][0]]) : []).map(k => J[k]), show = v === "h" || (v === "c" ? !!cur : P.length && (!ph || open)), M = $("mm");
    $("by").querySelectorAll("button").forEach(b => b.setAttribute("aria-pressed", b.dataset.v === v)); M.dataset.v = v; M.classList.toggle("open", ph && !!show && v !== "h");
    $("rail").innerHTML = v === "h" ? "" : v === "i" ? `<p class="hint">Pick up to three</p>` + D.i.map(I => { const on = P.includes(I); return `<button type="button" data-k="${I[0]}" aria-pressed="${on}">${ic(I)}<b>${esc(I[4])}</b><svg viewBox="0 0 16 16" aria-hidden="true"><path d="M3 8.5 6.5 12 13 4.5"/></svg></button>`; }).join("") + (ph ? `<button type="button" class="sc-btn primary" id="see"${P.length ? "" : " disabled"}>${P.length ? `See all 14 on ${P.length === 1 ? esc(low(P[0][4])) : `these ${P.length} issues`}` : "Pick an issue"}</button>` : "") :
      C.map(c => `<button type="button" data-k="${c[0]}"${c[0] === cur ? ' aria-current="true"' : ""}><b>${nm(c[0])}</b><span>${esc(c[2])}</span></button>`).join("");
    $("rail").querySelectorAll("button[data-k]").forEach(b => b.onclick = () => v === "i" ? pick(b.dataset.k, P) : go("c", b.dataset.k, 1)); if ($("see")) $("see").onclick = () => { open = true; draw(1); };
    const p = $("pane"); p.innerHTML = !show ? "" : v === "h" ? versus() : v === "c" ? person(cur) : P.length > 1 ? several(P) : issue(P[0]);
    p.querySelectorAll(".tx").forEach(b => b.onclick = () => go("c", b.dataset.c, 1)); const k = $("bk"); if (k) k.onclick = () => { if (v === "i"){ open = false; draw(1); } else go("c", null, 1); };
    [0, 1].forEach(n => { const s = $("v" + n); if (s) s.onchange = () => { two[n] = s.value; hash(); draw(); $("v" + n).focus({preventScroll: true}); if (!CALM && two[0] && two[1]) [["sl0", -1], ["sl1", 1]].forEach(([c, d]) => p.querySelectorAll("." + c).forEach((e, i) => i < 6 && e.animate([{opacity: 0, transform: `translateX(${d * 26}px)`}, {opacity: 1, transform: "none"}], {duration: 380, delay: i * 60, easing: "cubic-bezier(.2,.7,.2,1)", fill: "backwards"}))); }; });
    if (focus){ const h = p.querySelector("h2"); if (h) h.focus({preventScroll: true}); const y = $("mm").getBoundingClientRect().top; if (y < 60 || ph) scrollTo({top: scrollY + y - 74, behavior: "auto"}); }
  }
  const hash = () => { const h = v === "h" ? two.filter(Boolean).length === 2 ? two.join("-vs-") : "" : v === "c" ? at : picks.join(","); try { history.replaceState(null, "", h ? "#" + h : location.pathname + location.search); } catch (e) {} };
  function pick(k, P){ const on = P.map(I => I[0]); picks = on.includes(k) ? on.filter(x => x !== k) : on.concat(k).slice(-3); if (!picks.length && !PH.matches) picks = [k]; hash(); const f = document.activeElement && document.activeElement.dataset.k; draw(); if (f){ const b = $("rail").querySelector(`[data-k="${f}"]`); if (b) b.focus({preventScroll: true}); } }
  function go(a, k, focus){ v = a; at = k; open = false; hash(); draw(focus); }
  $("by").querySelectorAll("button").forEach(b => b.onclick = () => go(b.dataset.v, null));
  const h = decodeURIComponent(location.hash.replace(/^#(i-)?/, "")), m = h.split("-vs-"); if (m.length === 2 && N[m[0]] && N[m[1]]){ v = "h"; two = m; } else if (N[h]){ v = "c"; at = h; } else { picks = h.split(",").filter(k => J[k]).slice(0, 3); open = !!picks.length; }
  PH.addEventListener("change", () => draw()); draw(); if (at || picks.length || v === "h") addEventListener("load", () => $("mm").scrollIntoView());
})();
