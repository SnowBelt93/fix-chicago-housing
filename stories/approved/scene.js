/* The drawing beside the story: one dot per approval. Each step moves the camera and sends the dots somewhere new.
   Shapes and positions come from scene.json (tools/stories/approved_page.py). Without motion each step just appears. */
(async function(){
  const $ = i => document.getElementById(i), cv = $("cv"), fig = cv.parentNode, tip = $("tip"), g = cv.getContext("2d"), RM = matchMedia("(prefers-reduced-motion: reduce)").matches;
  const S = await fetch("scene.json").then(r => r.json()), COL = ["#2b5da0", "#a9c3e6", "#8a97a6", "#c8354a"], LAB = ["New building permitted", "Homes being added to the old building", "Not clear", "Nothing on file"];
  const ring = (p, z) => { const q = new Path2D(); for (let i = 0; i < p.length; i += 2) i ? q.lineTo(p[i], p[i + 1]) : q.moveTo(p[i], p[i + 1]); if (z) q.closePath(); return q; };
  const city = new Path2D(S.city), lake = new Path2D(S.lake), road = new Path2D(S.road), river = new Path2D(S.river), bld = new Path2D(), st = new Path2D(), lot = ring(S.lot, 1);
  S.bld.forEach(p => bld.addPath(ring(p, 1))); S.st.forEach(p => st.addPath(ring(p)));
  const N = S.rows.length, R = S.rows.map(([a, d, h, o, x, y, n, first, cx, cy, cr], i) => ({a, d, h, o, x, y, n, first, cx, cy, cr, i, at: [0, 0, 0], from: null, to: null, w: ((i * 7919) % 97) / 97}));
  const me = R.findIndex(r => r.a.startsWith("1300-1328 W Lake"));
  let W = 1, H = 1, dpr = 1, step = "lot", t0 = 0, cam = null, camA = null, camB = null, mapA = 0, mapB = 1, frame = 0, hov = -1; const MS = RM ? 0 : 1100;
  const ease = t => t < .5 ? 4 * t * t * t : 1 - (2 - 2 * t) ** 3 / 2, mix = (a, b, t) => a + (b - a) * t, clamp = t => Math.max(0, Math.min(1, t));
  const fitCity = () => { const p = W < 500 ? 10 : 26, s = Math.min((W - 2 * p) / 262, (H - 2 * p) / 362); return {x: W < 500 ? 163 : 158, y: 185, s}; };      // the city's box in the shared map's units
  const fitLot = () => { const s = Math.min(W, H * 1.15) / (430 * S.m); return {x: S.site[0], y: S.site[1] + (W < 500 ? 0 : 10 * S.m), s}; };
  const fitNorth = () => ({x: W < 500 ? 196 : 200, y: 98, s: Math.min(W / (W < 500 ? 150 : 170), H / 178)});                          // the north and west sides, close up
  const VIEW = {lot: fitLot, where: fitNorth}, view = k => (VIEW[k] || fitCity)(), AREA = Object.entries(S.hl).map(([n, [d, x, y]]) => [n, new Path2D(d), x, y]);
  const sx = x => (x - cam.x) * cam.s + W / 2, sy = y => (y - cam.y) * cam.s + H / 2;
  let titles = [];
  /* where every dot belongs in each step: [x, y, radius, color, opacity] on the screen, or null to ride the map */
  function goals(k){
    titles = []; const small = W < 500, base = small ? 2.7 : 4;
    if (k === "lot") return R.map(r => ({map: 1, r: 0, c: COL[0], o: 0}));
    if (k === "all") return R.map(r => ({map: 1, r: base, c: COL[0], o: 1}));
    if (k === "out") return R.map(r => ({map: 1, r: base, c: COL[r.o], o: 1}));
    if (k === "where") return R.map(r => ({map: 1, r: r.o === 3 ? base * 1.35 : base * .9, c: COL[r.o], o: r.o === 3 ? 1 : .55}));
    if (k === "groups"){                                                      // four blocks of dots, one per outcome
      const order = [0, 1, 3, 2], pad = small ? 18 : 44, gap = small ? 20 : 44, bw = (W - 2 * pad - gap) / 2, cols = small ? 14 : 16, p = Math.min(bw / cols, (H - (small ? 120 : 210)) / 21), hd = small ? 38 : 58, out = Array(N);
      const rowsOf = o => Math.ceil(R.filter(r => r.o === o).length / cols), h1 = Math.max(rowsOf(0), rowsOf(1)) * p, h2 = Math.max(rowsOf(3), rowsOf(2)) * p, top = Math.max(8, (H - 2 * hd - h1 - h2 - gap) / 2);
      order.forEach((o, b) => { const L = R.filter(r => r.o === o), x0 = pad + (b % 2) * (bw + gap), y0 = top + (b > 1 ? hd + h1 + gap : 0); titles.push([x0, y0, L.length, LAB[o], bw]);
        L.forEach((r, j) => out[r.i] = {x: x0 + p * (j % cols + .5), y: y0 + hd + p * (Math.floor(j / cols) + .5), r: p * .38, c: COL[o], o: 1}); });
      return out;
    }
    const s = Math.min(W / 134, (H - 40) / 108);                              // "homes": only the empty ones, sized by homes
    R.filter(r => r.o === 3).slice().sort((a, b) => b.h - a.h).slice(0, 3).forEach(r => titles.push([W / 2 + r.cx * s, H / 2 + r.cy * s, r.h, r.a.split(",")[0].replace(/^(\d+)-\d+/, "$1"), r.cr * s, 1]));
    return R.map((r, j) => r.o === 3 ? {x: W / 2 + r.cx * s, y: H / 2 + r.cy * s, r: r.cr * s, c: COL[3], o: 1} : {map: 1, r: 0, c: COL[r.o], o: 0});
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
      g.globalAlpha = m; g.fillStyle = "#eef2ee"; g.fillRect(0, 0, W, H); const T = () => g.setTransform(dpr * cam.s, 0, 0, dpr * cam.s, dpr * (W / 2 - cam.x * cam.s), dpr * (H / 2 - cam.y * cam.s));
      const near = clamp((Math.log(cam.s) - Math.log(14)) / 1.2); T(); g.lineJoin = g.lineCap = "round"; g.fillStyle = "#fff"; g.fill(city);
      if (near < 1){ g.globalAlpha = m * (1 - near); g.lineWidth = .45; g.strokeStyle = "#dfe5e2"; g.stroke(city); if (step === "where"){ g.globalAlpha = m * ease(prog(now)); g.fillStyle = "#ffe3a8"; AREA.forEach(a => g.fill(a[1])); g.globalAlpha = m * (1 - near); } g.fillStyle = "#bfdcec"; g.fill(lake); g.lineWidth = 1.1; g.strokeStyle = "#cfe3ee"; g.stroke(river); g.lineWidth = .9; g.strokeStyle = "#d5dadf"; g.stroke(road); }
      if (near > 0){                                                          // the block around 1300 W. Lake St., in meters
        g.globalAlpha = m * near; const k = cam.s * S.m, X = sx(S.site[0]), Y = sy(S.site[1]); g.setTransform(dpr * k, 0, 0, dpr * k, dpr * X, dpr * Y); g.fillStyle = "#e9edea"; g.fillRect(-900, -900, 1800, 1800); g.strokeStyle = "#fff"; g.lineWidth = 15; g.stroke(st); g.fillStyle = "#c9d1d6"; g.fill(bld);
        g.fillStyle = "rgba(200,53,74,.16)"; g.fill(lot); g.lineWidth = 2.4; g.strokeStyle = COL[3]; g.stroke(lot);
        g.setTransform(dpr, 0, 0, dpr, 0, 0); g.globalAlpha = m * clamp(near * 2 - 1); g.textAlign = "center"; g.textBaseline = "middle"; g.font = "500 13px 'Instrument Sans',sans-serif"; const lab = (t, x, y, rot, c, w) => { g.save(); g.translate(X + x * k, Y + y * k); if (rot) g.rotate(-Math.PI / 2); g.lineWidth = 4; g.strokeStyle = "#fff"; g.strokeText(t, 0, 0); g.fillStyle = c || "#59646f"; g.fillText(t, 0, 0); g.restore(); };
        lab("W. Lake St.", -100, 30); lab("N. Ada St.", -50, -110, 1); lab("N. Elizabeth St.", 49, -110, 1); g.font = "600 16px 'Instrument Sans',sans-serif"; lab("593 apartments approved", 0, -38, 0, "#a81f35");
      }
      g.setTransform(dpr, 0, 0, dpr, 0, 0); g.globalAlpha = 1;
    }
    const order = step === "homes" ? R : [...R].sort((a, b) => (a.o === 3) - (b.o === 3));
    for (const r of order){ const q = G[r.i], v = MS ? ease(clamp((now - t0 - r.w * 420) / (MS - 420 + 200))) : 1, p = pos(q, r), f = r.from || [p[0], p[1], 0, q.c, 0]; const x = mix(q.map && f[5] ? p[0] : f[0], p[0], v), y = mix(q.map && f[5] ? p[1] : f[1], p[1], v), rr = mix(f[2] || 0, q.r, v), o = mix(f[4] || 0, q.o, v);
      const a = hex(f[3] || q.c), b = hex(q.c), c = `rgb(${a.map((z, i) => Math.round(mix(z, b[i], v))).join()})`; r.at = [x, y, rr, v > .5 ? q.c : f[3] || q.c, o, q.map];
      if (o < .02 || rr < .1) continue; g.globalAlpha = o; g.beginPath(); g.arc(x, y, rr, 0, 7); g.fillStyle = c; g.fill(); if (q.map && rr > 1.5){ g.lineWidth = .8; g.strokeStyle = "#fff"; g.stroke(); } if (r.i === hov){ g.lineWidth = 2; g.strokeStyle = "#1a1d21"; g.stroke(); } }
    g.globalAlpha = clamp((now - t0) / (MS || 1) * 2 - 1); const sm = W < 500;
    if (step === "groups") titles.forEach(([x, y, n, t, bw]) => { g.textAlign = "left"; g.textBaseline = "alphabetic"; g.fillStyle = "#1a1d21"; g.font = `600 ${sm ? 21 : 34}px 'Instrument Sans',sans-serif`; g.fillText(n, x, y + (sm ? 17 : 28)); g.fillStyle = "#444d57"; g.font = `500 ${sm ? 11.5 : 15}px 'Instrument Sans',sans-serif`; g.fillText(sm ? {"New building permitted": "New building", "Homes being added to the old building": "Added to the old building"}[t] || t : t, x, y + (sm ? 31 : 49)); });
    if (step === "homes") titles.forEach(([x, y, h, a, r]) => { g.textAlign = "center"; g.textBaseline = "alphabetic"; g.fillStyle = "#fff"; g.font = `600 ${Math.max(13, r * .42)}px 'Instrument Sans',sans-serif`; g.fillText(h, x, y + r * .02); g.font = `500 ${Math.max(sm ? 9.5 : 11, r * .17)}px 'Instrument Sans',sans-serif`; if (r > 24) g.fillText(a, x, y + r * .3); });
    if (step === "where"){ g.font = `600 ${sm ? 13 : 16}px 'Instrument Sans',sans-serif`; g.textBaseline = "middle"; g.lineJoin = "round"; const L = {"Uptown": 1, "North Center": -1, "Near West Side": -1};
      AREA.forEach(([t, , ax, ay]) => { const d = L[t], X = sx(ax), Y = sy(ay), ex = X + d * (sm ? 46 : 84); g.strokeStyle = "#1a1d21"; g.lineWidth = 1.2; g.beginPath(); g.moveTo(X + d * (sm ? 14 : 24), Y); g.lineTo(ex, Y); g.stroke(); g.textAlign = d > 0 ? "left" : "right"; g.lineWidth = 5; g.strokeStyle = "rgba(255,255,255,.92)"; g.strokeText(t, ex + d * 5, Y); g.fillStyle = "#1a1d21"; g.fillText(t, ex + d * 5, Y); }); }
    g.globalAlpha = 1; if (MS && now - t0 < MS + 260) wake();
  }
  function wake(){ if (!frame) frame = requestAnimationFrame(draw); }
  function size(){ const b = fig.getBoundingClientRect(); if (Math.abs(b.width - W) < 1 && Math.abs(b.height - H) < 1) return; W = b.width; H = b.height; dpr = Math.min(2.5, devicePixelRatio || 1); cv.width = W * dpr; cv.height = H * dpr; const k = step; step = ""; camA = null; cam = camB = view(k); R.forEach(r => r.at = [0, 0, 0, COL[0], 0, 1]); go(k, 1); camA = camB; }
  new ResizeObserver(size).observe(fig); size();
  /* the step whose card crosses the reading line sets the scene */
  const ST = [...document.querySelectorAll(".step")]; let tick = 0;
  function pick(){ tick = 0; const ph = innerWidth <= 860, line = ph ? innerHeight * .8 : innerHeight * .55; let best = ST[0]; for (const s of ST) if (s.querySelector(".stx").getBoundingClientRect().top < line) best = s; ST.forEach(s => s.classList.toggle("on", s === best)); go(best.dataset.s); }
  addEventListener("scroll", () => { if (!tick) tick = requestAnimationFrame(pick); }, {passive: true}); addEventListener("resize", pick); pick();
  document.fonts && document.fonts.ready.then(wake);
  /* tap or point at a dot */
  const when = d => scFmt.date(d);
  function at(e, tap){ if (step === "lot") return; const b = cv.getBoundingClientRect(), x = e.clientX - b.left, y = e.clientY - b.top; let k = -1, bd = tap ? 22 : 9; for (const r of R){ const [a, c, rr, , o] = r.at; if (o < .3) continue; const d = Math.max(0, Math.hypot(a - x, c - y) - rr); if (d < bd){ bd = d; k = r.i; } }
    if (k !== hov){ hov = k; wake(); } tip.hidden = k < 0; cv.style.cursor = k < 0 ? "" : "pointer"; if (k < 0) return; const r = R[k]; tip.textContent = ""; const el = (t, s) => { const n = document.createElement(t); n.textContent = s; tip.append(n); }; el("b", r.a); el("div", r.h + (r.h === 1 ? " home" : " homes") + ", passed " + when(r.d)); el("div", LAB[r.o]);
    tip.style.left = Math.max(8, Math.min(W - 228, r.at[0] - 110)) + "px"; const th = tip.offsetHeight; tip.style.top = (r.at[1] - r.at[2] - th - 10 > 6 ? r.at[1] - r.at[2] - th - 10 : Math.min(H - th - 6, r.at[1] + r.at[2] + 10)) + "px"; }
  cv.addEventListener("pointermove", e => { if (e.pointerType === "mouse") at(e); }); cv.addEventListener("click", e => at(e, 1)); cv.addEventListener("pointerleave", () => { hov = -1; tip.hidden = true; wake(); });
  /* the neighborhood list */
  $("pick").onchange = e => { const v = e.target.value, L = R.filter(r => r.n === v).sort((a, b) => b.d < a.d ? -1 : 1), box = $("list"); box.textContent = ""; if (!v) return; const ul = document.createElement("ul"); ul.className = "fnd";
    L.forEach(r => { const li = document.createElement("li"); li.className = "q" + r.o; const b = document.createElement("b"), m = document.createElement("em"), s = document.createElement("small"); b.textContent = r.a; b.translate = false; m.textContent = r.h + (r.h === 1 ? " home" : " homes"); s.textContent = LAB[r.o] + (r.first ? " " + when(r.first) : "") + ". Approved " + when(r.d) + "."; li.append(b, m, s); ul.append(li); }); box.append(ul); };
})();
