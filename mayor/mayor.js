/* The race for mayor: seven questions, the issues, and side by side. Everything runs in the browser; answers are kept on this device only.
   No totals, no match score, no ranking: people are always listed in ballot order. */
(function(){
  const D = JSON.parse(document.getElementById("md").textContent), $ = id => document.getElementById(id), C = D.c, N = Object.fromEntries(C.map(c => [c[0], c[1]])), O = Object.fromEntries(C.map((c, i) => [c[0], i]));
  const esc = t => String(t).replace(/[&<>"]/g, c => ({"&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;"}[c]));
  const nm = k => `<span translate="no">${esc(N[k])}</span>`, link = s => `<a class="sl" href="${esc(D.s[s][1])}" target="_blank" rel="noopener">${esc(D.s[s][0])}</a>`;
  const list = a => a.length < 2 ? a.join("") : a.slice(0, -1).join(", ") + " and " + a[a.length - 1], by = a => a.slice().sort((x, y) => O[x[0]] - O[y[0]]);
  let A = {}; try { A = JSON.parse(localStorage.getItem("sc-mayor") || "{}"); } catch (e) {}
  const keep = () => { try { localStorage.setItem("sc-mayor", JSON.stringify(A)); } catch (e) {} };

  /* ---- what you think ---- */
  let at = D.q.findIndex(q => !A[q[0]]); if (at < 0) at = D.q.length;
  const SAY = {y: "Yes", n: "No", u: "Not sure"};
  function col(t, L, mine){ return `<div class="col${mine ? " mine" : ""}"><h4>${t}<small>${L.length || ""}</small></h4>${L.length ? "<ul>" + by(L).map((x, i) => `<li style="animation-delay:${i * 45}ms"><b>${nm(x[0])}</b>${esc(x[1])} ${link(x[2])}</li>`).join("") + "</ul>" : "<p>We found no one who has said no.</p>"}</div>`; }
  function quiz(focus){
    const dots = `<div class="dots" role="group" aria-label="Questions">${D.q.map((q, i) => `<button type="button" data-i="${i}" aria-label="Question ${i + 1}: ${esc(q[1])}"${A[q[0]] ? ' class="done"' : ""}${i === at ? ' aria-current="step"' : ""}></button>`).join("")}</div>`;
    let h = "";
    if (at >= D.q.length){
      h = `<div class="q"><h3 tabindex="-1">Your answers, and who said the same</h3><p>This lists who has taken your side on each question. It doesn’t add up to a pick: these are seven questions out of hundreds, and some candidates haven’t answered them.</p><div class="rec">${D.q.map(q => { const a = A[q[0]], s = a === "y" ? q[3] : a === "n" ? q[4] : null; return `<div><b>${esc(q[1])}</b><em>${a ? SAY[a] : "Skipped"}</em><span>${!s ? "" : s.length ? list(by(s).map(x => nm(x[0]))) : "<small>We found no one who has said this.</small>"}</span></div>`; }).join("")}</div><div class="nx"><button type="button" class="sc-btn" id="again">Start again</button><a class="sc-btn primary" href="#issues">See every issue</a></div></div>`;
    } else {
      const q = D.q[at], a = A[q[0]], said = new Set([...q[3], ...q[4], ...q[5]].map(x => x[0])), nf = C.filter(c => !said.has(c[0])).map(c => nm(c[0]));
      h = `<div class="q"><h3 tabindex="-1">${esc(q[1])}</h3><p>${esc(q[2])}</p><div class="ans" role="group" aria-label="Your answer">${Object.entries(SAY).map(([k, t]) => `<button type="button" data-a="${k}" aria-pressed="${a === k}">${t}</button>`).join("")}</div>` + (a ? `<div class="cols">${col("Yes", q[3], a === "y")}${col("No", q[4], a === "n")}</div>${q[5].length ? `<div class="oth"><h4>Said something else</h4><ul>${by(q[5]).map(x => `<li><b>${nm(x[0])}:</b> ${esc(x[1])} ${link(x[2])}</li>`).join("")}</ul></div>` : ""}<p class="nf">We found no answer from ${list(nf)}.</p><div class="nx"><button type="button" class="sc-btn primary" id="next">${at < D.q.length - 1 ? "Next question" : "See your answers"}</button></div>` : "") + "</div>";
    }
    const b = $("quiz"); b.innerHTML = dots + h;
    b.querySelectorAll(".dots button").forEach(x => x.onclick = () => { at = +x.dataset.i; quiz(1); });
    b.querySelectorAll("[data-a]").forEach(x => x.onclick = () => { A[D.q[at][0]] = x.dataset.a; keep(); quiz(); b.querySelector(`[data-a="${x.dataset.a}"]`).focus({preventScroll: true}); });
    const n = $("next"), g = $("again"); if (n) n.onclick = () => { at++; quiz(1); }; if (g) g.onclick = () => { A = {}; keep(); at = 0; quiz(1); };
    if (focus){ const t = b.querySelector("h3"); t.style.outline = "none"; t.focus({preventScroll: true}); const y = $("you").getBoundingClientRect().top; if (y < 60) scrollTo({top: scrollY + y - 76, behavior: matchMedia("(prefers-reduced-motion:reduce)").matches ? "auto" : "smooth"}); }
  }

  /* ---- by issue ---- */
  let is = (location.hash.match(/^#i-(\w+)/) || [])[1]; if (!D.i.some(x => x[0] === is)) is = D.i[0][0]; let hid = false;
  const seen = new Set(), li = (x, l) => `<li>${esc(x[0])}${l ? " " + link(x[1]) : ""}</li>`;
  function issues(){
    $("isc").innerHTML = D.i.map(x => `<button type="button" aria-pressed="${x[0] === is}" data-k="${x[0]}">${esc(x[1])}</button>`).join("");
    const I = D.i.find(x => x[0] === is), d = I[3]; $("can").textContent = I[2];
    let L = C.filter(c => d[c[0]]).map(c => c[0]); if (hid) L = L.map(k => [k, [...(k + is)].reduce((a, c) => (a * 31 + c.charCodeAt(0)) % 9973, 7)]).sort((a, b) => a[1] - b[1]).map(x => x[0]);   // names hidden: shuffled, so ballot order doesn't give them away
    $("ps").innerHTML = L.map((k, i) => { const open = !hid || seen.has(k + is); return `<article style="animation-delay:${i * 25}ms"><h3>${open ? nm(k) : `<button type="button" class="rv" data-r="${k}">Who said this?</button>`}</h3><ul>${d[k].map(x => li(x, open)).join("")}</ul></article>`; }).join("");
    const no = C.filter(c => !d[c[0]]).map(c => nm(c[0])); $("none").innerHTML = no.length ? `We found no position from ${list(no)}.` : "";
    $("isc").querySelectorAll("button").forEach(b => b.onclick = () => { is = b.dataset.k; try { history.replaceState(null, "", "#i-" + is); } catch (e) {} issues(); $("isc").querySelector(`[data-k="${is}"]`).focus({preventScroll: true}); });
    $("ps").querySelectorAll(".rv").forEach(b => b.onclick = () => { const k = b.dataset.r; seen.add(k + is); const a = b.closest("article"); a.querySelector("h3").innerHTML = nm(k); a.querySelector("ul").innerHTML = d[k].map(x => li(x, 1)).join(""); });
  }
  $("hide").onclick = () => { hid = !hid; seen.clear(); $("hide").setAttribute("aria-checked", hid); issues(); };

  /* ---- side by side ---- */
  const W = ["", "", ""];
  function side(){
    $("pick").innerHTML = W.map((w, i) => `<select aria-label="Candidate ${i + 1}" data-i="${i}"><option value="">${i < 2 ? "Pick someone" : "Add a third"}</option>${C.map(c => `<option translate="no" value="${c[0]}"${c[0] === w ? " selected" : ""}${W.includes(c[0]) && c[0] !== w ? " disabled" : ""}>${esc(c[1])}</option>`).join("")}</select>`).join("");
    $("pick").querySelectorAll("select").forEach(s => s.onchange = () => { W[+s.dataset.i] = s.value; side(); $("pick").querySelectorAll("select")[+s.dataset.i].focus(); });
    $("sbs").innerHTML = !W.some(Boolean) ? "" : D.i.map(I => `<div class="row"><h3>${esc(I[1])}</h3>${W.map(w => `<div>${!w ? "" : I[3][w] ? "<ul>" + I[3][w].map(x => li(x, 1)).join("") + "</ul>" : '<p class="nn">We found nothing</p>'}</div>`).join("")}</div>`).join("");
  }
  quiz(); issues(); side();
  if (/^#i-/.test(location.hash)) addEventListener("load", () => $("issues").scrollIntoView());
})();
