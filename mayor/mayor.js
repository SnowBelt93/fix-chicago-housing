/* The race for mayor: pick up to three issues and read all 14 on them, or pick a candidate and read every issue (with one other beside them if you like).
   No totals, no match score, no ranking: people are always listed in ballot order. The budget, website and changes cards are plain HTML from tools/mayor/page.py. */
(function(){
  const D = JSON.parse(document.getElementById("md").textContent), $ = id => document.getElementById(id), C = D.c, N = Object.fromEntries(C.map(c => [c[0], c])), O = Object.fromEntries(C.map((c, i) => [c[0], i])), J = Object.fromEntries(D.i.map(I => [I[0], I])), PH = matchMedia("(max-width:820px)");
  const esc = t => String(t).replace(/[&<>"]/g, c => ({"&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;"}[c])), nm = k => `<span translate="no">${esc(N[k][1])}</span>`, last = k => { const p = N[k][1].split(" "); return `<span translate="no">${esc(p[p.length - 1])}</span>`; };
  const link = s => s.split(" ").map(s => `<a class="sl" href="${esc(D.s[s][1])}" target="_blank" rel="noopener">${esc(D.s[s][0])}</a>`).join(" "), by = a => a.slice().sort((x, y) => O[x[0]] - O[y[0]]), tag = x => x[2] ? ` <em class="pr">${esc(x[2])}</em>` : "", ul = L => `<ul>${L.map(x => `<li>${esc(x[0])}${tag(x)} ${link(x[1])}</li>`).join("")}</ul>`;
  const did = (k, i) => D.d[k].filter(x => i == null || x[0] === i), dl = L => `<ul>${L.map(x => `<li>${esc(x[1])} ${link(x[2])}</li>`).join("")}</ul>`;
  const list = a => a.length < 2 ? a.join("") : a.slice(0, -1).join(", ") + (a.length > 2 ? "," : "") + " and " + a[a.length - 1];
  const ic = I => `<img src="/shape/art/icons/${I[5]}.webp" alt="" width="64" height="64">`, back = t => `<button type="button" class="bk" id="bk"><svg viewBox="0 0 10 16" aria-hidden="true"><path d="M8 2 2 8l6 6"/></svg>${t}</button>`;
  let v = "i", at = null, vs = "", picks = [], open = false;      // at = the candidate being read; picks = up to three issues

  const yn = q => { const row = (t, L) => `<div><dt>${t}</dt><dd>${L.length ? by(L).map(x => last(x[0])).join(", ") : "<i>No one we found</i>"}</dd></div>`, all = [["Yes", q[3]], ["No", q[4]], ["other", q[5]]];
    return `<div class="yn"><h3>${esc(q[1])}</h3><dl>${row("Yes", q[3])}${row("No", q[4])}${q[5].length ? row("Other", q[5]) : ""}</dl><details><summary>What they said</summary><p>${esc(q[2])}</p>${all.filter(a => a[1].length).map(a => `<ul>${by(a[1]).map(x => `<li><b>${nm(x[0])}${a[0] === "other" ? ":" : `, ${a[0].toLowerCase()}.`}</b> ${esc(x[1])} ${link(x[2])}</li>`).join("")}</ul>`).join("")}<p>We found no answer from anyone not listed.</p></details></div>`; };
  const all = k => `<button type="button" class="tx" data-c="${k}">Everything on ${last(k)}</button>`;
  // one issue: the yes-or-no questions, then a row a person: says | has done
  function issue(I){
    const d = I[3], R = C.filter(c => d[c[0]] || did(c[0], I[0]).length), no = C.filter(c => !R.includes(c)), Q = D.q.filter(q => q[0] === I[0]);
    return back("All issues") + `<div class="ph">${ic(I)}<div><h2 tabindex="-1">${esc(I[1])}</h2><p>${esc(I[2])}</p></div></div>${Q.length ? `<div class="yns">${Q.map(yn).join("")}</div>` : ""}<div class="rh"><b></b><b>Says</b><b>Has done</b></div><div class="rows">` +
      R.map(c => { const L = d[c[0]] || [], W = did(c[0], I[0]); return `<details class="r"><summary><b>${nm(c[0])}</b><span>${L.length ? esc(L[0][0]) + tag(L[0]) : "<i>We found nothing said</i>"}${L.length > 1 ? ` <em>${L.length - 1} more</em>` : ""}</span><span class="dd">${W.length ? `<u>Has done</u>${esc(W[0][1])}` : ""}</span></summary><div class="ro"><div>${L.length ? ul(L) : '<p class="nn">We found nothing said</p>'}</div><div>${W.length ? `<h4>Has done</h4>${dl(W)}` : ""}</div>${all(c[0])}</div></details>`; }).join("") +
      `</div>${no.length ? `<p class="none">We found nothing from ${list(no.map(c => last(c[0])))}.</p>` : ""}`;
  }
  // two or three issues: a card a person
  function several(P){
    return back("Change issues") + `<div class="ph"><div><h2 tabindex="-1">${esc(list(P.map((I, n) => n ? I[4].replace(/^(?!CTA)./, c => c.toLowerCase()) : I[4])))}</h2><p>What all fourteen say about the issues you picked, in ballot order.</p></div></div><div class="ppl">` +
      C.map(c => `<section><h3>${nm(c[0])}</h3>${P.map(I => { const L = I[3][c[0]] || [], W = did(c[0], I[0]); return `<div class="pi"><b class="pl">${esc(I[4])}</b><div>${L.length ? ul(L) : '<p class="nn">Nothing found</p>'}${W.length ? `<details><summary>What they’ve done</summary>${dl(W)}</details>` : ""}</div></div>`; }).join("")}</section>`).join("") + "</div>";
  }
  const web = k => { const w = D.w[k]; if (!w) return ""; const T = D.i.map(I => [I, w[I[0]]]).sort((a, b) => b[1] - a[1]).slice(0, 4); return `<div class="wb"><h3>What their website talks about most</h3>${T.map(([I, p]) => `<div><span>${esc(I[4])}</span><i><s style="width:${p / T[0][1] * 100}%"></s></i><b>${p}%</b></div>`).join("")}</div>`; };
  function person(k){
    const c = N[k], two = vs && vs !== k, col = (x, I) => `<div>${I[3][x] ? ul(I[3][x]) : '<p class="nn">Nothing found</p>'}</div>`, L = D.i.filter(I => I[3][k] || (two && I[3][vs])), no = D.i.filter(I => !L.includes(I));
    return back("All candidates") + `<div class="ph"><div><h2 tabindex="-1">${nm(k)}</h2><p>${esc(c[2])}. ${c[3] ? `<a href="${esc(c[3])}" target="_blank" rel="noopener">Campaign site</a>` : "We didn’t find a campaign site."}</p></div><label class="vs"><span>Compare with</span><select id="vs"><option value="">No one</option>${C.filter(x => x[0] !== k).map(x => `<option translate="no" value="${x[0]}"${x[0] === vs ? " selected" : ""}>${esc(x[1])}</option>`).join("")}</select></label></div>` +
      (two ? `<div class="hd"><b>${nm(k)}</b><b>${nm(vs)}</b></div>` : "") + `<div class="top${two ? " two" : ""}"><div class="dn"><h3>What they’ve done</h3>${dl(did(k))}</div>${two ? `<div class="dn"><h3>What they’ve done</h3>${dl(did(vs))}</div>${web(k) || "<div></div>"}${web(vs)}` : web(k)}</div><h3 class="sy">What they say</h3>` +
      `<div class="iss${two ? " two" : ""}">${L.map(I => `<section><h3>${ic(I)}${esc(I[1])}</h3>${col(k, I)}${two ? col(vs, I) : ""}</section>`).join("")}</div>${no.length ? `<p class="none">We found nothing on ${list(no.map(I => esc(I[4].toLowerCase().replace("cta", "the CTA"))))}.</p>` : ""}`;
  }
  function draw(focus){
    const ph = PH.matches, cur = v === "c" ? at || (ph ? null : C[0][0]) : null, P = (v === "i" ? (picks.length || ph ? picks : [D.i[0][0]]) : []).map(k => J[k]), show = v === "c" ? !!cur : P.length && (!ph || open), M = $("mm");
    $("by").querySelectorAll("button").forEach(b => b.setAttribute("aria-pressed", b.dataset.v === v)); M.dataset.v = v; M.classList.toggle("open", ph && !!show);
    $("rail").innerHTML = v === "i" ? `<p class="hint">Pick up to three</p>` + D.i.map(I => { const on = P.includes(I); return `<button type="button" data-k="${I[0]}" aria-pressed="${on}">${ic(I)}<b>${esc(I[4])}</b><svg viewBox="0 0 16 16" aria-hidden="true"><path d="M3 8.5 6.5 12 13 4.5"/></svg></button>`; }).join("") + (ph ? `<button type="button" class="sc-btn primary" id="see"${P.length ? "" : " disabled"}>${P.length ? `See all 14 on ${P.length === 1 ? esc(P[0][4].replace(/^(?!CTA)./, c => c.toLowerCase())) : `these ${P.length} issues`}` : "Pick an issue"}</button>` : "") :
      C.map(c => `<button type="button" data-k="${c[0]}"${c[0] === cur ? ' aria-current="true"' : ""}><b>${nm(c[0])}</b><span>${esc(c[2])}</span></button>`).join("");
    $("rail").querySelectorAll("button[data-k]").forEach(b => b.onclick = () => v === "i" ? pick(b.dataset.k, P) : go("c", b.dataset.k, 1)); if ($("see")) $("see").onclick = () => { open = true; draw(1); };
    const p = $("pane"); p.innerHTML = !show ? "" : v === "c" ? person(cur) : P.length > 1 ? several(P) : issue(P[0]);
    p.querySelectorAll(".tx").forEach(b => b.onclick = () => go("c", b.dataset.c, 1)); const k = $("bk"), s = $("vs"); if (k) k.onclick = () => { if (v === "i"){ open = false; draw(1); } else go("c", null, 1); }; if (s) s.onchange = () => { vs = s.value; draw(); $("vs").focus({preventScroll: true}); };
    if (focus){ const h = p.querySelector("h2"); if (h) h.focus({preventScroll: true}); const y = $("mm").getBoundingClientRect().top; if (y < 60 || ph) scrollTo({top: scrollY + y - 74, behavior: "auto"}); }
  }
  const hash = () => { const h = v === "c" ? at : picks.join(","); try { history.replaceState(null, "", h ? "#" + h : location.pathname + location.search); } catch (e) {} };
  function pick(k, P){ const on = P.map(I => I[0]); picks = on.includes(k) ? on.filter(x => x !== k) : on.concat(k).slice(-3); if (!picks.length && !PH.matches) picks = [k]; hash(); const f = document.activeElement && document.activeElement.dataset.k; draw(); if (f){ const b = $("rail").querySelector(`[data-k="${f}"]`); if (b) b.focus({preventScroll: true}); } }
  function go(a, k, focus){ if (a !== v) vs = ""; v = a; at = k; open = false; hash(); draw(focus); }
  $("by").querySelectorAll("button").forEach(b => b.onclick = () => go(b.dataset.v, null));
  const h = decodeURIComponent(location.hash.replace(/^#(i-)?/, "")); if (N[h]){ v = "c"; at = h; } else { picks = h.split(",").filter(k => J[k]).slice(0, 3); open = !!picks.length; }
  PH.addEventListener("change", () => draw()); draw(); if ((at || picks.length)) addEventListener("load", () => $("mm").scrollIntoView());
})();
