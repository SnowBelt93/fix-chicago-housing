/* The race for mayor. /mayor/ is a guide: the 14, the race in brief, then one list that opens (compare, polls, endorsements, money drawn by flow.js) or leads to the debates and Your ballot.
   Two views open in its place: two or three people side by side (#kelly+quigley), all 14 on one issue (#housing).
   /mayor/kelly/: one person's own page. If their campaign sent us a plan and it's been published, it goes on top (campaign/plan.js, /api/camps).
   /mayor/money/: look up who gave (#hall opens the givers that deal with City Hall, #two the ones that backed two or more).
   No match score, no ranking of people: ballot order, except where money or a count is sorted largest first. */
(function(){
  const D = JSON.parse(document.getElementById("md").textContent), $ = id => document.getElementById(id), C = D.c, N = Object.fromEntries(C.map(c => [c[0], c])), CALM = matchMedia("(prefers-reduced-motion: reduce)").matches;
  const esc = t => String(t).replace(/[&<>"]/g, c => ({"&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;"}[c])), nm = k => `<span translate="no">${esc(N[k][1])}</span>`, lname = k => N[k][1].split(" ").pop(), last = k => `<span translate="no">${esc(lname(k))}</span>`;
  const glue = (txt, tail) => { if (!tail) return esc(txt); const w = String(txt).split(" "), z = w.pop(); return esc(w.join(" ")) + ` <span class="nb">${esc(z)}${tail}</span>`; };
  const arrow = (u, t) => `<a class="sl" href="${esc(u)}" target="_blank" rel="noopener" title="${esc(t)}" aria-label="Source: ${esc(t)}"><svg viewBox="0 0 12 12" aria-hidden="true"><path d="M4 2.5h5.5V8M9.5 2.5l-7 7"/></svg></a>`, link = s => (s ? s.split(" ") : []).map(s => arrow(D.s[s][1], D.s[s][0])).join("");
  const list = a => a.length < 2 ? a.join("") : a.slice(0, -1).join(", ") + (a.length > 2 ? "," : "") + " and " + a[a.length - 1], ul = L => `<ul>${L.map(x => `<li>${glue(x[0], link(x[1]))}</li>`).join("")}</ul>`;
  const pic = (k, z) => D.ph ? `<img class="pf" src="/mayor/photos/${k}.webp" alt="" width="${z}" height="${z}" loading="lazy">` : "", icon = f => `<img src="/shape/art/icons/${f}.webp" alt="" width="64" height="64">`;      // photos show only when all 14 are in mayor/photos/, so no one is the odd one out
  const rise = (L, d) => { if (!CALM) L.forEach((e, i) => i < 12 && e.animate([{opacity: 0, transform: "translateY(10px)"}, {opacity: 1, transform: "none"}], {duration: 300, delay: i * (d || 35), easing: "cubic-bezier(.2,.7,.2,1)", fill: "backwards"})); };

  /* ---- campaign money, used on both pages ---- */
  const K = [["All money"], ["$150 or less", "Gifts of $150 or less"], ["Bigger gifts", "Bigger gifts from people"], ["Unions", "Unions"], ["Businesses", "Businesses and their groups"], ["Own money", "Own money, family and loans"], ["Other", "Politicians, parties and other funds"]], CK = {3: "un", 4: "bz", 6: "ot"};
  const usd = v => v >= 999500 ? `$${(v / 1e6).toFixed(1).replace(/\.0$/, "")} million` : "$" + (v >= 1e4 ? Math.round(v / 1000) * 1000 : Math.round(v)).toLocaleString("en-US"), pct = u => u > 0 && u < .01 ? "under 1%" : Math.round(u * 100) + "%", tot = k => D.f[k].reduce((a, b) => a + b, 0), amt = (k, i) => i ? D.f[k][i - 1] : tot(k), sum = o => Object.values(o).reduce((a, b) => a + b, 0);
  const WK = {"Business executives & owners (industry unspecified)": "Business owners and executives", "Not employed / homemaker / student": "Not working or in school", "Self-employed (unspecified)": "Self-employed", "Other / unclassified": "Other work", "Not reported": "Didn’t say", "Retired": "Retired", "Law": "Legal work"}, wk = t => WK[t] || t.replace(/ & /g, " and "), li = (t, v, cls) => `<li${cls ? ` class="${cls}"` : ""}><span${cls === "org" ? ' translate="no"' : ""}>${esc(t)}</span><b>${usd(v)}</b></li>`;
  /* everyone behind one kind of one person's money */
  function givers(k, i){
    const t = amt(k, i); if (i === 1) return `<p class="gp">Campaigns report these as one sum, with no names.</p>`;
    if (i === 2){ const W = Object.entries(D.w[k]), said = W.filter(x => x[0] !== "Not reported").sort((a, b) => b[1] - a[1]), P = D.p[k], s = sum(P), n = D.n[k].pe || 0, top = said.slice(0, 6), rest = said.slice(6).reduce((a, x) => a + x[1], 0) , un = D.w[k]["Not reported"] || 0;
      return `<p class="gp">${n.toLocaleString("en-US")} ${n === 1 ? "person" : "people"}, ${pct((P.Chicago || 0) / s)} of it from Chicago. By line of work:</p><ul class="fl g">${top.map(x => li(wk(x[0]), x[1])).join("")}${rest >= 1 ? li("Other work", rest) : ""}${un >= 1 ? li("Didn’t say", un, "dim") : ""}</ul>`; }
    if (i === 5) return `<ul class="fl g">${Object.entries(D.o[k]).map(([n, v]) => n === "self" ? li("The candidate or their family", v) : n === "?" ? li("Loans from other people", v) : n === "?biz" ? li("Loans from a business", v) : `<li class="org"><span>Loan from <span translate="no">${esc(n)}</span></span><b>${usd(v)}</b></li>`).join("")}</ul>`;
    const G = D.g.filter(g => g[0] === i && g[2][k] > 0).sort((a, b) => b[2][k] - a[2][k]), top = G.slice(0, 10), u = i === 4 ? D.u[k] || 0 : 0, mv = i === 6 && k === "quigley" ? t - G.reduce((a, g) => a + g[2][k], 0) : 0, big = mv > 5e5, rest = t - top.reduce((a, g) => a + g[2][k], 0) - u - (big ? mv : 0);
    return `<ul class="fl g">${big ? li("His own fund for Congress", mv) : ""}${top.map(g => li(g[1], g[2][k], "org")).join("")}${rest >= 1 ? li(top.length ? "Everyone else" : "Small givers", rest, "dim") : ""}${u >= 1 ? li("Named after a person or family", u, "dim") : ""}</ul>`;
  }
  function split(k){                                    // one person's money by kind, each kind opening into the givers
    const t = tot(k);
    return `<div class="kd">${K.slice(1).map((x, i) => [x[1], D.f[k][i], i + 1]).filter(x => x[1] >= 1).sort((a, b) => b[1] - a[1]).map(x => `<details><summary><span>${x[0]}</span><b>${usd(x[1])}</b><small>${pct(x[1] / t).replace("under ", "&lt;")}</small></summary>${givers(k, x[2])}</details>`).join("")}</div>`;
  }

  /* ---- /mayor/money/: one kind of money at a time. Who gave it, by candidate, or as a share of theirs. Largest first ---- */
  if ($("fk")) (function(){
    const box = $("frs"), who = $("fw"), rows = {}, inside = k => kind ? givers(k, kind) : split(k); let kind = 0, mode = "w", want = "w", more = false, flt = 0;      // flt, in Who gave: 0 everyone, 1 gave to two or more, 2 deals with City Hall
    const chev = `<svg viewBox="0 0 16 16" aria-hidden="true"><path d="m4 6 4 4 4-4"/></svg>`;
    C.forEach(c => { const k = c[0], d = document.createElement("details"); d.className = "fr"; d.innerHTML = `<summary><b>${pic(k, 30)}${nm(k)}${chev}</b><span class="fb"><i></i></span><em></em></summary><div class="fi"></div>`; rows[k] = d; box.appendChild(d); });
    /* the givers themselves, across all 14 */
    const gave = o => Object.entries(o).filter(x => x[1] >= 1).sort((a, b) => b[1] - a[1]), pool = () => D.g.filter(g => !kind || g[0] === kind);
    function board(){
      const to = o => { const E = gave(o), S = (flt === 1 ? E : E.slice(0, 3)).map(x => `${last(x[0])} ${usd(x[1])}`); return "To " + (flt === 1 ? list(S) : S.join(", ") + (E.length > 3 ? ` and ${E.length - 3} more` : "")); };
      let G; if (kind === 2){ const W = {}; C.forEach(c => Object.entries(D.w[c[0]]).forEach(([n, v]) => { const g = W[n] = W[n] || [2, wk(n), {}]; g[2][c[0]] = v; })); G = Object.values(W).filter(g => g[1] !== "Didn’t say"); } else G = pool().filter(g => !flt || (flt === 1 ? gave(g[2]).length > 1 : D.h[g[1]]));
      G = G.map(g => [...g, sum(g[2])]).sort((a, b) => b[3] - a[3]); const N = more ? flt ? 999 : 40 : 12, M = G[0][3];
      who.innerHTML = G.slice(0, N).map(g => `<details class="wg"${flt === 1 ? " open" : ""}><summary><b${kind === 2 ? "" : ' translate="no"'}>${esc(g[1])}</b><span class="fb"><i style="width:${Math.max(.6, 100 * g[3] / M)}%"></i></span><em>${usd(g[3])}</em>${flt === 2 ? `<small class="hl">${esc(D.h[g[1]][1])}</small>` : ""}</summary><small>${to(g[2])}</small></details>`).join("") + (G.length > N && !more ? `<button type="button" class="tx" id="fmo">Show ${flt ? "all " + G.length : Math.min(40, G.length) - N + " more"}</button>` : ""); if ($("fmo")) $("fmo").onclick = () => { more = true; board(); };
      return G;
    }
    function say(R, G){
      const [a] = R, s = R.reduce((n, k) => n + amt(k, kind), 0), all = C.reduce((n, c) => n + tot(c[0]), 0), top = amt(a, kind);
      if (mode === "w" && flt){ const A = pool(), what = {0: "givers", 3: "unions", 4: "businesses", 6: "groups"}[kind], cash = L => L.reduce((n, g) => n + sum(g[2]), 0), un = G.filter(g => D.h[g[1]] && D.h[g[1]][0].includes("u")).length;
        return flt === 1 ? `<b>${G.length} of the ${A.length} named ${what} gave to two or more people.</b> They gave ${pct(cash(G) / cash(A))} of the money from named ${what}.` : `<b>${G.length} of the ${A.length} named ${what} also ${G.length === 1 ? "deals" : "deal"} with City Hall.</b>${un ? ` ${un} are unions with city workers. Most of their contracts run out on June 30, 2027, weeks after the next mayor takes office.${arrow(D.ce, "WTTW on the city’s union contracts")}` : ""}`; }
      if (mode === "w" && kind !== 2) return "";      // the first row already says it
      if (mode === "w") return kind === 2 ? `<b>${esc(G[0][1])} gave the most of any line of work, ${usd(G[0][3])}.</b> We don’t name private people.` : `<b><span translate="no">${esc(G[0][1])}</span> gave the most, ${usd(G[0][3])}.</b>`;
      if (!kind) return top > all - top ? `<b>${nm(a)} has raised ${usd(top)},</b> more than the other ${C.length - 1} combined.` : `<b>${nm(a)} has raised the most, ${usd(top)}.</b>`;
      if (mode === "s"){ const p = pct(amt(a, kind) / tot(a)), T = R.filter(k => pct(amt(k, kind) / tot(k)) === p); return `<b>${esc(K[kind][1])}: ${p} of ${T.length > 1 ? list(T.map(k => nm(k) + "’s")) + " money" : nm(a) + "’s " + usd(tot(a))},</b> the largest share.`; }
      return `<b>${esc(K[kind][1])}: ${usd(s)}, ${pct(s / all)} of all the money.</b> ${[, "Gifts since Oct. 1 aren’t reported yet.", "", "", "", "", ""][kind] || ""}`;
    }
    function show(move){
      const can = {d: true, s: !!kind, w: ![1, 5].includes(kind)}; mode = can[want] ? want : "d"; const w = mode === "w"; if (kind === 2) flt = 0; $("ff").hidden = !w || kind === 2; $("ff").querySelectorAll("button").forEach((b, i) => { b.setAttribute("aria-pressed", i === flt); b.hidden = i === 2 && kind && !pool().some(g => D.h[g[1]]); });
      const was = Object.fromEntries(C.map(c => [c[0], rows[c[0]].getBoundingClientRect().top])), hid = Object.fromEntries(C.map(c => [c[0], rows[c[0]].hidden || box.hidden])), share = mode === "s", val = k => share ? amt(k, kind) / tot(k) : amt(k, kind);
      const R = C.map(c => c[0]).filter(k => amt(k, kind) >= 1).sort((a, b) => val(b) - val(a)), no = C.map(c => c[0]).filter(k => !R.includes(k)), M = share ? 1 : val(R[0]);
      $("fk").querySelectorAll("button").forEach((b, i) => b.setAttribute("aria-pressed", i === kind)); $("ffw").hidden = $("ff").hidden; { const on = [kind ? K[kind][0] : "", w && flt ? $("ff").children[flt].textContent : ""].filter(Boolean); $("fol").textContent = on.length ? on.map(t => window.scTr ? scTr(t) : t).join(", ") : window.scTr ? scTr("Filter") : "Filter"; $("fo").classList.toggle("on", on.length > 0); } $("fm").querySelectorAll("button").forEach(b => { b.setAttribute("aria-pressed", b.dataset.v === mode); b.hidden = !can[b.dataset.v]; }); $("fm").hidden = !can.s && !can.w;
      box.hidden = w; who.hidden = !w; const G = w ? board() : null; $("fs").innerHTML = say(R, G); $("fs").hidden = !$("fs").textContent; $("fz").innerHTML = w && flt === 2 ? "A gift next to a contract doesn’t show that one led to the other." : !w && no.length ? `None reported: ${list(no.map(last))}.` : ""; if (w){ if (move && !CALM) who.querySelectorAll(".wg").forEach((e, i) => e.animate([{opacity: 0, transform: "translateY(8px)"}, {opacity: 1, transform: "none"}], {duration: 260, delay: i * 22, easing: "ease-out", fill: "backwards"})); return; }
      R.forEach(k => { const d = rows[k]; d.hidden = false; box.appendChild(d); d.querySelector("em").textContent = share ? pct(val(k)) : usd(val(k)); d.querySelector("i").style.width = Math.max(.6, 100 * val(k) / M) + "%"; if (d.dataset.k !== "" + kind){ d.dataset.k = kind; d.querySelector(".fi").innerHTML = inside(k); } }); no.forEach(k => { rows[k].hidden = true; rows[k].open = false; });
      if (move && !CALM) R.forEach(k => { const d = rows[k], y = was[k] - d.getBoundingClientRect().top; hid[k] ? d.animate([{opacity: 0}, {opacity: 1}], {duration: 350}) : Math.abs(y) > 2 && d.animate([{transform: `translateY(${y}px)`}, {transform: "none"}], {duration: 480, easing: "cubic-bezier(.3,.7,.25,1)"}); });
    }
    $("ff").innerHTML = ["Everyone", "Gave to two or more", "Deals with City Hall"].map(t => `<button type="button">${t}</button>`).join(""); $("ff").querySelectorAll("button").forEach((b, i) => b.onclick = () => { flt = i; more = false; show(true); });
    $("fo").onclick = () => { const o = $("fp").hidden; $("fp").hidden = !o; $("fo").setAttribute("aria-expanded", o); };
    $("fk").innerHTML = K.map(k => `<button type="button" data-i="Givers: ${esc(k[0])}">${esc(k[0])}</button>`).join(""); $("fk").querySelectorAll("button").forEach((b, i) => b.onclick = () => { kind = i; more = false; show(true); }); $("fm").querySelectorAll("button").forEach(b => b.onclick = () => { want = b.dataset.v; more = false; show(true); });
    const hg = $("hallgo"); if (hg) hg.onclick = () => { kind = 0; flt = 2; want = "w"; more = false; show(true); scrollTo({top: $("gave").getBoundingClientRect().top + scrollY - 80, behavior: CALM ? "auto" : "smooth"}); };
    flt = {"#two": 1, "#hall": 2}[location.hash] || 0; show(); if (!CALM && "IntersectionObserver" in window){ box.classList.add("wait"); const o = new IntersectionObserver(e => { if (e[0].isIntersecting){ o.disconnect(); box.classList.remove("wait"); } }, {threshold: .05}); o.observe(box); }
  })();

  /* ---- /mayor/money/: what's left, what's been spent, what's owed. One bar a person, largest first ---- */
  if ($("spent")) (function(){
    const box = $("sr"), M = D.m, IX = {left: 0, spent: 1, owes: 2}, rows = {}, all = C.map(c => c[0]);
    all.forEach(k => { const d = document.createElement("div"); d.className = "srow"; d.innerHTML = `<a href="/mayor/${k}/#money">${last(k)}</a><span class="fb"><i></i></span><em></em>`; rows[k] = d; box.appendChild(d); });
    function show(w, move){
      const i = IX[w], v = k => M[k][i], R = all.filter(k => v(k) >= 1).sort((a, b) => v(b) - v(a)), no = all.filter(k => v(k) < 1), a = R[0], o = R.slice(1).reduce((n, k) => n + v(k), 0), was = {}; all.forEach(k => { if (!rows[k].hidden) was[k] = rows[k].getBoundingClientRect().top; });
      $("sk").querySelectorAll("button").forEach(b => b.setAttribute("aria-pressed", b.dataset.v === w));
      $("sh").innerHTML = w === "left" ? `${last(a)} has ${usd(v(a))} left${v(a) > o ? `. The other ${R.length - 1} have ${usd(o)} between them.` : ", the most of the 14."}` : w === "spent" ? `${last(a)} has spent the most, ${usd(v(a))}. ${last(R[1])} is next with ${usd(v(R[1]))}.` : `${R.length} of the 14 campaigns owe money. ${last(a)}’s owes the most, ${usd(v(a))}.`;
      R.forEach(k => { rows[k].hidden = false; box.appendChild(rows[k]); rows[k].querySelector("i").style.width = Math.max(.6, 100 * v(k) / v(a)) + "%"; rows[k].querySelector("em").textContent = usd(v(k)); }); no.forEach(k => rows[k].hidden = true); $("sz").innerHTML = no.length ? `Nothing owed: ${list(no.map(last))}.` : w === "owes" ? "" : "";
      if (move && !CALM) R.forEach(k => { const y = was[k] - rows[k].getBoundingClientRect().top; k in was ? Math.abs(y) > 2 && rows[k].animate([{transform: `translateY(${y}px)`}, {transform: "none"}], {duration: 480, easing: "cubic-bezier(.3,.7,.25,1)"}) : rows[k].animate([{opacity: 0}, {opacity: 1}], {duration: 350}); });
    }
    $("sk").querySelectorAll("button").forEach(b => b.onclick = () => show(b.dataset.v, true)); show("left"); if (!CALM && "IntersectionObserver" in window){ box.classList.add("wait"); const o = new IntersectionObserver(e => { if (e[0].isIntersecting){ o.disconnect(); box.classList.remove("wait"); } }, {threshold: .1}); o.observe(box); }
  })();

  const ONE = document.body.dataset.who; if (!$("all") && !ONE) return;
  const T = document.title, I = Object.fromEntries(D.i.map(x => [x[0], x])), chevL = `<svg viewBox="0 0 10 16" aria-hidden="true"><path d="M8 2 2 8l6 6"/></svg>`, chevR = `<svg viewBox="0 0 10 16" aria-hidden="true"><path d="m2 2 6 6-6 6"/></svg>`;
  const back = `<button type="button" class="bk">${chevL}<span>Back to the race</span></button>`, side = (h, t, d) => `<a class="${d}" href="#${h}">${d === "pr" ? chevL : chevR}${t}</a>`, extra = (i, k) => D.x[i] && D.x[i][k] ? [D.x[i][k]] : [], plans = (i, k) => (I[i][3][k] || []).concat(extra(i, k)), low = t => t.toLowerCase().replace("cta", "the CTA");

  function land(e, first){      // put e just under the header; on a fresh load, again once the fonts and pictures are in, unless the reader has moved
    let y = null; const go = () => { if (y !== null && Math.abs(scrollY - y) > 2) return; scrollTo({top: e.getBoundingClientRect().top + scrollY - 76, behavior: "instant"}); y = scrollY; }; go(); if (first){ addEventListener("load", go); if (document.fonts) document.fonts.ready.then(go); setTimeout(go, 400); }
  }

  /* ---- backers ---- */
  const many = (n, a, b) => `${n} ${n === 1 ? a : b}`;
  function count(k){      // "11 alderpeople, 10 unions, 7 groups and 29 other officials"
    const E = D.e[k]; if (!E) return ""; const n = t => E.filter(x => x[0] === t).reduce((a, x) => a + x[2].length, 0), known = n("ald") + n("Unions") + n("Groups") + n("Others"), rest = E.reduce((a, x) => a + x[2].length, 0) - known;
    return list([n("ald") && many(n("ald"), "alderperson", "alderpeople"), n("Unions") && many(n("Unions"), "union", "unions"), n("Groups") && many(n("Groups"), "group", "groups"), rest && many(rest, "current or former official", "current or former officials"), n("Others") && many(n("Others"), "former candidate", "former candidates")].filter(Boolean));
  }
  const backers = k => `<div class="kd eb">${(D.e[k] || []).map(x => `<details><summary><span>${x[0] === "ald" ? "Alderpeople, by ward" : esc(x[0])}</span><b>${x[2].length}</b></summary><p>${x[2].map(o => x[0] === "ald" ? `<span translate="no">${esc(o[0])}</span>&nbsp;(${o[1]})` : esc(o).replace(/^(.*?)( \([^)]*\))?$/, (m, a, b) => `<span translate="no">${a}</span>${b ? `<span>${b}</span>` : ""}`)).join(", ")}${link(x[1])}</p></details>`).join("")}</div>`;
  if ($("enl")) $("enl").querySelectorAll("a").forEach(a => { a.querySelector("small").textContent = count(a.dataset.k); });

  /* ---- one person: background, record, plans, support ---- */
  const bio = k => { const b = D.b[k]; return `<dl class="bg"><dt data-i="Where they’re from">From</dt><dd>${glue(b[1][0], link(b[1][1]))}</dd><dt>School</dt><dd>${b[2] ? glue(b[2][0], link(b[2][1])) : "We didn’t find it."}</dd><dt>Work</dt><dd>${ul(b[3])}</dd></dl>`; };
  function person(k){
    const c = N[k], L = D.i.filter(x => plans(x[0], k).length), no = D.i.filter(x => !L.includes(x)), ch = D.ch[k], n = C.indexOf(c), step = (j, d) => `<a class="${d}" href="/mayor/${C[j][0]}/">${d === "pr" ? chevL : chevR}${last(C[j][0])}</a>`;
    return `<section class="mc sent" id="plan" hidden></section>` +
      `<div class="pv"><div><section class="mc"><h2>Background</h2>${bio(k)}</section><section class="mc"><h2 data-i="Their record">Record</h2>${ul(D.d[k])}</section>` +
      `<section class="mc" id="spoke"><h2>Plans</h2><div class="iss">${L.map(x => `<section><h3>${icon(x[5])}<a href="/mayor/#${x[0]}">${esc(x[4])}</a></h3>${ul(plans(x[0], k))}</section>`).join("")}</div>${no.length ? `<p class="none">We found nothing on ${list(no.map(x => `<span data-i="Issue: ${esc(low(x[4]))}">${esc(low(x[4]))}</span>`))}.</p>` : ""}</section></div>` +
      `<div><section class="mc" id="pe"><h2>Endorsements</h2>${D.e[k] ? backers(k) : `<p class="none f">We found none as of Dec. 26.</p>`}</section><section class="mc" id="money"><h2>Money</h2><p class="fd">${usd(tot(k))} raised since April 2023.</p>${D.m ? `<p class="gp">Spent ${usd(D.m[k][1])} and had ${usd(D.m[k][0])} left on ${D.m[k][3]}</p>` : ""}${split(k)}</section>` +
      (ch ? `<section class="mc"><h2>What changed</h2><ul class="ch">${ch.map(x => `<li><b>${x[0]}</b><span>${glue(x[1], arrow(x[2], x[3]))}</span></li>`).join("")}</ul></section>` : "") + `</div></div>` +
      `<nav class="nx" aria-label="Other candidates">${n ? step(n - 1, "pr") : "<span></span>"}${n < C.length - 1 ? step(n + 1, "ne") : ""}</nav>`;
  }
  if (ONE){                                             // /mayor/<key>/
    const box = $("me"), w = $("cw"); box.innerHTML = person(ONE); if (window.scWalk) scWalk(box); w.onchange = () => { if (w.value) location.href = `/mayor/#${ONE}+${w.value}`; };
    { const r = box.querySelector(".pv > div:last-child"); if (r) r.classList.toggle("stick", r.offsetHeight < innerHeight - 110); }
    if (/^#(money|pe)$/.test(location.hash)) land($(location.hash.slice(1)), true);
    fetch("/api/camps?key=" + ONE).then(r => r.ok ? r.json() : null).then(j => { if (!j || !j.plan) return; const s = document.createElement("script"); s.src = "/campaign/plan.js"; s.onload = () => {
      const P = $("plan"); P.innerHTML = `<h2>What the campaign told us</h2><p class="gp">Sent to us on ${window.scFmt ? scFmt.date(j.ts) : new Date(j.ts).toDateString()}. These are their words, and we didn’t edit them.</p><div></div>`; P.hidden = false; const D = SCPlan.draw(P.lastElementChild, j.plan); $("spoke").querySelector("h2").textContent = "What they’ve said elsewhere"; if (window.scWalk) scWalk(box); if (location.hash === "#plan") land(P, true); addEventListener("beforeprint", () => D.open()); rise([P]); }; document.head.append(s); }).catch(() => {});
    return;
  }
  /* who has sent us a plan: a note beside their name in the list */
  fetch("/api/camps").then(r => r.ok ? r.json() : null).then(j => { const up = j && j.up || {}; document.querySelectorAll(".who a[data-k]").forEach(a => { if (up[a.dataset.k]) a.querySelector(".wt").insertAdjacentHTML("beforeend", `<em class="sentp">Sent us a plan</em>`); }); if (window.scWalk) scWalk(document.querySelector(".who")); }).catch(() => {});

  /* ---- two or three people, side by side ---- */
  const PO = JSON.parse($("pj").textContent).nov;      // the newest poll that asked about all 14
  function versus(K0){
    const M = Math.max(...K0.map(tot)), row = (h, f, cls) => `<section class="vsr ${cls || ""}"><h3>${h}</h3><div class="vsc">${K0.map(k => `<div><b class="vn">${last(k)}</b>${f(k)}</div>`).join("")}</div></section>`, none = `<p class="nof">Nothing found</p>`;
    const from = k => { const f = D.f[k], g = [f[0] + f[1], f[2], f[3], f[4], f[5]], i = g.indexOf(Math.max(...g)); return `Most from ${["people", "unions", "businesses", "their own money and loans", "political funds"][i]}`; };
    const pickr = (k, i) => `<select data-i="${i}" aria-label="Candidate ${i + 1}" translate="no">${C.map(c => `<option value="${c[0]}"${c[0] === k ? " selected" : K0.includes(c[0]) ? " disabled" : ""}>${esc(K0.length > 2 ? lname(c[0]) : c[1])}</option>`).join("")}</select>`, who = (k, i) => `<div><p>${esc(N[k][2])}</p><a href="/mayor/${k}/">Full page</a>${K0.length > 2 ? `<button type="button" class="tx" data-x="${i}">Remove</button>` : ""}</div>`;
    return `${back}<div class="pt"><div><h1 tabindex="-1">Side by side</h1></div>${K0.length < 3 ? `<label class="cw"><span>Add a third</span><select id="c3"><option value="">Pick someone</option>${C.filter(c => !K0.includes(c[0])).map(c => `<option value="${c[0]}" translate="no">${esc(c[1])}</option>`).join("")}</select></label>` : ""}</div>` +
      `<div class="vs n${K0.length}"><div class="vsh">${K0.map(pickr).join("")}</div><div class="vsw">${K0.map(who).join("")}</div>` +
      `<section class="mc"><h2>Background</h2>${row(`<span data-i="Where they’re from">From</span>`, k => `<p>${glue(D.b[k][1][0], link(D.b[k][1][1]))}</p>`)}${row("School", k => D.b[k][2] ? `<p>${glue(D.b[k][2][0], link(D.b[k][2][1]))}</p>` : none)}${row("Work", k => ul(D.b[k][3]))}</section>` +
      `<section class="mc"><h2 data-i="Their record">Record</h2>${row("", k => ul(D.d[k]), "one")}</section>` +
      `<section class="mc"><h2>Plans</h2>${D.i.filter(x => K0.some(k => plans(x[0], k).length)).map(x => row(icon(x[5]) + `<a href="#${x[0]}">${esc(x[4])}</a>`, k => plans(x[0], k).length ? ul(plans(x[0], k)) : none)).join("")}</section>` +
      `<section class="mc"><h2 data-i="Who supports them">Support</h2>${row("Endorsements", k => D.e[k] ? `<p>${count(k)}. <a href="/mayor/${k}/#pe">See them</a></p>` : `<p class="nof">None found</p>`)}${row("Money raised", k => `<p><b>${usd(tot(k))}</b></p><span class="gb"><i style="width:${Math.max(1, 100 * tot(k) / M)}%"></i></span><p class="nof">${from(k)}</p>`)}${D.m ? row("Money left", k => `<p><b>${usd(D.m[k][0])}</b></p><p class="nof">On ${D.m[k][3]}</p>`) : ""}${row("In the latest poll that asked about all 14", k => `<p><b>${PO.a.r[k] < .5 ? "&lt;1%" : Math.floor(PO.a.r[k] + .5) + "%"}</b></p><p class="nof"><a href="#polls">See the polls</a></p>`)}</section></div>`;
  }

  /* ---- all 14 on one issue, in ballot order ---- */
  const TOOL = {housing: ["/housing/", "Try rezoning the city yourself"], taxes: ["/budget/", "Try closing the gap yourself"], pensions: ["/pensions/", "See what paying sooner does"], cta: ["/transit/", "Draw your own line"]};
  function issue(i){
    const x = I[i], n = D.i.indexOf(x), yes = C.filter(c => plans(i, c[0]).length), no = C.filter(c => !yes.includes(c));
    return `${back}<div class="pt is">${icon(x[5])}<div><h1 tabindex="-1">${esc(x[1])}</h1><p>${esc(x[2])}${TOOL[i] ? ` <a href="${TOOL[i][0]}">${TOOL[i][1]}</a>` : ""}</p></div></div><section class="mc al14">${yes.map(c => `<section><h3><a href="/mayor/${c[0]}/">${nm(c[0])}</a></h3>${ul(plans(i, c[0]))}</section>`).join("")}${no.length ? `<p class="none">We found nothing on this from ${list(no.map(c => last(c[0])))}.</p>` : ""}</section>` +
      `<nav class="nx" aria-label="Other issues">${n ? side(D.i[n - 1][0], `<span>${esc(D.i[n - 1][4])}</span>`, "pr") : "<span></span>"}${n < D.i.length - 1 ? side(D.i[n + 1][0], `<span>${esc(D.i[n + 1][4])}</span>`, "ne") : ""}</nav>`;
  }

  /* ---- the pickers on the page ---- */
  let picks = []; const go = $("cgo"), chips = [...$("ppl").children];
  function setp(){
    chips.forEach(b => { const on = picks.includes(b.dataset.k); b.setAttribute("aria-pressed", on); b.disabled = !on && picks.length > 2; }); const ok = picks.length > 1, P = C.map(c => c[0]).filter(k => picks.includes(k));
    if (ok) go.href = "#" + P.join("+"); else go.removeAttribute("href"); go.setAttribute("aria-disabled", !ok); go.innerHTML = `<span>${ok ? `Compare ${list(P.map(last))}` : picks.length ? "Pick one more" : "Pick two people"}</span>`;
  }
  chips.forEach(b => b.onclick = () => { const k = b.dataset.k; picks = picks.includes(k) ? picks.filter(x => x !== k) : picks.concat(k); setp(); });
  /* the dates: what's behind us, and what's next */
  { const d = new Date().toLocaleDateString("en-CA", {timeZone: "America/Chicago"}), L = [...$("tm").children]; L.forEach(l => l.classList.toggle("past", l.dataset.d < d)); const nx = L.find(l => l.dataset.d >= d); if (nx) nx.classList.add("next"); }

  /* ---- which view ---- */
  { const e = $("debates"), d = new Date().toLocaleDateString("en-CA", {timeZone: "America/Chicago"}), n = e && e.dataset.next.split(" ").find(x => x >= d); if (n) e.querySelector(".rt > span").textContent = `The next one is ${"Jan. Feb. March April May June July Aug. Sept. Oct. Nov. Dec.".split(" ")[+n.slice(5, 7) - 1]} ${+n.slice(8)}`;
    const v = $("vote"); if (v && d < "2027-02-24") v.querySelector(".rt > span").textContent = d < "2027-01-21" ? "Early voting starts Jan. 21 downtown" : d < "2027-02-08" ? "Early voting is open downtown" : d < "2027-02-23" ? "Early voting is open in every ward" : "Polls are open today, 6 a.m. to 7 p.m."; }
  let at = null, pos = 0, came = false, from = null;
  const to = h => { location.hash = h; };
  function route(first){
    const h = decodeURIComponent(location.hash.slice(1)), m = h.match(/^([a-z]+)(-money)?$/), P = h.split("+"), v = P.length > 1 && P.length < 4 && new Set(P).size === P.length && P.every(k => N[k]) ? "v" : m && N[m[1]] ? "p" : I[h] ? "i" : null;
    if (v === "p"){ location.replace(`/mayor/${m[1]}/${m[2] ? "#money" : ""}`); return; }
    if (v){
      if (!at && !first){ pos = scrollY; came = true; from = document.activeElement; } const was = at; at = h; $("one").innerHTML = v === "v" ? versus(P) : issue(h); $("all").hidden = true; $("one").hidden = false; document.title = (v === "v" ? P.map(lname).join(", ") : I[h][1]) + " · " + T;
      $("one").querySelector(".bk").onclick = () => { const p = came ? pos : 0, f = came ? "pushState" : "replaceState"; came = false; try { history[f](null, "", location.pathname + location.search); } catch (e) {} home(p); };
      const t = $("c3"); if (t) t.onchange = () => t.value && to(P.concat(t.value).join("+"));
      $("one").querySelectorAll(".vsh select").forEach(s => s.onchange = () => { const Q = P.slice(); Q[+s.dataset.i] = s.value; to(Q.join("+")); }); $("one").querySelectorAll("[data-x]").forEach(b => b.onclick = () => to(P.filter((_, i) => i !== +b.dataset.x).join("+")));
      if (!(v === "v" && was && was.includes("+"))) scrollTo({top: 0, behavior: "instant"}); if (!first) $("one").querySelector("h1").focus({preventScroll: true}); rise([...$("one").querySelectorAll(".pt,.pv > div > *,.vs > *,.al14 > *")], 45);
    } else { if (at) home(came ? pos : 0); if (h === "vote"){ location.replace("/ballot/#where"); return; } if (h === "debates"){ location.replace("/mayor/debates/"); return; } const e = h && $(h), o = e && e.closest(".sc-rows > details"); if (o) o.open = true; if (e) land(o || e, first); }
  }
  function home(y){ at = null; $("one").hidden = true; $("one").innerHTML = ""; $("all").hidden = false; document.title = T; if (from && from.focus) from.focus({preventScroll: true}); from = null; scrollTo({top: y, behavior: "instant"}); }
  if ("scrollRestoration" in history && /^#([a-z]+)([+-]|$)/.test(location.hash)) history.scrollRestoration = "manual";
  addEventListener("hashchange", () => route()); route(true);
})();
