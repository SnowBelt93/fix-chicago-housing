/* Chicago in one chart: each finding (charts/data.json, tools/charts/make.py) drawn its own way on a 1080 x 1350 canvas.
   The same drawing plays on the page and is the picture you share. t runs 0 to 1; at 1 it is finished. */
(function(){
  const W = 1080, H = 1350, RM = matchMedia("(prefers-reduced-motion: reduce)").matches, F = (w, z) => `${w} ${z}px "Instrument Sans", system-ui, sans-serif`;
  const tx = s => window.scTr ? window.scTr(s) : s, cl = v => Math.max(0, Math.min(1, v)), ease = v => 1 - Math.pow(1 - cl(v), 3);
  const rnd = s => () => (s = s * 16807 % 2147483647) / 2147483647;
  const text = (x, t, X, Y, w, z, c, al) => { x.font = F(w, z); x.fillStyle = c; x.textAlign = al || "left"; x.fillText(t, X, Y); };
  function wrap(x, t, X, Y, max, w, z, lh, c){ x.font = F(w, z); let l = ""; for (const k of t.split(" ")){ const n = l ? l + " " + k : k; if (x.measureText(n).width > max && l){ text(x, l, X, Y, w, z, c); Y += lh; l = k; } else l = n; } text(x, l, X, Y, w, z, c); return Y + lh; }
  function star(x, X, Y, r, c){ x.fillStyle = c; x.beginPath(); for (let i = 0; i < 12; i++){ const a = -Math.PI / 2 + i * Math.PI / 6, q = i % 2 ? r * .57 : r; x.lineTo(X + Math.cos(a) * q, Y + Math.sin(a) * q); } x.fill(); }
  function frame(x, d, ink, soft){                       /* words on every poster: finding on top, how to read it, where it's from */
    let y = wrap(x, tx(d.head), 64, 132, W - 128, 700, 76, 82, ink); wrap(x, tx(d.sub), 64, y - 22, W - 150, 500, 30, 40, soft);
    star(x, 78, H - 52, 15, "#e4002b"); text(x, "shapechicago.city", 102, H - 43, 700, 25, ink); text(x, tx(d.src), W - 64, H - 43, 400, 19, soft, "right"); }

  /* 1. a skyline: every tower a ward, every lit window a home */
  function skyline(x, d, t, hit){
    const g = x.createLinearGradient(0, 0, 0, H); g.addColorStop(0, "#0b1a36"); g.addColorStop(.62, "#1d3a6b"); g.addColorStop(1, "#4b6ea3"); x.fillStyle = g; x.fillRect(0, 0, W, H);
    const r = rnd(7); for (let i = 0; i < 46; i++) star(x, r() * W, 400 + r() * 420, 1.5 + r() * 2.6, `rgba(255,255,255,${.18 + r() * .5})`);
    const base = 1205, X0 = 40, step = (W - 80) / d.rows.length, bw = step - 3.4, col = 4, mx = Math.max(...d.rows.map(q => q[1])), rh = 660 / Math.ceil(mx / col), top3 = d.rows.map(q => q[1]).sort((a, b) => b - a)[2]; hit.length = 0;
    d.rows.forEach(([w, n], i) => { const X = X0 + i * step, k = ease((t * 1.7 - i / d.rows.length * .7)), rows = Math.ceil(n / col), h = Math.max(rows * rh + (n ? 7 : 0), 0) * k, Y = base - h, on = d.on === w; hit.push([X, w, n]);
      if (!n){ x.fillStyle = "#2f5747"; x.fillRect(X, base - 3, bw, 3); x.beginPath(); x.arc(X + bw / 2, base - 11, 6 * k, 0, 7); x.fill(); x.fillRect(X + bw / 2 - 1, base - 9 * k, 2, 9 * k); }
      else {
        x.fillStyle = on ? "#f4f7fc" : i % 3 ? "#0d1c38" : "#13264a"; x.fillRect(X, Y, bw, h);
        if (rows < 5){ x.beginPath(); x.moveTo(X - 1.5, Y); x.lineTo(X + bw / 2, Y - 7 * k); x.lineTo(X + bw + 1.5, Y); x.fill(); }
        else if (n >= top3){ x.fillRect(X + bw * .2, Y - 12, bw * .6, 12); x.fillRect(X + bw * .34, Y - 46 * k, 2, 40 * k); x.fillRect(X + bw * .62, Y - 46 * k, 2, 40 * k); }
        else if (i % 2){ x.fillRect(X + bw * .28, Y - 13, bw * .44, 9); x.fillRect(X + bw * .34, Y - 5, 1.6, 6); x.fillRect(X + bw * .6, Y - 5, 1.6, 6); }
        const lit = Math.floor(n * cl(t * 2.1 - .75 - i / d.rows.length * .35)), cw = (bw - 3) / col;
        for (let q = 0; q < lit; q++){ const f = Math.floor(q / col); x.fillStyle = on ? "#b3001e" : (q * 7 + i * 3) % 5 ? "#ffd98a" : "#fff1c9"; x.fillRect(X + 1.8 + (q % col) * cw, base - 4 - (f + 1) * rh + rh * .2, cw - 1.5, rh * .62); }
      }
      if (t >= 1 && (n >= top3 || on)) text(x, String(n), X + bw / 2, Y - (n >= top3 ? 56 : 16), 700, 24, "#fff", "center"); });
    x.fillStyle = "#081226"; x.fillRect(0, base, W, H - base); x.fillStyle = "#0d1c38"; x.fillRect(0, base + 34, W, 5); for (let i = 0; i < 28; i++) x.fillRect(20 + i * 39, base + 34, 3, 24);
    const tX = -260 + (W + 60) * ease(t * 1.05); for (let c = 0; c < 4; c++){ const X = tX - c * 108 + 60; x.fillStyle = "#c9d3e0"; x.beginPath(); x.roundRect(X, base + 12, 102, 22, 4); x.fill(); x.fillStyle = "#ffd98a"; for (let w = 0; w < 7; w++) x.fillRect(X + 7 + w * 13.2, base + 16, 9, 8); }
    frame(x, d, "#fff", "#c4d3ea");
  }

  /* 2. rooftop water tanks: every tank a neighborhood, filled to its share of its peak */
  function tanks(x, d, t, hit){
    x.fillStyle = "#a9daf0"; x.fillRect(0, 0, W, H); x.fillStyle = "#c5e8f7"; [[180, 470, 120], [270, 455, 90], [820, 520, 130], [930, 510, 86]].forEach(([a, b, c]) => { x.beginPath(); x.ellipse(a, b, c, c * .28, 0, 0, 7); x.fill(); });
    const C = 13, n = d.rows.length, R = Math.ceil(n / C), X0 = 46, cw = (W - 92) / C, Y0 = 545, rh = (1240 - Y0) / R, tw = cw * .7, th = rh * .47; hit.length = 0;
    d.rows.forEach((r, i) => { const c = i % C, w = Math.floor(i / C), X = X0 + c * cw + (cw - tw) / 2, Y = Y0 + w * rh, fr = r[3] / r[2], k = ease(t * 1.8 - i / n * .8), full = r[1] === 2020, on = d.on === r[0]; hit.push([X, Y, tw, rh, r]);
      x.fillStyle = "#4a3a30"; [.12, .5, .88].forEach(q => x.fillRect(X + tw * q - 1.5, Y + th + 8, 3, rh * .2)); x.fillRect(X, Y + th + 6, tw, 4); x.lineWidth = 1.6; x.strokeStyle = "#4a3a30"; x.beginPath(); x.moveTo(X + tw * .12, Y + th + 10); x.lineTo(X + tw * .5, Y + th + 6 + rh * .2); x.lineTo(X + tw * .88, Y + th + 10); x.stroke();
      x.fillStyle = "#e9f3f8"; x.fillRect(X, Y, tw, th + 6); const h = (th + 6) * fr * k; x.fillStyle = full ? "#e4002b" : "#1f5fae"; x.fillRect(X, Y + th + 6 - h, tw, h); x.fillStyle = "rgba(255,255,255,.28)"; x.fillRect(X, Y + th + 6 - h, tw, 3);
      x.strokeStyle = on ? "#1a1d21" : "#7a5a43"; x.lineWidth = on ? 5 : 2; x.strokeRect(X, Y, tw, th + 6); x.lineWidth = 1.4; [.3, .72].forEach(q => { x.beginPath(); x.moveTo(X, Y + th * q); x.lineTo(X + tw, Y + th * q); x.stroke(); });
      x.fillStyle = on ? "#1a1d21" : "#7a5a43"; x.beginPath(); x.moveTo(X - 4, Y); x.lineTo(X + tw / 2, Y - rh * .2); x.lineTo(X + tw + 4, Y); x.fill(); });
    x.fillStyle = "#8a5a44"; for (let w = 0; w < R; w++){ const Y = Y0 + w * rh + th + 8 + rh * .2; x.fillRect(0, Y, W, 6); }
    x.fillStyle = "#a9daf0"; x.fillRect(0, 1262, W, H - 1262); frame(x, d, "#0f2747", "#2c4a70");
  }

  /* 3. an L platform: a hundred riders, and the ones who aren't there */
  function person(x, X, Y, s, c, ghost){ x.beginPath(); x.roundRect(X - 11 * s, Y - 50 * s, 22 * s, 50 * s, 9 * s); x.moveTo(X + 9 * s, Y - 62 * s); x.arc(X, Y - 62 * s, 9 * s, 0, 7);
    if (ghost){ x.setLineDash([5, 4]); x.lineWidth = 2; x.strokeStyle = c; x.stroke(); x.setLineDash([]); } else { x.fillStyle = c; x.fill(); } }
  function platform(x, d, t, hit){
    x.fillStyle = "#ffc94a"; x.fillRect(0, 0, W, H); const r = rnd(11); hit.length = 0;
    const slide = 1 - ease(t * 2.4), tY = 600;                 /* the train pulls in behind them */
    x.fillStyle = "#e0a92c"; x.fillRect(0, tY + 176, W, 14); for (let c = 0; c < 3; c++){ const X = -70 + c * 432 + slide * 1300; x.fillStyle = "#dfe5ec"; x.beginPath(); x.roundRect(X, tY, 422, 168, 16); x.fill(); x.fillStyle = "#b9c4d0"; x.fillRect(X, tY + 118, 422, 6); x.fillStyle = "#1a1d21"; x.beginPath(); x.roundRect(X + 14, tY + 34, 394, 62, 8); x.fill(); x.fillStyle = "#ffe9b0"; for (let w = 0; w < 5; w++) x.fillRect(X + 26 + w * 78, tY + 42, 58, 46); x.fillStyle = "#c4ccd6"; [92, 292].forEach(q => { x.fillRect(X + q, tY + 26, 44, 134); x.fillStyle = "#1a1d21"; x.fillRect(X + q + 7, tY + 38, 30, 50); x.fillStyle = "#c4ccd6"; }); }
    x.fillStyle = "#3a2f26"; x.fillRect(0, 1236, W, 26); x.fillStyle = "#c79a5b"; x.fillRect(0, 806, W, 430); x.fillStyle = "#b98a4b"; for (let i = 0; i < 9; i++) x.fillRect(0, 806 + i * 48, W, 3); x.fillStyle = "#f7f3ea"; x.fillRect(0, 806, W, 12);
    const N = 100, C = 20, ord = [...Array(N).keys()].sort(() => r() - .5), gone = new Map(ord.slice(0, N - d.n).map((i, k) => [i, k])), P = ["#1f4d8f", "#b3001e", "#1f7a45", "#3a3f47", "#7a4fa0", "#d9602f", "#f4f6f9", "#2f8fbf"];
    for (let i = 0; i < N; i++){ const w = Math.floor(i / C), c = i % C, X = 52 + c * 51 + (w % 2) * 14 + r() * 10 - 5, Y = 906 + w * 78 + r() * 8, k = gone.has(i), leave = k ? cl(cl((t - .4) / .56) * 2 - gone.get(i) / (N - d.n)) : 0, col = P[Math.floor(r() * P.length)], arrive = ease(t * 3.2 - c / C * .8);
      if (leave > 0) person(x, X, Y, 1.02, "rgba(255,255,255,.95)", true); if (leave < 1){ x.globalAlpha = (1 - leave) * arrive; person(x, X, Y - leave * 34, 1.02, col); x.globalAlpha = 1; } }
    x.fillStyle = "#1f4d8f"; x.fillRect(0, 540, W, 0); frame(x, d, "#1a1d21", "#4a3a12");
  }
  const DRAW = {skyline, tanks, platform};
  const HIT = {skyline: (h, X, Y, d) => { let b = null; for (const q of h) if (X >= q[0] - 2) b = q; if (!b || Y < 420) return null; d.on = b[1]; return `Ward ${b[1]}: ${b[2].toLocaleString("en-US")} ${b[2] === 1 ? "home" : "homes"}`; },
    tanks: (h, X, Y, d) => { const b = h.find(q => X >= q[0] - 8 && X <= q[0] + q[2] + 8 && Y >= q[1] - 24 && Y <= q[1] + q[3] - 16); if (!b) return null; const r = b[4]; d.on = r[0]; return r[1] === 2020 ? `${r[0]}: ${r[3].toLocaleString("en-US")} people, its most ever` : `${r[0]}: ${r[3].toLocaleString("en-US")} people, ${Math.round(r[3] / r[2] * 100)}% of its ${r[1]} peak`; },
    platform: () => null};
  function add(d){
    const el = document.createElement("figure"); el.className = "cp"; el.id = d.kind; el.innerHTML = `<canvas width="${W}" height="${H}" role="img"></canvas><p class="say" aria-live="polite"></p><div class="r"><button type="button" class="sc-btn sc-primary">Share picture</button><a class="sc-btn" href="${d.go}">${d.golab}</a></div>`;
    document.getElementById("wall").append(el); const c = el.querySelector("canvas"), x = c.getContext("2d"), say = el.querySelector(".say"), hit = []; c.setAttribute("aria-label", d.head + " " + d.sub); let run = 0;
    const at = t => { x.clearRect(0, 0, W, H); DRAW[d.kind](x, d, t, hit); };
    const play = () => { const me = ++run, t0 = performance.now(), D = 3000; const f = n => { if (me !== run) return; const t = Math.min(1, (n - t0) / D); at(t); if (t < 1) requestAnimationFrame(f); }; requestAnimationFrame(f); };
    at(RM ? 1 : 0); if (!RM) new IntersectionObserver((es, io) => es.forEach(e => { if (e.isIntersecting){ io.disconnect(); play(); } }), {threshold: .45}).observe(c);
    c.onclick = e => { const b = c.getBoundingClientRect(), s = HIT[d.kind](hit, (e.clientX - b.left) / b.width * W, (e.clientY - b.top) / b.height * H, d); if (s){ run++; at(1); say.textContent = tx(s); } else if (!RM) { d.on = null; say.textContent = ""; play(); } };
    el.querySelector("button").onclick = async () => { const o = document.createElement("canvas"); o.width = W; o.height = H; const on = d.on; d.on = null; DRAW[d.kind](o.getContext("2d"), d, 1, []); d.on = on; const bl = await new Promise(r => o.toBlob(r, "image/png")), f = new File([bl], `chicago-${d.kind}.png`, {type: "image/png"});
      if (matchMedia("(pointer:coarse)").matches && navigator.canShare && navigator.canShare({files: [f]})){ try { await navigator.share({files: [f]}); return; } catch (er){ if (er.name === "AbortError") return; } } const a = document.createElement("a"); a.href = URL.createObjectURL(bl); a.download = f.name; a.click(); };
  }
  const fonts = document.fonts ? Promise.all([400, 500, 600, 700].map(w => document.fonts.load(F(w, 30)))).catch(() => {}) : Promise.resolve();
  Promise.all([fetch("/charts/data.json").then(r => r.json()), fonts]).then(([D]) => D.charts.forEach(add)).catch(() => { document.getElementById("wall").innerHTML = '<p class="sc-lede">The charts couldn’t load. Refresh the page in a minute.</p>'; });
})();
