/* Your ballot: an address (or a ward, or your location) → who's running for alderperson and police district council, the ward's own record, and the questions that ward or precinct gets.
   Everything is matched on the device; nothing typed is sent. */
(function(){
  const D = JSON.parse(document.getElementById("bd").textContent), $ = id => document.getElementById(id), esc = t => String(t).replace(/[&<>"]/g, c => ({"&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;"}[c])), num = n => (+n).toLocaleString("en-US");
  const hint = t => { $("vh").textContent = t || ""; }, cache = {}, load = u => cache[u] || (cache[u] = fetch(u).then(r => { if (!r.ok) throw 0; return r.json(); }));
  const inRing = (x, y, R) => { let c = false; for (let i = 0, j = R.length - 1; i < R.length; j = i++){ const [xi, yi] = R[i], [xj, yj] = R[j]; if ((yi > y) !== (yj > y) && x < (xj - xi) * (y - yi) / (yj - yi) + xi) c = !c; } return c; };
  const inside = (x, y, P) => P.some(p => inRing(x, y, p[0]) && !p.slice(1).some(h => inRing(x, y, h)));
  const names = (L, now) => `<ol class="nm in${L.length < 3 ? " n1" : ""}">${L.map(([n, c], i) => `<li><span translate="no">${esc(n)}</span>${i === now ? "<em>Incumbent</em>" : ""}${c ? "<em>Challenged</em>" : ""}</li>`).join("")}</ol>`;
  const sub = (k, t) => { $("s-" + k).textContent = t; };      // the line under a race's name in the list
  function ward(n){
    const [L, now, last, homes, zon, st] = D.w[n];
    $("ba").innerHTML = names(L, now) + (now < 0 ? `<p class="nt">The current alderperson isn’t running.</p>` : "") +
      `<h3>What’s happened in the ward</h3><ul class="wf in"><li><b>${num(homes)}</b><span>homes permitted since 2023</span></li><li><b>${num(zon)}</b><span>zoning changes since May 2023</span></li><li><b>$${(st / 1e6).toFixed(1)}M</b><span>committed to its streets in 2026</span></li></ul><p class="mo"><a href="/wards/#${n}">See the ward’s record</a></p>`;
    sub("alder", L.length === 1 ? `Ward ${n}: one person is running` : `Ward ${n}: pick 1 of ${L.length}`); $("b-alder").open = true;
    if ($("vw").value !== String(n)) $("vw").value = n;
  }
  function police(k){ sub("police", k ? `District ${k}: pick up to 3 of ${D.p[k].length}` : "Add your address to see who’s running"); $("b-police").open = !!k; $("bp").innerHTML = k ? names(D.p[k], -1) + (D.p[k].length < 4 ? `<p class="nt">${["", "One person is", "Two people are", "Three people are"][D.p[k].length]} running for three seats.</p>` : "") : `<p class="nt">Add your address to see who’s running in your police district.</p>`; }
  function asks(w, pre){      // pre = precincts at this spot, or null when only the ward is known
    const here = [], maybe = [];
    D.q.forEach(q => { const at = q[2], all = !Object.keys(at).length; if (all) here.push(q); else if (w && w in at){ if (at[w] === null || (pre && at[w].includes(pre))) here.push(q); else if (!pre && pre !== 0) maybe.push(q); } });
    const li = (q, m) => `<li><b>${esc(q[0])}</b>${m ? `<em>Only in some precincts of this ward</em>` : ""}<span><i>Yes:</i> ${esc(q[1])}</span>${q[3].length ? `<a href="${q[3][0]}">${esc(q[3][1])}</a>` : ""}</li>`;
    sub("ask", maybe.length ? `${here.length}, and maybe ${maybe.length} more` : `${here.length} on your ballot`); $("bq").innerHTML = here.map(q => li(q)).join("") + maybe.map(q => li(q, 1)).join("");
  }
  async function spot(lo, la, known){
    hint("Finding your ballot…");
    try {
      const [A, W] = await Promise.all([load("/ballot/areas.json"), load("/wards.json")]);
      const w = (W.find(x => inside(lo, la, x.polys)) || {}).ward || known; if (!w){ hint("That’s outside Chicago."); return; }
      const p = Object.keys(A.police).find(k => inside(lo, la, A.police[k])), pre = Object.keys(A.pre).find(k => k.startsWith(w + "-") && inside(lo, la, A.pre[k]));
      ward(w); police(p); asks(w, pre ? +pre.split("-")[1] : 0); SCVote(lo, la); { const d = document.querySelector("#vo li"); if (d) sub("where", "Nearest: " + d.querySelector("b").textContent + ", " + d.querySelector("em").textContent.replace(" mi", " miles")); } hint("");
      $("me").hidden = false; $("me").innerHTML = `<div class="in"><span>Your ward</span><b>${w}</b></div>${p ? `<div class="in"><span>Police district</span><b>${p}</b></div>` : ""}`;
      history.replaceState(null, "", location.pathname + location.search);
    } catch (e) { hint("Your ballot didn’t load. Refresh to try again."); }
  }
  let hit = false; const box = SCAddr.attach($("va"), $("vs"), p => { hit = true; $("va").value = p.label; if (window.scSetAddr) scSetAddr(p.label); spot(p.lon, p.lat, p.ward); }, hint);
  const go = () => { hint(""); hit = false; return box.pickText().then(() => { if (!hit && !$("vh").textContent) hint("We couldn’t find that street. Try a number and a street name."); }); };
  $("bf").onsubmit = e => { e.preventDefault(); if (!$("va").value.trim()){ $("va").focus(); return; } go(); };
  $("va").addEventListener("input", () => hint(""));
  $("vg").onclick = () => { if (!navigator.geolocation){ hint("Your browser can’t share a location. Type an address."); return; } hint("Finding you…"); navigator.geolocation.getCurrentPosition(p => spot(p.coords.longitude, p.coords.latitude), () => hint("We couldn’t get your location. Type an address.")); };
  const only = n => { ward(n); police(0); asks(n, null); $("me").hidden = false; $("me").innerHTML = `<div class="in"><span>Your ward</span><b>${n}</b></div>`; };
  $("vw").onchange = () => { const n = +$("vw").value; if (n){ $("va").value = ""; hint(""); only(n); history.replaceState(null, "", "#ward-" + n); } };
  document.addEventListener("click", e => { const b = e.target.closest("[data-job]"); if (!b) return; const [t, yes, no, term, S] = D.jobs[b.dataset.job], ul = L => `<ul>${L.map(x => `<li>${esc(x)}</li>`).join("")}</ul>`;
    scInfo(t, `<p><b>In charge of</b></p>${ul(yes)}<p><b>Not in charge of</b></p>${ul(no)}<p><b>Term</b><br>${esc(term)}</p><p>Sources: ${S.map(s => `<a href="${esc(s[1])}"${s[1][0] === "/" ? "" : ' target="_blank" rel="noopener"'}>${esc(s[0])}</a>`).join(", ")}</p>`); });
  { const d = new Date().toLocaleDateString("en-CA", {timeZone: "America/Chicago"}); sub("where", d < "2027-01-21" ? "Early voting starts Jan. 21 downtown" : d < "2027-02-08" ? "Early voting is open downtown" : d < "2027-02-23" ? "Early voting is open in every ward" : d < "2027-02-24" ? "Polls are open today, 6 a.m. to 7 p.m." : "The runoff, if there is one, is April 6"); }
  const open = first => { const e = location.hash.length > 1 && document.querySelector(".sc-rows > " + location.hash.replace(/[^#\w-]/g, "")); if (e){ e.open = true; const go = () => e.scrollIntoView({block: "start", behavior: "instant"}); go(); if (first) addEventListener("load", () => setTimeout(go, 60)); } }; open(true); addEventListener("hashchange", () => open());
  const m = location.hash.match(/^#ward-(\d+)$/); if (m && D.w[m[1]]) only(+m[1]); else { let a = ""; try { a = localStorage.getItem("sc-addr") || ""; } catch (e) {} if (a){ $("va").value = a; go(); } }
  addEventListener("hashchange", () => { const m = location.hash.match(/^#ward-(\d+)$/); if (m && D.w[m[1]]) only(+m[1]); });
})();
