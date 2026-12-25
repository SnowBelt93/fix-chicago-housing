/* The race for mayor: pick an issue and read all 14, or pick a candidate and read every issue (with one other beside them if you like).
   No totals, no match score, no ranking: people are always listed in ballot order. */
(function(){
  const D = JSON.parse(document.getElementById("md").textContent), $ = id => document.getElementById(id), C = D.c, N = Object.fromEntries(C.map(c => [c[0], c])), O = Object.fromEntries(C.map((c, i) => [c[0], i])), PH = matchMedia("(max-width:820px)");
  const esc = t => String(t).replace(/[&<>"]/g, c => ({"&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;"}[c])), nm = k => `<span translate="no">${esc(N[k][1])}</span>`, last = k => { const p = N[k][1].split(" "); return `<span translate="no">${esc(p[p.length - 1])}</span>`; };
  const link = s => `<a class="sl" href="${esc(D.s[s][1])}" target="_blank" rel="noopener">${esc(D.s[s][0])}</a>`, by = a => a.slice().sort((x, y) => O[x[0]] - O[y[0]]), ul = L => `<ul>${L.map(x => `<li>${esc(x[0])} ${link(x[1])}</li>`).join("")}</ul>`;
  const list = a => a.length < 2 ? a.join("") : a.slice(0, -1).join(", ") + (a.length > 2 ? "," : "") + " and " + a[a.length - 1];
  const ic = I => `<img src="/shape/art/icons/${I[5]}.webp" alt="" width="64" height="64">`, back = t => `<button type="button" class="bk" id="bk"><svg viewBox="0 0 10 16" aria-hidden="true"><path d="M8 2 2 8l6 6"/></svg>${t}</button>`;
  let v = "i", at = null, vs = "";

  const yn = q => { const row = (t, L) => `<div><dt>${t}</dt><dd>${L.length ? by(L).map(x => last(x[0])).join(", ") : "<i>No one we found</i>"}</dd></div>`, all = [["Yes", q[3]], ["No", q[4]], ["other", q[5]]];
    return `<div class="yn"><h3>${esc(q[1])}</h3><dl>${row("Yes", q[3])}${row("No", q[4])}${q[5].length ? row("Other", q[5]) : ""}</dl><details><summary>What they said</summary><p>${esc(q[2])}</p>${all.filter(a => a[1].length).map(a => `<ul>${by(a[1]).map(x => `<li><b>${nm(x[0])}${a[0] === "other" ? ":" : `, ${a[0].toLowerCase()}.`}</b> ${esc(x[1])} ${link(x[2])}</li>`).join("")}</ul>`).join("")}<p>We found no answer from anyone not listed.</p></details></div>`; };
  function issue(I){
    const d = I[3], has = C.filter(c => d[c[0]]), no = C.filter(c => !d[c[0]]), Q = D.q.filter(q => q[0] === I[0]);
    return back("All issues") + `<div class="ph">${ic(I)}<div><h2 tabindex="-1">${esc(I[1])}</h2><p>${esc(I[2])}</p></div></div>${Q.length ? `<div class="yns">${Q.map(yn).join("")}</div>` : ""}<h3 class="lh">What each one says<small>Tap a name for more and the links</small></h3><div class="rows">` +
      has.map(c => { const L = d[c[0]]; return `<details class="r"><summary><b>${nm(c[0])}</b><span>${esc(L[0][0])}</span><em>${L.length > 1 ? `${L.length - 1} more` : ""}</em></summary><div>${ul(L)}<button type="button" class="tx" data-c="${c[0]}">Everything from ${last(c[0])}</button></div></details>`; }).join("") +
      `</div>${no.length ? `<p class="none">We found nothing from ${list(no.map(c => last(c[0])))}.</p>` : ""}`;
  }
  function person(k){
    const c = N[k], two = vs && vs !== k, col = (x, I) => `<div>${I[3][x] ? ul(I[3][x]) : '<p class="nn">Nothing found</p>'}</div>`, L = D.i.filter(I => I[3][k] || (two && I[3][vs])), no = D.i.filter(I => !L.includes(I));
    return back("All candidates") + `<div class="ph"><div><h2 tabindex="-1">${nm(k)}</h2><p>${esc(c[2])}. ${c[3] ? `<a href="${esc(c[3])}" target="_blank" rel="noopener">Campaign site</a>` : "We didn’t find a campaign site."}</p></div><label class="vs"><span>Compare with</span><select id="vs"><option value="">No one</option>${C.filter(x => x[0] !== k).map(x => `<option translate="no" value="${x[0]}"${x[0] === vs ? " selected" : ""}>${esc(x[1])}</option>`).join("")}</select></label></div>` +
      (two ? `<div class="hd"><b>${nm(k)}</b><b>${nm(vs)}</b></div>` : "") + `<div class="iss${two ? " two" : ""}">${L.map(I => `<section><h3>${ic(I)}${esc(I[1])}</h3>${col(k, I)}${two ? col(vs, I) : ""}</section>`).join("")}</div>${no.length ? `<p class="none">We found nothing on ${list(no.map(I => esc(I[4].toLowerCase().replace("cta", "the CTA"))))}.</p>` : ""}`;
  }
  function draw(focus){
    $("by").querySelectorAll("button").forEach(b => b.setAttribute("aria-pressed", b.dataset.v === v)); const cur = at || (PH.matches ? null : v === "i" ? D.i[0][0] : C[0][0]);
    $("mm").dataset.v = v; $("mm").classList.toggle("open", !!at);
    $("rail").innerHTML = v === "i" ? D.i.map(I => `<button type="button" data-k="${I[0]}"${I[0] === cur ? ' aria-current="true"' : ""}>${ic(I)}<b>${esc(I[4])}</b></button>`).join("") : C.map(c => `<button type="button" data-k="${c[0]}"${c[0] === cur ? ' aria-current="true"' : ""}><b>${nm(c[0])}</b><span>${esc(c[2])}</span></button>`).join("");
    $("rail").querySelectorAll("button").forEach(b => b.onclick = () => go(v, b.dataset.k, 1));
    const p = $("pane"); p.innerHTML = !cur ? "" : v === "i" ? issue(D.i.find(I => I[0] === cur)) : person(cur);
    p.querySelectorAll(".tx").forEach(b => b.onclick = () => go("c", b.dataset.c, 1)); const k = $("bk"), s = $("vs"); if (k) k.onclick = () => go(v, null, 1); if (s) s.onchange = () => { vs = s.value; draw(); $("vs").focus({preventScroll: true}); };
    if (focus){ const h = p.querySelector("h2"); if (h) h.focus({preventScroll: true}); const y = $("mm").getBoundingClientRect().top; if (y < 60 || PH.matches) scrollTo({top: scrollY + y - 74, behavior: "auto"}); }
  }
  function go(a, k, focus){ if (a !== v) vs = ""; v = a; at = k; try { history.replaceState(null, "", k ? "#" + k : location.pathname); } catch (e) {} draw(focus); }
  $("by").querySelectorAll("button").forEach(b => b.onclick = () => go(b.dataset.v, null));
  const h = location.hash.replace(/^#(i-)?/, ""); if (N[h]){ v = "c"; at = h; } else if (D.i.some(I => I[0] === h)) at = h;
  PH.addEventListener("change", () => draw()); draw(); if (at && PH.matches) addEventListener("load", () => $("mm").scrollIntoView());
})();
