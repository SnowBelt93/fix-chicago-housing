(function(){
  const $ = i => document.getElementById(i), RM = matchMedia("(prefers-reduced-motion: reduce)").matches, NAVY = "#2b5da0", RED = "#e4002b";
  const ease = t => t < .5 ? 4 * t * t * t : 1 - (2 - 2 * t) ** 3 / 2, fmt = n => Number(n).toLocaleString("en-US"), esc = s => String(s).replace(/[&<>"]/g, c => ({"&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;"}[c]));
  const fit = c => { const d = Math.min(2, devicePixelRatio || 1), w = c.clientWidth, h = c.clientHeight; if (c.width !== Math.round(w * d) || c.height !== Math.round(h * d)){ c.width = Math.round(w * d); c.height = Math.round(h * d); } const g = c.getContext("2d"); g.setTransform(d, 0, 0, d, 0, 0); g.clearRect(0, 0, w, h); return [g, w, h]; };

  /* the guess */
  document.querySelectorAll("#gq button").forEach(b => b.onclick = () => {
    const p = b.dataset.g === "people"; $("gr").textContent = p ? "Good pick. People beat cars." : "That’s what most of us would guess."; $("gq").hidden = true; $("ga").hidden = false;
    document.querySelector(".gp img").classList.remove("on"); $("now").classList.add("on"); $("ga").animate && !RM && $("ga").animate([{opacity: 0, transform: "translateY(10px)"}, {opacity: 1, transform: "none"}], {duration: 420, easing: "ease-out"});
    $("ga").tabIndex = -1; $("ga").focus({preventScroll: true});
  });

  fetch("scene.json").then(r => r.json()).then(D => {
    /* ---- 1. every shop as a dot, twice: grouped by cars, then by people. Each chart sorts itself once, when you get to it */
    const dots = D.dots, n = dots.length, mix = i => (i * 7919) % n;
    function chart(box){
      const cv = box.querySelector("canvas"), tip = box.querySelector(".tip"), k = box.dataset.by, P = dots.map(() => [0, 0]); let from = null, to = null, t0 = 0, R = 5, up = 0, ran = RM;
      const rank = {cars: d => d[5], people: d => d[6]};
      function spots(m){   // m: a measure, or null for one mixed crowd
        const w = cv.clientWidth, h = cv.clientHeight, gap = w < 460 ? 8 : 16, qw = (w - gap * 3) / 4, Q = [[], [], [], []], out = [];
        dots.forEach((d, i) => { const r = m ? rank[m](d) : mix(i); let q = 0; while (q < 3 && r >= Math.round(n * (q + 1) / 4)) q++; Q[q].push(i); });
        let s = 40; while (s > 4 && Math.floor(qw / s) * Math.floor((h - 6) / s) < 89) s -= .25; const cols = Math.floor(qw / s); R = s * .4;
        Q.forEach((L, q) => { L.sort((a, b) => (m ? dots[a][4] - dots[b][4] : 0) || mix(a) - mix(b)); const x0 = q * (qw + gap) + (qw - cols * s) / 2; L.forEach((i, j) => { out[i] = [x0 + (j % cols + .5) * s, h - 3 - (Math.floor(j / cols) + .5) * s]; }); });
        return out;
      }
      function draw(now){
        const [g] = fit(cv), t = from ? Math.min(1, (now - t0) / 1600) : 1;
        for (let i = 0; i < n; i++){ const a = from ? from[i] : to[i], b = to[i], lag = from ? rank[k](dots[i]) / n * .35 : 0, u = from ? ease(Math.max(0, Math.min(1, (t - lag) / .65))) : 1; P[i] = [a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u - (from ? Math.sin(u * Math.PI) * 26 : 0)]; }
        for (const e of [1, 0]) { g.fillStyle = e ? "#8db0da" : RED; g.beginPath(); dots.forEach((d, i) => { if (d[4] === e){ g.moveTo(P[i][0] + R, P[i][1]); g.arc(P[i][0], P[i][1], R, 0, 7); } }); g.fill(); }
        if (from && t < 1) up = requestAnimationFrame(draw); else from = null;
      }
      const start = () => spots(k === "people" ? "cars" : null);
      to = ran ? spots(k) : start(); draw(0); new ResizeObserver(() => { cancelAnimationFrame(up); from = null; to = ran ? spots(k) : start(); draw(0); }).observe(cv);
      if (!ran) new IntersectionObserver((es, o) => { if (es.some(e => e.isIntersecting)){ o.disconnect(); setTimeout(() => { ran = true; from = P.map(p => p.slice()); to = spots(k); t0 = performance.now(); box.classList.add("ran"); up = requestAnimationFrame(draw); }, 350); } }, {threshold: .6}).observe(cv);
      const say = e => { const r = cv.getBoundingClientRect(), x = e.clientX - r.left, y = e.clientY - r.top; let i = -1, m = Math.max(12, R * 1.6); P.forEach((p, j) => { const q = Math.hypot(p[0] - x, p[1] - y); if (q < m){ m = q; i = j; } }); if (i < 0 || from){ tip.hidden = true; return; } const d = dots[i];
        tip.innerHTML = `<b>${esc(d[0])}</b>${d[2] ? fmt(d[2]) + " homes, " : ""}${esc(d[3])}<br>${d[4] ? "A business is open" : d[11] ? "Had a business, none today" : "We found no business, ever"}<br>${d[7] ? fmt(d[7]) + " cars a day" : "No traffic count"}`; tip.hidden = false; tip.style.left = Math.max(118, Math.min(r.width - 118, P[i][0])) + "px"; tip.style.top = P[i][1] + "px"; };
      cv.addEventListener("pointermove", say); cv.addEventListener("pointerdown", say); cv.addEventListener("pointerleave", () => tip.hidden = true);
    }
    document.querySelectorAll(".dc").forEach(chart);

    /* ---- 2. two real blocks: buildings as they stood in 2022, cars on the main street and people on its sidewalks, both in proportion */
    document.querySelectorAll("canvas[data-ex]").forEach(c => {
      const E = D.ex[+c.dataset.ex], main = E.s.filter(s => /western|broadway/i.test(s[0])).map(s => s[2]); let pts = main.flatMap(a => { const o = []; for (let i = 0; i < a.length; i += 2) o.push([a[i], a[i + 1]]); return o; }).sort((a, b) => a[1] - b[1]);
      const seg = []; let L = 0; pts.forEach((p, i) => { if (i){ L += Math.hypot(p[0] - pts[i - 1][0], p[1] - pts[i - 1][1]); } seg.push(L); });
      const on = (d, off) => { d = Math.max(0, Math.min(L - .01, d)); let i = seg.findIndex(v => v > d); if (i < 1) i = 1; const a = pts[i - 1], b = pts[i], q = seg[i] - seg[i - 1] || 1, u = (d - seg[i - 1]) / q, nx = -(b[1] - a[1]) / q, ny = (b[0] - a[0]) / q; return [a[0] + (b[0] - a[0]) * u + nx * off, a[1] + (b[1] - a[1]) * u + ny * off, Math.atan2(b[1] - a[1], b[0] - a[0])]; };
      const rnd = (s => () => (s = s * 16807 % 2147483647) / 2147483647)(7), nc = Math.round(E.cars / 2300 * L / 100), np = Math.round(E.people / 800 * L / 100), COL = ["#5f7d8c", "#8a97a6", "#2b5da0", "#1f2227", "#a65a42", "#c9b48a"];
      const cars = Array.from({length: nc}, (_, i) => ({d: (i + rnd() * .6) / nc, l: i % 2 ? 1 : -1, w: E.cars > 15000 && rnd() < .5 ? 5.6 : 2.3, c: COL[Math.floor(rnd() * 6)]})), folk = Array.from({length: np}, () => ({d: rnd(), l: rnd() < .5 ? 1 : -1, v: (rnd() < .5 ? 1 : -1) * (.6 + rnd() * .6), o: 10.7 + rnd() * 2.6, c: ["#e4002b", "#2b5da0", "#e09a2b", "#2e8f58", "#1f2227"][Math.floor(rnd() * 5)]}));
      const bp = new Path2D(); E.b.forEach(q => { for (let i = 0; i < q.length; i += 2) i ? bp.lineTo(q[i], q[i + 1]) : bp.moveTo(q[i], q[i + 1]); bp.closePath(); });
      const sp = s => { const p = new Path2D(); for (let i = 0; i < s.length; i += 2) i ? p.lineTo(s[i], s[i + 1]) : p.moveTo(s[i], s[i + 1]); return p; }, side = E.s.map(s => [sp(s[2]), /western|broadway/i.test(s[0])]);
      let vis = false, raf = 0;
      function paint(now){
        const [g, w, h] = fit(c), k = w / 128, t = RM ? 0 : now / 1000; g.fillStyle = "#e9ecef"; g.fillRect(0, 0, w, h); g.save(); g.translate(w * .5, h * .55); g.scale(k, k); g.lineCap = "round"; g.lineJoin = "round";
        g.strokeStyle = "#dfe3e7"; side.forEach(([p, m]) => { g.lineWidth = m ? 30 : 18; g.stroke(p); }); g.strokeStyle = "#fff"; side.forEach(([p, m]) => { g.lineWidth = m ? 18.5 : 9.5; g.stroke(p); });
        g.fillStyle = "#cfd5db"; g.fill(bp); g.strokeStyle = "#fff"; g.lineWidth = .5; g.stroke(bp);
        cars.forEach(q => { const d = ((q.d + t * 9 / L * (q.l > 0 ? 1 : -1)) % 1 + 1) % 1, [x, y, a] = on(d * L, q.l * q.w); g.save(); g.translate(x, y); g.rotate(a); g.fillStyle = q.c; g.beginPath(); g.roundRect ? g.roundRect(-2.3, -1, 4.6, 2, .7) : g.rect(-2.3, -1, 4.6, 2); g.fill(); g.restore(); });
        folk.forEach(q => { const d = ((q.d + t * q.v * 1.5 / L) % 1 + 1) % 1, [x, y] = on(d * L, q.l * q.o); g.fillStyle = q.c; g.beginPath(); g.arc(x, y, 1.05, 0, 7); g.fill(); });
        const u = RM ? 0 : (now / 1000 % 2.4) / 2.4; g.fillStyle = E.ok ? NAVY : RED; g.globalAlpha = .28 * (1 - u); g.beginPath(); g.arc(0, 0, 4.5 + u * 8, 0, 7); g.fill(); g.globalAlpha = 1; g.strokeStyle = "#fff"; g.lineWidth = 1.4; g.beginPath(); g.arc(0, 0, 4.2, 0, 7); g.fill(); g.stroke(); g.restore();
        if (vis && !RM) raf = requestAnimationFrame(paint);
      }
      new IntersectionObserver(es => { const v = es[es.length - 1].isIntersecting; if (v === vis) return; vis = v; cancelAnimationFrame(raf); if (v) raf = requestAnimationFrame(paint); }).observe(c); new ResizeObserver(() => paint(performance.now())).observe(c);
    });

    /* ---- 3. your neighborhood */
    const mc = $("map"), sel = $("hood"), lake = new Path2D(D.lake), city = new Path2D(D.city), river = new Path2D(D.river), road = new Path2D(D.road), B = {}; dots.forEach(d => { const b = B[d[3]] || (B[d[3]] = [1e9, 1e9, -1e9, -1e9]); b[0] = Math.min(b[0], d[9]); b[1] = Math.min(b[1], d[10]); b[2] = Math.max(b[2], d[9]); b[3] = Math.max(b[3], d[10]); });
    let cam = null, mr = 0; const goal = k => { const w = mc.clientWidth, h = mc.clientHeight, b = k ? B[k] : [62, 0, 262, 262], p = k ? 16 : 4, bw = Math.max(k ? 34 : 0, b[2] - b[0]) + p * 2, bh = Math.max(k ? 34 : 0, b[3] - b[1]) + p * 2; return [(b[0] + b[2]) / 2, (b[1] + b[3]) / 2, Math.min(w / bw, h / bh)]; };
    function mp(){ const [g, w, h] = fit(mc), [cx, cy, z] = cam, k = sel.value; g.fillStyle = "#e7ebe6"; g.fillRect(0, 0, w, h); g.save(); g.translate(w / 2, h / 2); g.scale(z, z); g.translate(-cx, -cy); g.fillStyle = "#fbfaf6"; g.fill(city); g.fillStyle = "#bcdcee"; g.fill(lake); g.lineJoin = "round"; g.strokeStyle = "#c9d1d8"; g.lineWidth = 1.1; g.stroke(road); g.strokeStyle = "#a9cfe6"; g.lineWidth = 1; g.stroke(river); g.strokeStyle = "#c9d1d8"; g.lineWidth = .8 / z; g.stroke(city); g.restore();
      const r = k ? 6.5 : 3.6; [...dots].sort((a, b) => b[4] - a[4]).forEach(d => { const x = (d[9] - cx) * z + w / 2, y = (d[10] - cy) * z + h / 2; g.globalAlpha = !k || d[3] === k ? 1 : .18; g.fillStyle = d[4] ? "#6f9ad0" : RED; g.beginPath(); g.arc(x, y, r, 0, 7); g.fill(); g.strokeStyle = "#fff"; g.lineWidth = 1; g.stroke(); }); g.globalAlpha = 1; }
    function go(){ const k = sel.value, a = cam, b = goal(k), t = performance.now(); cancelAnimationFrame(mr); const L = dots.filter(d => !k || d[3] === k), x = L.filter(d => !d[4]).length;
      $("fs").textContent = k ? (x ? `${x} of ${L.length} ${x === 1 && L.length > 1 ? "has" : x === 1 ? "has" : "have"} no business.` : L.length === 1 ? "The one we checked has a business." : `All ${L.length} have a business.`) : `${x} of ${L.length} have no business.`;
      $("fl").innerHTML = !k ? '<li class="pk">Pick a neighborhood to see its addresses.</li>' : L.slice().sort((p, q) => p[4] - q[4] || q[2] - p[2]).map(d => `<li${d[4] ? "" : ' class="x"'}><div>${esc(d[0])}</div><span>${d[4] ? "Open" : d[11] ? "None today" : "Never had one"}</span></li>`).join("");
      if (!a || RM){ cam = b; mp(); return; } const step = n => { const u = ease(Math.min(1, (n - t) / 900)); cam = [a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u, a[2] * (b[2] / a[2]) ** u]; mp(); if (u < 1) mr = requestAnimationFrame(step); }; mr = requestAnimationFrame(step); }
    sel.onchange = go; go(); new ResizeObserver(() => { cam = goal(sel.value); mp(); }).observe(mc);
  }).catch(e => { console.error(e); });
})();
