/* The race for mayor. Top: one yes-or-no question at a time, and the names move to the side they're on. Then: pick up to three issues and read all 14,
   pick one person and read every issue, or put two people side by side. No totals, no match score, no ranking: people are always in ballot order.
   The campaign money and changes cards are plain HTML from tools/mayor/page.py. */
(function(){
  const D = JSON.parse(document.getElementById("md").textContent), $ = id => document.getElementById(id), C = D.c, N = Object.fromEntries(C.map(c => [c[0], c])), O = Object.fromEntries(C.map((c, i) => [c[0], i])), J = Object.fromEntries(D.i.map(I => [I[0], I])), PH = matchMedia("(max-width:820px)"), CALM = matchMedia("(prefers-reduced-motion: reduce)").matches;
  const esc = t => String(t).replace(/[&<>"]/g, c => ({"&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;"}[c])), nm = k => `<span translate="no">${esc(N[k][1])}</span>`, lname = k => N[k][1].split(" ").pop(), last = k => `<span translate="no">${esc(lname(k))}</span>`;
  const glue = (txt, tail) => { const w = String(txt).split(" "), z = w.pop(); return esc(w.join(" ")) + ` <span class="nb">${esc(z)}${tail}</span>`; };
  const link = s => s.split(" ").map(s => `<a class="sl" href="${esc(D.s[s][1])}" target="_blank" rel="noopener" title="${esc(D.s[s][0])}" aria-label="Source: ${esc(D.s[s][0])}"><svg viewBox="0 0 12 12" aria-hidden="true"><path d="M4 2.5h5.5V8M9.5 2.5l-7 7"/></svg></a>`).join(""), PW = {M: "Mayor alone", C: "Needs Council", S: "Needs Springfield", B: "Another board", SV: "Needs Springfield and voters", CS: "Needs Council and Springfield"}, pw = t => PW[t] ? ` <span class="pw">${PW[t]}</span>` : "", ul = L => `<ul>${L.map(x => `<li>${glue(x[0], link(x[1]))}${pw(x[2])}</li>`).join("")}</ul>`;
  const did = (k, i) => D.d[k].filter(x => i == null || x[0] === i), dl = L => `<ul>${L.map(x => `<li>${glue(x[1], link(x[2]))}</li>`).join("")}</ul>`, low = t => t.replace(/^(?!CTA)./, c => c.toLowerCase());
  const list = a => a.length < 2 ? a.join("") : a.slice(0, -1).join(", ") + (a.length > 2 ? "," : "") + " and " + a[a.length - 1];
  const arrow = (u, t) => `<a class="sl" href="${esc(u)}" target="_blank" rel="noopener" aria-label="Source: ${esc(t)}"><svg viewBox="0 0 12 12" aria-hidden="true"><path d="M4 2.5h5.5V8M9.5 2.5l-7 7"/></svg></a>`;
  const pic = (k, z) => D.ph ? `<img class="pf" src="/mayor/photos/${k}.webp" alt="" width="${z}" height="${z}" loading="lazy">` : "";      // photos show only when all 14 are in mayor/photos/, so no one is the odd one out
  const icon = f => `<img src="/shape/art/icons/${f}.webp" alt="" width="64" height="64">`, ic = I => icon(I[5]), back = t => `<button type="button" class="bk" id="bk"><svg viewBox="0 0 10 16" aria-hidden="true"><path d="M8 2 2 8l6 6"/></svg>${t}</button>`;

  /* ---- where they split: the same 14 name tags the whole time, so you can watch who moves ---- */
  (function(){
    const Q = D.q, bar = $("qs"), say = $("say"), box = {y: $("sy"), n: $("sn"), o: $("so"), z: $("sz")}, tags = {}; let q = 0, held = null;
    C.forEach(c => { const b = document.createElement("button"); b.type = "button"; b.className = "tg"; b.translate = false; b.innerHTML = pic(c[0], 26) + esc(lname(c[0])); b.title = c[1]; b.onclick = () => tell(c[0]); tags[c[0]] = b; box.z.appendChild(b); });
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

  /* ---- who pays: one kind of money at a time. By candidate, as a share of theirs, or who gave it. Largest first ---- */
  (function(){
    const K = [["All money"], ["$150 or less", "Gifts of $150 or less"], ["Bigger gifts", "Bigger gifts from people"], ["Unions", "Unions"], ["Businesses", "Businesses and their groups"], ["Own money", "Own money, family and loans"], ["Other", "Politicians, parties and other funds"]], CK = {3: "un", 4: "bz", 6: "ot"};
    const usd = v => v >= 999500 ? `$${(v / 1e6).toFixed(1).replace(/\.0$/, "")} million` : "$" + (v >= 1e4 ? Math.round(v / 1000) * 1000 : Math.round(v)).toLocaleString("en-US"), pct = u => u > 0 && u < .01 ? "under 1%" : Math.round(u * 100) + "%", tot = k => D.f[k].reduce((a, b) => a + b, 0), amt = (k, i) => i ? D.f[k][i - 1] : tot(k), sum = o => Object.values(o).reduce((a, b) => a + b, 0);
    const WK = {"Business executives & owners (industry unspecified)": "Business owners and executives", "Not employed / homemaker / student": "Not working or in school", "Self-employed (unspecified)": "Self-employed", "Other / unclassified": "Other work", "Not reported": "Didn’t say", "Retired": "Retired"}, wk = t => WK[t] || t.replace(/ & /g, " and "), li = (t, v, cls) => `<li${cls ? ` class="${cls}"` : ""}><span${cls === "org" ? ' translate="no"' : ""}>${esc(t)}</span><b>${usd(v)}</b></li>`;
    const box = $("frs"), who = $("fw"), rows = {}; let kind = 0, mode = "d", more = false, flt = 0;      // flt, in Who gave: 0 everyone, 1 gave to two or more, 2 deals with City Hall
    /* everyone behind one kind of one person's money */
    function givers(k, i){
      const t = amt(k, i); if (i === 1) return `<p class="gp">Campaigns report these as one sum, with no names.</p>`;
      if (i === 2){ const W = Object.entries(D.w[k]), said = W.filter(x => x[0] !== "Not reported").sort((a, b) => b[1] - a[1]), P = D.p[k], s = sum(P), n = D.n[k].pe || 0, top = said.slice(0, 6), rest = said.slice(6).reduce((a, x) => a + x[1], 0) , un = D.w[k]["Not reported"] || 0;
        return `<p class="gp">${n.toLocaleString("en-US")} ${n === 1 ? "person" : "people"}, ${pct((P.Chicago || 0) / s)} of it from Chicago. By line of work:</p><ul class="fl g">${top.map(x => li(wk(x[0]), x[1])).join("")}${rest >= 1 ? li("Other work", rest) : ""}${un >= 1 ? li("Didn’t say", un, "dim") : ""}</ul>`; }
      if (i === 5) return `<ul class="fl g">${Object.entries(D.o[k]).map(([n, v]) => n === "self" ? li("The candidate or their family", v) : n === "?" ? li("Loans from other people", v) : n === "?biz" ? li("Loans from a business", v) : `<li class="org"><span>Loan from <span translate="no">${esc(n)}</span></span><b>${usd(v)}</b></li>`).join("")}</ul>`;
      const G = D.g.filter(g => g[0] === i && g[2][k] > 0).sort((a, b) => b[2][k] - a[2][k]), top = G.slice(0, 10), u = i === 4 ? D.u[k] || 0 : 0, mv = i === 6 && k === "quigley" ? t - G.reduce((a, g) => a + g[2][k], 0) : 0, big = mv > 5e5, rest = t - top.reduce((a, g) => a + g[2][k], 0) - u - (big ? mv : 0);
      return `<ul class="fl g">${big ? li("His own fund for Congress", mv) : ""}${top.map(g => li(g[1], g[2][k], "org")).join("")}${rest >= 1 ? li(top.length ? "Everyone else" : "Small givers", rest, "dim") : ""}${u >= 1 ? li("Named after a person or family", u, "dim") : ""}</ul>`;
    }
    function inside(k){
      if (kind) return givers(k, kind); const t = tot(k);
      return `<div class="kd">${K.slice(1).map((x, i) => [x[1], D.f[k][i], i + 1]).filter(x => x[1] >= 1).sort((a, b) => b[1] - a[1]).map(x => `<details><summary><span>${x[0]}</span><b>${usd(x[1])}</b><small>${pct(x[1] / t)}</small></summary>${givers(k, x[2])}</details>`).join("")}</div>`;
    }
    const chev = `<svg viewBox="0 0 16 16" aria-hidden="true"><path d="m4 6 4 4 4-4"/></svg>`;
    C.forEach(c => { const k = c[0], d = document.createElement("details"); d.className = "fr"; d.innerHTML = `<summary><b>${pic(k, 30)}${nm(k)}${chev}</b><span class="fb"><i></i></span><em></em></summary><div class="fi"></div>`; rows[k] = d; box.appendChild(d); });
    /* the givers themselves, across all 14 */
    const gave = o => Object.entries(o).filter(x => x[1] >= 1).sort((a, b) => b[1] - a[1]), pool = () => D.g.filter(g => !kind || g[0] === kind);
    function board(){
      const to = o => { const E = gave(o), S = (flt === 1 ? E : E.slice(0, 3)).map(x => `${last(x[0])} ${usd(x[1])}`); return "To " + (flt === 1 ? list(S) : S.join(", ") + (E.length > 3 ? ` and ${E.length - 3} more` : "")); };
      let G; if (kind === 2){ const W = {}; C.forEach(c => Object.entries(D.w[c[0]]).forEach(([n, v]) => { const g = W[n] = W[n] || [2, wk(n), {}]; g[2][c[0]] = v; })); G = Object.values(W).filter(g => g[1] !== "Didn’t say"); } else G = pool().filter(g => !flt || (flt === 1 ? gave(g[2]).length > 1 : D.h[g[1]]));
      G = G.map(g => [...g, sum(g[2])]).sort((a, b) => b[3] - a[3]); const N = more ? flt ? 999 : 40 : 12, M = G[0][3];
      who.innerHTML = G.slice(0, N).map(g => `<div class="wg"><b${kind === 2 ? "" : ' translate="no"'}>${esc(g[1])}</b><span class="fb"><i style="width:${Math.max(.6, 100 * g[3] / M)}%"></i></span><em>${usd(g[3])}</em><small>${flt === 2 ? `<span class="hl">${esc(D.h[g[1]][1])}</span> ` : ""}${to(g[2])}</small></div>`).join("") + (G.length > N && !more ? `<button type="button" class="tx" id="fmo">Show ${flt ? "all " + G.length : Math.min(40, G.length) - N + " more"}</button>` : ""); if ($("fmo")) $("fmo").onclick = () => { more = true; board(); };
      return G;
    }
    function say(R, G){
      const [a] = R, s = R.reduce((n, k) => n + amt(k, kind), 0), all = C.reduce((n, c) => n + tot(c[0]), 0), top = amt(a, kind);
      if (mode === "w" && flt){ const A = pool(), what = {0: "givers", 3: "unions", 4: "businesses", 6: "groups"}[kind], cash = L => L.reduce((n, g) => n + sum(g[2]), 0), un = G.filter(g => D.h[g[1]] && D.h[g[1]][0].includes("u")).length;
        return flt === 1 ? `<b>${G.length} of the ${A.length} named ${what} gave to two or more people.</b> They gave ${pct(cash(G) / cash(A))} of the money from named ${what}.` : `<b>${G.length} of the ${A.length} named ${what} also ${G.length === 1 ? "deals" : "deal"} with City Hall.</b>${un ? ` ${un} are unions with city workers. Most of their contracts run out on June 30, 2027, weeks after the next mayor takes office.${arrow(D.ce, "WTTW on the city’s union contracts")}` : ""}`; }
      if (mode === "w") return kind === 2 ? `<b>${esc(G[0][1])} gave the most of any line of work, ${usd(G[0][3])}.</b> We don’t name private people.` : `<b><span translate="no">${esc(G[0][1])}</span> gave the most, ${usd(G[0][3])}.</b>`;
      if (!kind) return top > all - top ? `<b>${nm(a)} has raised ${usd(top)},</b> more than the other ${C.length - 1} combined.` : `<b>${nm(a)} has raised the most, ${usd(top)}.</b>`;
      if (mode === "s"){ const p = pct(amt(a, kind) / tot(a)), T = R.filter(k => pct(amt(k, kind) / tot(k)) === p); return `<b>${esc(K[kind][1])}: ${p} of ${T.length > 1 ? list(T.map(k => nm(k) + "’s")) + " money" : nm(a) + "’s " + usd(tot(a))},</b> the largest share.`; }
      return `<b>${esc(K[kind][1])}: ${usd(s)}, ${pct(s / all)} of all the money.</b> ${[, "Gifts since Oct. 1 aren’t reported yet.", "", "", "", "", ""][kind] || ""}`;
    }
    function show(move){
      const can = {d: true, s: !!kind, w: ![1, 5].includes(kind)}; if (!can[mode]) mode = "d"; const w = mode === "w"; if (kind === 2) flt = 0; $("ff").hidden = !w || kind === 2; $("ff").querySelectorAll("button").forEach((b, i) => { b.setAttribute("aria-pressed", i === flt); b.hidden = i === 2 && kind && !pool().some(g => D.h[g[1]]); });
      const was = Object.fromEntries(C.map(c => [c[0], rows[c[0]].getBoundingClientRect().top])), hid = Object.fromEntries(C.map(c => [c[0], rows[c[0]].hidden || box.hidden])), share = mode === "s", val = k => share ? amt(k, kind) / tot(k) : amt(k, kind);
      const R = C.map(c => c[0]).filter(k => amt(k, kind) >= 1).sort((a, b) => val(b) - val(a)), no = C.map(c => c[0]).filter(k => !R.includes(k)), M = share ? 1 : val(R[0]);
      $("fk").querySelectorAll("button").forEach((b, i) => b.setAttribute("aria-pressed", i === kind)); $("fm").querySelectorAll("button").forEach(b => { b.setAttribute("aria-pressed", b.dataset.v === mode); b.hidden = !can[b.dataset.v]; }); $("fm").hidden = !can.s && !can.w;
      box.hidden = w; who.hidden = !w; const G = w ? board() : null; $("fs").innerHTML = say(R, G); $("fz").innerHTML = w && flt === 2 ? "A gift next to a contract doesn’t show that one led to the other." : !w && no.length ? `None reported: ${list(no.map(last))}.` : ""; if (w){ if (move && !CALM) who.querySelectorAll(".wg").forEach((e, i) => e.animate([{opacity: 0, transform: "translateY(8px)"}, {opacity: 1, transform: "none"}], {duration: 260, delay: i * 22, easing: "ease-out", fill: "backwards"})); return; }
      R.forEach(k => { const d = rows[k]; d.hidden = false; box.appendChild(d); d.querySelector("em").textContent = share ? pct(val(k)) : usd(val(k)); d.querySelector("i").style.width = Math.max(.6, 100 * val(k) / M) + "%"; if (d.dataset.k !== "" + kind){ d.dataset.k = kind; d.querySelector(".fi").innerHTML = inside(k); } }); no.forEach(k => { rows[k].hidden = true; rows[k].open = false; });
      if (move && !CALM) R.forEach(k => { const d = rows[k], y = was[k] - d.getBoundingClientRect().top; hid[k] ? d.animate([{opacity: 0}, {opacity: 1}], {duration: 350}) : Math.abs(y) > 2 && d.animate([{transform: `translateY(${y}px)`}, {transform: "none"}], {duration: 480, easing: "cubic-bezier(.3,.7,.25,1)"}); });
    }
    $("ff").innerHTML = ["Everyone", "Gave to two or more", "Deals with City Hall"].map(t => `<button type="button">${t}</button>`).join(""); $("ff").querySelectorAll("button").forEach((b, i) => b.onclick = () => { flt = i; more = false; show(true); });
    $("fk").innerHTML = K.map(k => `<button type="button">${esc(k[0])}</button>`).join(""); $("fk").querySelectorAll("button").forEach((b, i) => b.onclick = () => { kind = i; more = false; show(true); }); $("fm").querySelectorAll("button").forEach(b => b.onclick = () => { mode = b.dataset.v; more = false; show(true); });
    show(); if (!CALM && "IntersectionObserver" in window){ box.classList.add("wait"); const o = new IntersectionObserver(e => { if (e[0].isIntersecting){ o.disconnect(); box.classList.remove("wait"); } }, {threshold: .05}); o.observe(box); }
  })();

  /* ---- can a mayor do that: every promise, sorted by who has to say yes ---- */
  (function(){
    const box = $("ws"), out = $("wb"), has = (t, k) => t && (t === k || k !== "M" && k !== "G" && t.includes(k)), R = D.r.map(r => [...r, D.i.map(I => [I, C.flatMap(c => (I[3][c[0]] || []).filter(x => has(x[2], r[0])).map(x => [c[0], x]))]).filter(g => g[1].length)]); let at = 1;
    function draw(move){
      const [k, name, what, , G] = R[at]; box.querySelectorAll("button").forEach((b, i) => b.setAttribute("aria-pressed", i === at));
      out.innerHTML = `<p class="ws1">${esc(what)}</p>` + G.map(([I, L]) => `<details class="wi"><summary>${ic(I)}<b>${esc(I[4])}</b><em>${L.length}</em></summary><ul>${[...new Set(L.map(y => y[0]))].map(c => `<li><b>${nm(c)}</b><div>${L.filter(y => y[0] === c).map(([, x]) => `<p>${glue(x[0], link(x[1]))}${x[2].length > 1 ? pw(x[2]) : ""}${x[3] ? `<small>${glue(x[3], arrow(x[4], "how this works"))}</small>` : ""}</p>`).join("")}</div></li>`).join("")}</ul></details>`).join("");
      if (move && !CALM) out.querySelectorAll(".wi").forEach((e, i) => e.animate([{opacity: 0, transform: "translateY(8px)"}, {opacity: 1, transform: "none"}], {duration: 240, delay: i * 24, easing: "ease-out", fill: "backwards"}));
    }
    box.innerHTML = R.map(r => `<button type="button">${icon(r[3])}<b>${esc(r[1])}</b><span>${r[4].reduce((n, g) => n + g[1].length, 0)}</span></button>`).join(""); box.querySelectorAll("button").forEach((b, i) => b.onclick = () => { if (i !== at){ at = i; draw(true); } }); draw();
  })();

  /* ---- where gifts from people come from: one candidate or all 14, on a map of ZIP codes. Totals only ---- */
  (function(){
    const sel = $("zw"), Z = D.z, STEP = [[.2, 5, "20% or more"], [.1, 4, "10–19%"], [.05, 3, "5–9%"], [.02, 2, "2–4%"], [0, 1, "Under 2%"]], usd = v => v >= 999500 ? `$${(v / 1e6).toFixed(1).replace(/\.0$/, "")} million` : "$" + (v >= 1e4 ? Math.round(v / 1000) * 1000 : Math.round(v)).toLocaleString("en-US"), pc = u => u > 0 && u < .01 ? "under 1%" : Math.round(u * 100) + "%"; let S = null, who = "all";
    sel.innerHTML = `<option value="all">All 14 candidates</option>` + C.filter(c => Z[c[0]] && Object.values(D.p[c[0]]).reduce((a, b) => a + b, 0) > 0).map(c => `<option translate="no" value="${c[0]}">${esc(c[1])}</option>`).join("");
    const row = (n, v, m, t) => `<div class="zr"><span>${n}</span><span class="fb"><i style="width:${Math.max(.6, 100 * v / m)}%"></i></span><em>${t}</em></div>`;
    function draw(){
      const z = Z[who], few = (z.few || [0, 0])[0], L = Object.entries(z).filter(x => x[0] !== "few").sort((a, b) => b[1][0] - a[1][0]), chi = L.reduce((n, x) => n + x[1][0], few), P = {}; (who === "all" ? C.map(c => c[0]) : [who]).forEach(k => Object.entries(D.p[k]).forEach(([n, v]) => P[n] = (P[n] || 0) + v)); const tot = Object.values(P).reduce((a, b) => a + b, 0), out = (P["Out of state"] || 0) / tot;
      const tz = k => Object.values(Z[k] || {}).reduce((a, x) => a + x[0], 0), big = C.map(x => x[0]).reduce((a, b) => tz(b) > tz(a) ? b : a), the = t => /Loop$|Side$/.test(t) && !/ and /.test(t) ? "The " + t : t;
      let n = 0, c = 0; while (n < L.length && c < chi * .75) c += L[n++][1][0];
      $("zt").innerHTML = who === "all" ? `<b>${["", "One", "Two", "Three", "Four", "Five", "Six", "Seven", "Eight", "Nine", "Ten"][n] || n} ZIP codes, downtown and along the north lakefront, gave ${pc(c / chi)} of the Chicago money.</b> ${nm(big)} received ${pc(tz(big) / chi)} of it.` : L.length ? `<b>${pc((P.Chicago || 0) / tot)} came from Chicago.</b> ${the(D.zn[L[0][0]])} gave the most there, ${usd(L[0][1][0])}.` : `<b>${pc((P.Chicago || 0) / tot)} came from Chicago,</b> from too few people to map.`;
      const N = [["Chicago", "Chicago"], ["Chicago suburbs", "Suburbs"], ["Rest of Illinois", "Rest of Illinois"], ["Out of state", "Out of state"]].filter(x => P[x[0]] / tot >= .005); $("zp").innerHTML = N.map(x => row(x[1], P[x[0]], tot, pc(P[x[0]] / tot))).join("");
      const T = L.slice(0, 9); $("zh").hidden = !T.length; $("zl").innerHTML = T.map(x => row(`<b>${esc(D.zn[x[0]] || "")}</b> ${x[0]}`, x[1][0], T[0][1][0], usd(x[1][0]))).join("");
      if (S){ const m = $("zm"), of = q => z[q] ? STEP.find(s => z[q][0] / chi >= s[0])[1] : 0;
        if (!m.firstChild){ m.innerHTML = `<svg viewBox="0 0 300 370" role="group" aria-label="Map of Chicago ZIP codes, darker where more of the money came from"><image href="/shape/map/under.svg" width="300" height="370"/><g>${Object.entries(S).map(([q, s]) => `<path d="${s[0]}" data-z="${q}" tabindex="0" role="button"/>`).join("")}</g></svg><p id="zi" class="zi" aria-live="polite"></p><p class="zk">${STEP.slice().reverse().map(s => `<span><i style="background:var(--sc-m${s[1]})"></i>${s[2]}</span>`).join("")}<span><i class="no"></i>Not shown</span></p>`;
          m.querySelectorAll("path").forEach(p => { const f = () => tell(p.dataset.z); p.onclick = f; p.onfocus = f; p.onmouseenter = f; }); }
        m.querySelectorAll("path").forEach(p => { const q = p.dataset.z, k = of(q); p.style.fill = k ? `var(--sc-m${k})` : "#fff"; p.setAttribute("aria-label", info(q).replace(/<[^>]+>/g, "")); }); $("zi").innerHTML = "Share of the Chicago money. Tap a ZIP code."; m.querySelectorAll(".on").forEach(e => e.classList.remove("on")); }
    }
    const info = q => { const x = Z[who][q]; return `<b>${esc(D.zn[q] || "")} ${q}</b> ${x ? `${usd(x[0])} from ${x[1]} people` : "Fewer than five givers"}`; };
    function tell(q){ $("zi").innerHTML = info(q); $("zm").querySelectorAll("path").forEach(p => p.classList.toggle("on", p.dataset.z === q)); const p = $("zm").querySelector(".on"); if (p && document.activeElement !== p) p.parentNode.appendChild(p); }
    sel.onchange = () => { who = sel.value; draw(); }; draw(); fetch("/progress/data/zips.json").then(r => r.json()).then(s => { S = s; draw(); }).catch(() => { $("zm").hidden = true; });
  })();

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
    return back("All candidates") + `<div class="ph">${pic(k, 84)}<div><h2 tabindex="-1">${nm(k)}</h2><p>${esc(c[2])}. ${c[3] ? `<a href="${esc(c[3])}" target="_blank" rel="noopener">Campaign site</a>` : "We didn’t find a campaign site."}</p></div></div><div class="top"><div class="dn"><h3>What they’ve done</h3>${dl(did(k))}</div></div><h3 class="sy">What they say</h3>` +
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
    h += `<div class="vh"><b>${pic(a, 56)}${last(a)}</b><b>${pic(b, 56)}${last(b)}</b></div>`;
    if (opp.length) h += `<h3 class="sy">Opposite answers</h3><div class="iss two">${opp.map(([q, x, y]) => `<section class="op"><h3>${icon(q[6])}${esc(q[1])}</h3>${cell(x, "sl0")}${cell(y, "sl1")}</section>`).join("")}</div>`;
    if (both.length) h += `<h3 class="sy">Issues they’ve both spoken on</h3><div class="iss two">${both.map(I => `<section><h3>${ic(I)}${esc(I[1])}</h3><div class="sl0">${ul(I[3][a])}</div><div class="sl1">${ul(I[3][b])}</div></section>`).join("")}</div>`;
    const P = []; if (same.length) P.push(`Same answer on ${list(same.map(s => esc(low(s[0][7]).replace("welcoming", "the Welcoming"))))}.`); [a, b].forEach(k => { const o = only(k); if (o.length) P.push(`Only ${last(k)} has spoken on ${list(o.map(I => esc(low(I[4]).replace("CTA", "the CTA"))))}.`); }); if (!opp.length && !both.length) P.unshift("We found no issue they’ve both spoken on.");
    return h + `<p class="none">${P.join(" ")}</p>`;
  }
  function draw(focus){
    const ph = PH.matches, cur = v === "c" ? at || (ph ? null : C[0][0]) : null, P = (v === "i" ? (picks.length || ph ? picks : [D.i[0][0]]) : []).map(k => J[k]), show = v === "h" || (v === "c" ? !!cur : P.length && (!ph || open)), M = $("mm");
    $("by").querySelectorAll("button").forEach(b => b.setAttribute("aria-pressed", b.dataset.v === v)); M.dataset.v = v; M.classList.toggle("open", ph && !!show && v !== "h");
    $("rail").innerHTML = v === "h" ? "" : v === "i" ? `<p class="hint">Pick up to three</p>` + D.i.map(I => { const on = P.includes(I); return `<button type="button" data-k="${I[0]}" aria-pressed="${on}">${ic(I)}<b>${esc(I[4])}</b><svg viewBox="0 0 16 16" aria-hidden="true"><path d="M3 8.5 6.5 12 13 4.5"/></svg></button>`; }).join("") + (ph ? `<button type="button" class="sc-btn primary" id="see"${P.length ? "" : " disabled"}>${P.length ? `See all 14 on ${P.length === 1 ? esc(low(P[0][4])) : `these ${P.length} issues`}` : "Pick an issue"}</button>` : "") :
      C.map(c => `<button type="button" data-k="${c[0]}"${c[0] === cur ? ' aria-current="true"' : ""}>${pic(c[0], 44)}<b>${nm(c[0])}</b><span>${esc(c[2])}</span></button>`).join("");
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
