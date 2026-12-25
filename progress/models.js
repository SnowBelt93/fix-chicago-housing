/* Big projects: the plan rises out of today's city when its picture scrolls into view. Every planned building is its own small picture (models/<name>-parts.webp), drawn
   back to front as it comes up out of the ground, so nothing shows through a building that isn't there yet and no roof lands on a tower in front of it. A tower starts
   once its base is up. Then the finished picture fades in, with its shadows and trees. tools/art/projects.py makes the pictures. */
"use strict";
(() => {
  const V = [...document.querySelectorAll(".mview")]; if (!V.length || !window.IntersectionObserver) return;
  const still = matchMedia("(prefers-reduced-motion:reduce)").matches, load = src => new Promise((ok, no) => { const i = new Image(); i.onload = () => (i.decode ? i.decode().catch(() => 0) : Promise.resolve()).then(() => ok(i)); i.onerror = no; i.src = src; });
  const ease = t => 1 - Math.pow(1 - t, 3), clamp = t => Math.max(0, Math.min(1, t)), SPAN = .3, LATE = .15; let DATA = null, LAYER = null;
  /* the ground line under a building: for each column of pixels, the lowest point of its outline. Everything above it can show. */
  function ground(g, x0, w){
    const n = g.length / 2, L = []; for (let x = x0 - 2; x <= x0 + w + 2; x += 2){ let y = -1; for (let i = 0; i < n; i++){ const j = (i + 1) % n; let ax = g[2 * i], ay = g[2 * i + 1], bx = g[2 * j], by = g[2 * j + 1]; if (ax > bx) [ax, ay, bx, by] = [bx, by, ax, ay]; if (x < ax - 2 || x > bx + 2) continue; y = Math.max(y, bx - ax < .01 ? Math.max(ay, by) : ay + (by - ay) * clamp((x - ax) / (bx - ax))); } if (y >= 0) L.push([x, y + 1]); }
    return L;
  }
  function plan(S){                                                  // when each one starts: phase by phase, left to right, a tower after its base
    const B = S.m.b, own = B.map((b, i) => i).filter(i => B[i][7] < 0).sort((i, j) => B[i][8] - B[j][8] || B[i][4] - B[j][4]), at = []; own.forEach((i, k) => at[i] = .05 + (.78 - .05 - SPAN - LATE) * k / Math.max(1, own.length - 1));
    S.start = B.map((b, i) => b[7] < 0 ? at[i] : at[b[7]] + LATE); S.line = B.map(b => ground(b[9], b[4], b[2]));
  }
  function paint(S, t){                                              // t: 0 today … 1 the plan
    const {c, l, m, today, plan, parts, site} = S; c.globalAlpha = 1; if (t >= 1){ c.drawImage(plan, 0, 0, m.w, m.h); return; } c.drawImage(today, 0, 0, m.w, m.h); if (t <= 0) return;
    if (site){ c.globalAlpha = clamp(t / .1); c.drawImage(site, 0, 0, m.w, m.h); c.globalAlpha = 1; }
    l.clearRect(0, 0, m.w, m.h);
    m.b.forEach((b, i) => { const u = ease(clamp((t - S.start[i]) / SPAN)); if (u <= 0) return; const [sx, sy, w, h, x, y, up] = b;
      if (u >= .999){ l.drawImage(parts, sx, sy, w, h, x, y, w, h); return; }
      const G = S.line[i]; if (!G.length) return; l.save(); l.beginPath(); l.moveTo(G[0][0], y - 4); G.forEach(p => l.lineTo(p[0], p[1])); l.lineTo(G[G.length - 1][0], y - 4); l.closePath(); l.clip(); l.drawImage(parts, sx, sy, w, h, x, y + up * (1 - u), w, h); l.restore(); });
    if (m.f){ const [sx, sy, w, h, x, y] = m.f; l.globalCompositeOperation = "destination-out"; l.drawImage(parts, sx, sy, w, h, x, y, w, h); l.globalCompositeOperation = "source-over"; }
    c.drawImage(l.canvas, 0, 0); const f = clamp((t - .8) / .2); if (f > 0){ c.globalAlpha = f; c.drawImage(plan, 0, 0, m.w, m.h); c.globalAlpha = 1; } }
  function go(S, to){ const from = S.t, run = S.run = (S.run || 0) + 1, ms = (to ? 2300 + 40 * Math.min(30, S.m.b.length) : 1100) * Math.abs(to - from), T0 = performance.now();
    if (still || !ms){ paint(S, S.t = to); return; }
    const f = now => { if (S.run !== run) return; const k = clamp((now - T0) / ms); paint(S, S.t = from + (to - from) * k); if (k < 1) requestAnimationFrame(f); }; requestAnimationFrame(f); }
  async function wake(v){ try {
      DATA = DATA || fetch("/progress/models/models.json").then(r => r.json()); const m = (await DATA)[v.dataset.m]; if (!m) return; const P = "/progress/models/" + v.dataset.m;
      const [today, plan_, parts, site] = await Promise.all([load(P + "-today.webp"), load(P + "-plan.webp"), load(P + "-parts.webp"), m.site ? load(P + "-site.webp") : null]), mk = () => { const cv = document.createElement("canvas"); cv.width = m.w; cv.height = m.h; return cv; }, cv = mk(); cv.setAttribute("aria-hidden", "true");
      const S = v._S = {c: cv.getContext("2d"), l: (LAYER = LAYER || mk().getContext("2d")), m, today, plan: plan_, parts, site, t: still ? 1 : 0}; plan(S); paint(S, S.t); v.insertBefore(cv, v.querySelector(".mbar")); v.classList.add("live");
      const b = v.querySelector(".mnow"); b.addEventListener("click", () => { const now = b.getAttribute("aria-pressed") !== "true"; b.setAttribute("aria-pressed", now); b.textContent = now ? "See the plan" : "See today"; S.touched = true; go(S, now ? 0 : 1); });
      const io = new IntersectionObserver(es => { if (es.some(e => e.isIntersecting)){ io.disconnect(); if (!S.touched) setTimeout(() => S.touched || go(S, 1), 250); } }, {threshold: .55}); io.observe(v);
    } catch (e) { /* the plain picture stays */ } }
  const near = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting){ near.unobserve(e.target); wake(e.target); } }), {rootMargin: "500px 0px"}); V.forEach(v => near.observe(v));
})();
