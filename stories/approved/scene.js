/* The drawing beside the story: one dot per approval. Each step moves the camera and sends the dots somewhere new.
   Shapes and positions come from scene.json (tools/stories/approved_page.py). Without motion each step just appears. */
(async function(){
  const tr = s => window.scTr ? window.scTr(s) : s, $ = i => document.getElementById(i), cv = $("cv"), fig = cv.parentNode, tip = $("tip"), g = cv.getContext("2d"), RM = matchMedia("(prefers-reduced-motion: reduce)").matches;
  const S = await fetch("scene.json").then(r => r.json()), COL = ["#2b5da0", "#a9c3e6", "#8a97a6", "#c8354a"], LAB = ["New building permitted", "Homes being added to the old building", "Not clear", "Nothing on file"];
  const ring = (p, z) => { const q = new Path2D(); for (let i = 0; i < p.length; i += 2) i ? q.lineTo(p[i], p[i + 1]) : q.moveTo(p[i], p[i + 1]); if (z) q.closePath(); return q; };
  const city = new Path2D(S.city), lake = new Path2D(S.lake), road = new Path2D(S.road), river = new Path2D(S.river), bld = new Path2D(), st = new Path2D(), lot = ring(S.lot, 1);
  S.bld.forEach(p => bld.addPath(ring(p, 1))); S.st.forEach(p => st.addPath(ring(p)));
  const N = S.rows.length, R = S.rows.map(([a, d, h, o, x, y, n, first, cx, cy, cr], i) => ({a, d, h, o, x, y, n, first, cx, cy, cr, i, at: [0, 0, 0], from: null, to: null, w: ((i * 7919) % 97) / 97}));
  const me = R.findIndex(r => r.a.startsWith("1300-1328 W Lake"));
  let W = 1, H = 1, dpr = 1, step = "intro", t0 = 0, cam = null, camA = null, camB = null, mapA = 0, mapB = 1, frame = 0, hov = -1; const MS = RM ? 0 : 1100;
  const ease = t => t < .5 ? 4 * t * t * t : 1 - (2 - 2 * t) ** 3 / 2, mix = (a, b, t) => a + (b - a) * t, clamp = t => Math.max(0, Math.min(1, t));
  /* U is the part of the screen the text leaves open: the right side on a computer, the upper part on a phone */
  let U = {x: 0, y: 0, w: 1, h: 1, cx: 0, cy: 0}, ph = false;
  const open_ = () => { ph = innerWidth <= 860; const l = ph ? 8 : Math.max(28, innerWidth / 2 - 612) + (innerWidth <= 1040 ? 330 : 380) + 40, r = ph ? 8 : 70, t = ph ? 26 : 24, b = ph ? H * .4 : 24; U = {x: l, y: t, w: W - l - r, h: H - t - b}; U.cx = U.x + U.w / 2; U.cy = U.y + U.h / 2; };
  const fitCity = () => { const s = ph ? U.w / 232 : Math.min(U.w / 250, U.h / 352); return {x: ph ? 172 : 176, y: ph ? 7 + (U.cy - 100) / s : 184, s}; };      // in the shared map's units
  const fitLot = f => ({x: S.site[0], y: S.site[1], s: Math.min(U.w / 400, U.h / 380) * (f || 1) / S.m});
  const fitNorth = () => { const s = ph ? U.w / 135 : Math.min(U.w / 150, U.h / 176); return {x: ph ? 194 : 196, y: ph ? 8 + (U.cy - 100) / s : 98, s}; };                          // the north and west sides, close up
  const VIEW = {intro: () => fitLot(.72), lot: () => fitLot(1), where: fitNorth}, view = k => (VIEW[k] || fitCity)(), AREA = Object.entries(S.hl).map(([n, [d, x, y]]) => [n, new Path2D(d), x, y]);
  const sx = x => (x - cam.x) * cam.s + U.cx, sy = y => (y - cam.y) * cam.s + U.cy;
  let titles = [];
  /* where every dot belongs in each step: [x, y, radius, color, opacity] on the screen, or null to ride the map */
  function goals(k){
    titles = []; const small = ph, base = small ? 3.6 : 4.6;
    if (k === "lot" || k === "intro") return R.map(r => ({map: 1, r: 0, c: COL[0], o: 0}));
    if (k === "all") return R.map(r => ({map: 1, r: base, c: COL[0], o: 1}));
    if (k === "out") return R.map(r => ({map: 1, r: base, c: COL[r.o], o: 1}));
    if (k === "where") return R.map(r => ({map: 1, r: r.o === 3 ? base * 1.35 : base * .9, c: COL[r.o], o: r.o === 3 ? 1 : .55}));
    if (k === "groups"){                                                      // four blocks of dots, one per outcome
      const order = [0, 1, 3, 2], pad = U.x + (small ? 14 : 10), gap = small ? 22 : 50, bw = (U.w - (small ? 28 : 20) - gap) / 2, cols = small ? 13 : 15, rowsOf = o => Math.ceil(R.filter(r => r.o === o).length / cols), hd = small ? 50 : 70, p = Math.min(bw / cols, (U.h - 2 * hd - gap) / (rowsOf(0) + rowsOf(3))), out = Array(N);
      const h1 = rowsOf(0) * p, h2 = rowsOf(3) * p, top = U.y + Math.max(small ? 12 : 0, (U.h - 2 * hd - h1 - h2 - gap) / 2);
      order.forEach((o, b) => { const L = R.filter(r => r.o === o), x0 = pad + (b % 2) * (bw + gap), y0 = top + (b > 1 ? hd + h1 + gap : 0); titles.push([x0, y0, L.length, LAB[o], bw]);
        L.forEach((r, j) => out[r.i] = {x: x0 + p * (j % cols + .5), y: y0 + hd + p * (Math.floor(j / cols) + .5), r: p * .38, c: COL[o], o: 1}); });
      return out;
    }
    const s = Math.min(U.w / 131, U.h / 106);                              // "homes": only the empty ones, sized by homes
    R.filter(r => r.o === 3).slice().sort((a, b) => b.h - a.h).slice(0, 3).forEach(r => titles.push([U.cx + r.cx * s, U.cy + r.cy * s, r.h, r.a.split(",")[0].replace(/^(\d+)-\d+/, "$1"), r.cr * s, 1]));
    return R.map((r, j) => r.o === 3 ? {x: U.cx + r.cx * s, y: U.cy + r.cy * s, r: r.cr * s, c: COL[3], o: 1} : {map: 1, r: 0, c: COL[r.o], o: 0});
  }
  let G = [];
  function pos(q, r){ return q.map ? [r.x == null ? -99 : sx(r.x), r.x == null ? -99 : sy(r.y)] : [q.x, q.y]; }
  function go(k, now){
    if (k === step && G.length) return; const t = performance.now(); R.forEach(r => r.from = [...r.at]); camA = cam; step = k; camB = view(k); mapA = mapNow(t); mapB = k === "groups" || k === "homes" ? 0 : 1; G = goals(k); t0 = now ? -1e6 : t; tip.hidden = true; hov = -1; wake();
  }
  const prog = t => MS ? clamp((t - t0) / MS) : 1, mapNow = t => mix(mapA, mapB, ease(prog(t)));
  const hex = c => [1, 3, 5].map(i => parseInt(c.slice(i, i + 2), 16));
  function draw(now){
    frame = 0; const u = prog(now), e = ease(u);
    if (camA && camB){ const s = camA.s * (camB.s / camA.s) ** e, q = Math.abs(camB.s - camA.s) < 1e-6 ? e : (1 / s - 1 / camA.s) / (1 / camB.s - 1 / camA.s); cam = {s, x: mix(camA.x, camB.x, q), y: mix(camA.y, camB.y, q)}; } else cam = camB;
    g.setTransform(dpr, 0, 0, dpr, 0, 0); g.clearRect(0, 0, W, H); const m = mapNow(now);
    if (m > .01){
      g.globalAlpha = m; g.fillStyle = "#eef2ee"; g.fillRect(0, 0, W, H); const T = () => g.setTransform(dpr * cam.s, 0, 0, dpr * cam.s, dpr * (U.cx - cam.x * cam.s), dpr * (U.cy - cam.y * cam.s));
      const near = clamp((Math.log(cam.s) - Math.log(12)) / 1.2); T(); g.lineJoin = g.lineCap = "round"; g.fillStyle = "#fff"; g.fill(city);
      if (near < 1){ g.globalAlpha = m * (1 - near); g.lineWidth = .45; g.strokeStyle = "#dfe5e2"; g.stroke(city); if (step === "where"){ g.globalAlpha = m * ease(prog(now)); g.fillStyle = "#ffe3a8"; AREA.forEach(a => g.fill(a[1])); g.globalAlpha = m * (1 - near); } g.fillStyle = "#bfdcec"; g.fill(lake); g.lineWidth = 1.1; g.strokeStyle = "#cfe3ee"; g.stroke(river); g.lineWidth = .9; g.strokeStyle = "#d5dadf"; g.stroke(road); }
      if (near > 0){                                                          // the block around 1300 W. Lake St., in meters
        g.globalAlpha = m * near; const k = cam.s * S.m, X = sx(S.site[0]), Y = sy(S.site[1]); g.setTransform(dpr * k, 0, 0, dpr * k, dpr * X, dpr * Y); g.fillStyle = "#e9edea"; g.fillRect(-2600, -2600, 5200, 5200); g.strokeStyle = "#fff"; g.lineWidth = 15; g.stroke(st); g.fillStyle = "#c9d1d6"; g.fill(bld);
        g.fillStyle = "rgba(200,53,74,.16)"; g.fill(lot); g.lineWidth = 2.4; g.strokeStyle = COL[3]; g.stroke(lot);
        g.setTransform(dpr, 0, 0, dpr, 0, 0); g.globalAlpha = m * clamp(near * 2 - 1); g.textAlign = "center"; g.textBaseline = "middle"; g.font = "500 14px 'Instrument Sans',sans-serif"; const lab = (t, x, y, rot, c, w) => { t = tr(t); g.save(); g.translate(X + x * k, Y + y * k); if (rot) g.rotate(-Math.PI / 2); g.lineWidth = 4; g.strokeStyle = "#fff"; g.strokeText(t, 0, 0); g.fillStyle = c || "#59646f"; g.fillText(t, 0, 0); g.restore(); };
        lab("W. Lake St.", -120, 31); lab("N. Ada St.", -50, -165, 1); lab("N. Elizabeth St.", 49, -165, 1); g.font = "600 18px 'Instrument Sans',sans-serif"; lab("593 apartments approved", 0, -38, 0, "#a81f35");
      }
      g.setTransform(dpr, 0, 0, dpr, 0, 0); g.globalAlpha = 1;
    }
    const order = step === "homes" ? R : [...R].sort((a, b) => (a.o === 3) - (b.o === 3));
    for (const r of order){ const q = G[r.i], v = MS ? ease(clamp((now - t0 - r.w * 420) / (MS - 420 + 200))) : 1, p = pos(q, r), f = r.from || [p[0], p[1], 0, q.c, 0]; const x = mix(q.map && f[5] ? p[0] : f[0], p[0], v), y = mix(q.map && f[5] ? p[1] : f[1], p[1], v), rr = mix(f[2] || 0, q.r, v), o = mix(f[4] || 0, q.o, v);
      const a = hex(f[3] || q.c), b = hex(q.c), c = `rgb(${a.map((z, i) => Math.round(mix(z, b[i], v))).join()})`; r.at = [x, y, rr, v > .5 ? q.c : f[3] || q.c, o, q.map];
      if (o < .02 || rr < .1) continue; g.globalAlpha = o; g.beginPath(); g.arc(x, y, rr, 0, 7); g.fillStyle = c; g.fill(); if (q.map && rr > 1.5){ g.lineWidth = .8; g.strokeStyle = "#fff"; g.stroke(); } if (r.i === hov){ g.lineWidth = 2; g.strokeStyle = "#1a1d21"; g.stroke(); } }
    g.globalAlpha = clamp((now - t0) / (MS || 1) * 2 - 1); const sm = ph;
    if (step === "groups") titles.forEach(([x, y, n, t, bw]) => { g.textAlign = "left"; g.textBaseline = "alphabetic"; g.fillStyle = "#1a1d21"; g.font = `600 ${sm ? 30 : 42}px 'Instrument Sans',sans-serif`; g.fillText(n, x, y + (sm ? 24 : 34)); g.fillStyle = "#444d57"; g.font = `500 ${sm ? 13.5 : 16}px 'Instrument Sans',sans-serif`; g.fillText(tr(sm ? {"New building permitted": "New building", "Homes being added to the old building": "Added to the old one"}[t] || t : t), x, y + (sm ? 41 : 57)); });
    if (step === "homes") titles.forEach(([x, y, h, a, r]) => { g.textAlign = "center"; g.textBaseline = "alphabetic"; g.fillStyle = "#fff"; g.font = `600 ${Math.max(13, r * .42)}px 'Instrument Sans',sans-serif`; g.fillText(h, x, y + r * .02); g.font = `500 ${Math.max(sm ? 10.5 : 12, r * .17)}px 'Instrument Sans',sans-serif`; if (r > (sm ? 40 : 34)) g.fillText(tr(a), x, y + r * .3); });
    if (step === "where"){ g.font = `600 ${sm ? 14 : 17}px 'Instrument Sans',sans-serif`; g.textBaseline = "middle"; g.lineJoin = "round"; const L = {"Uptown": 1, "North Center": -1, "Near West Side": -1};
      AREA.forEach(([t, , ax, ay]) => { const d = L[t], X = sx(ax), Y = sy(ay), ex = X + d * (sm ? 46 : 84); g.strokeStyle = "#1a1d21"; g.lineWidth = 1.2; g.beginPath(); g.moveTo(X + d * (sm ? 14 : 24), Y); g.lineTo(ex, Y); g.stroke(); g.textAlign = d > 0 ? "left" : "right"; g.lineWidth = 5; g.strokeStyle = "rgba(255,255,255,.92)"; g.strokeText(t, ex + d * 5, Y); g.fillStyle = "#1a1d21"; g.fillText(t, ex + d * 5, Y); }); }
    g.globalAlpha = 1; if (MS && now - t0 < MS + 260) wake();
  }
  function wake(){ if (!frame) frame = requestAnimationFrame(draw); }
  function size(){ const b = fig.getBoundingClientRect(); if (Math.abs(b.width - W) < 1 && Math.abs(b.height - H) < 1) return; W = b.width; H = b.height; dpr = Math.min(2.5, devicePixelRatio || 1); open_(); cv.width = W * dpr; cv.height = H * dpr; const k = step; step = ""; camA = null; cam = camB = view(k); R.forEach(r => r.at = [0, 0, 0, COL[0], 0, 1]); go(k, 1); camA = camB; }
  new ResizeObserver(size).observe(fig); size();
  /* the step whose card crosses the reading line sets the scene */
  const ST = [...document.querySelectorAll(".step")], PG = [...$("pgs").children], leg = $("leg"); let tick = 0;
  function pick(){ tick = 0; const line = innerHeight * (ph ? .86 : .62); let b = 0; ST.forEach((s, i) => { if (s.firstElementChild.getBoundingClientRect().top < line) b = i; }); PG.forEach((e, i) => e.classList.toggle("on", ph ? i <= b : i === b)); const k = ST[b].dataset.s; leg.classList.toggle("on", ["all", "out", "where", "homes"].includes(k)); if (k !== "groups" && k !== "lot" && k !== "intro") leg.dataset.s = k; go(ST[b].dataset.s); }
  addEventListener("scroll", () => { if (!tick) tick = requestAnimationFrame(pick); }, {passive: true}); addEventListener("resize", pick); pick();
  document.fonts && document.fonts.ready.then(wake);
  /* tap or point at a dot */
  const when = d => scFmt.date(d);
  function at(e, tap){ if (step === "lot" || step === "intro") return; const b = cv.getBoundingClientRect(), x = e.clientX - b.left, y = e.clientY - b.top; let k = -1, bd = tap ? 22 : 9; for (const r of R){ const [a, c, rr, , o] = r.at; if (o < .3) continue; const d = Math.max(0, Math.hypot(a - x, c - y) - rr); if (d < bd){ bd = d; k = r.i; } }
    if (k !== hov){ hov = k; wake(); } tip.hidden = k < 0; cv.style.cursor = k < 0 ? "" : "pointer"; if (k < 0) return; const r = R[k]; tip.textContent = ""; const el = (t, s) => { const n = document.createElement(t); n.textContent = s; tip.append(n); }; el("b", r.a); el("div", r.h + (r.h === 1 ? " home" : " homes") + ", passed " + when(r.d)); el("div", LAB[r.o]);
    tip.style.left = Math.max(8, Math.min(W - 238, r.at[0] - 115)) + "px"; const th = tip.offsetHeight; tip.style.top = (r.at[1] - r.at[2] - th - 10 > 6 ? r.at[1] - r.at[2] - th - 10 : Math.min(H - th - 6, r.at[1] + r.at[2] + 10)) + "px"; }
  cv.addEventListener("pointermove", e => { if (e.pointerType === "mouse") at(e); }); cv.addEventListener("click", e => at(e, 1)); cv.addEventListener("pointerleave", () => { hov = -1; tip.hidden = true; wake(); });
  /* each neighborhood as a bar that opens into its addresses */
  const el = (t, c, x) => { const n = document.createElement(t); if (c) n.className = c; if (x != null) n.textContent = x; return n; }, box = $("hoods"), by = new Map(); R.forEach(r => { if (r.n) by.set(r.n, [...by.get(r.n) || [], r]); });
  [...by].sort((a, b) => b[1].length - a[1].length || (a[0] < b[0] ? -1 : 1)).forEach(([n, L], i) => {
    const w = el("div"), b = el("button", "hd1"), bar = el("span", "sb big"), c = [0, 1, 2, 3].map(o => L.filter(r => r.o === o).length); w.hidden = i > 7; b.type = "button"; b.setAttribute("aria-expanded", "false"); const nm = el("span", "", n); nm.translate = false; c.forEach((v, o) => { if (v){ const e = el("i", "q" + o); e.style.flex = v; if (v / L.length > .12 && !(ph && v / L.length < .16)) e.dataset.n = v; bar.append(e); } });
    b.setAttribute("aria-label", `${n}: ${L.length} approvals, ${c[0]} new building, ${c[1]} added to the old building, ${c[2]} not clear, ${c[3]} nothing on file`); b.append(nm, bar, el("b", "", L.length)); b.insertAdjacentHTML("beforeend", '<svg viewBox="0 0 16 16" aria-hidden="true"><path d="M3 5.5l5 5 5-5" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>'); w.append(b); box.append(w);
    b.onclick = () => { const on = b.getAttribute("aria-expanded") === "true"; b.setAttribute("aria-expanded", !on); if (on) return w.lastChild.remove(); const ul = el("ul", "fnd"); [...L].sort((a, b) => a.d < b.d ? 1 : -1).forEach(r => { const li = el("li", "q" + r.o), a = el("b", "", r.a); a.translate = false; li.append(a, el("em", "", r.h + (r.h === 1 ? " home" : " homes")), el("small", "", "Approved " + scFmt.month(r.d) + (r.first ? ", permit " + scFmt.month(r.first) : r.o === 3 ? ", nothing since" : r.o === 1 ? ", renovation permit" : ", not clear"))); ul.append(li); }); w.append(ul); };
  });
  $("allh").onclick = e => { [...box.children].forEach(c => c.hidden = false); e.target.remove(); };
  document.querySelectorAll(".two2 .sc-seg button").forEach((b, i, B) => b.onclick = () => { B.forEach(x => { x.setAttribute("aria-pressed", x === b); $(x.dataset.v).hidden = x !== b; }); });
  addEventListener("sc-tr", wake);      // another language: redraw the words on the map
})();
