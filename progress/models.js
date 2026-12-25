/* Big projects: the plan rises out of today's city when its picture scrolls into view. Two pictures from one camera (today, plan) and each planned building's outline;
   buildings nearest the camera go up first, so nothing shows through a building that isn't there yet. tools/art/projects.py makes the pictures. */
"use strict";
(() => {
  const V = [...document.querySelectorAll(".mview")]; if (!V.length || !window.IntersectionObserver) return;
  const still = matchMedia("(prefers-reduced-motion:reduce)").matches, load = src => new Promise((ok, no) => { const i = new Image(); i.onload = () => (i.decode ? i.decode().catch(() => 0) : Promise.resolve()).then(() => ok(i)); i.onerror = no; i.src = src; });
  const ease = t => 1 - Math.pow(1 - t, 3), clamp = t => Math.max(0, Math.min(1, t)); let DATA = null;
  function hull(P){ P.sort((a, b) => a[0] - b[0] || a[1] - b[1]); const H = []; for (const Q of [P, [...P].reverse()]){ const L = []; for (const q of Q){ while (L.length > 1 && (L[L.length-1][0] - L[L.length-2][0]) * (q[1] - L[L.length-2][1]) - (L[L.length-1][1] - L[L.length-2][1]) * (q[0] - L[L.length-2][0]) <= 0) L.pop(); L.push(q); } H.push(...L.slice(0, -1)); } return H; }
  const trace = (c, L) => { c.beginPath(); L.forEach((p, i) => i ? c.lineTo(p[0], p[1]) : c.moveTo(p[0], p[1])); c.closePath(); };
  function paint(S, t){                                              // t: 0 today … 1 the plan
    const {c, m, today, plan} = S; c.globalAlpha = 1; c.drawImage(today, 0, 0, m.w, m.h); if (t <= 0) return; if (t >= 1){ c.drawImage(plan, 0, 0, m.w, m.h); return; }
    const n = m.b.length, span = .34, last = .82 - span;
    m.b.forEach(([P, h, roof], i) => { const u = ease(clamp((t - last * i / Math.max(1, n - 1)) / span)); if (u <= 0) return;
      const base = [], top = []; for (let k = 0; k < P.length; k += 2){ base.push([P[k], P[k + 1]]); top.push([P[k], P[k + 1] - h * u]); }
      c.save(); trace(c, hull(base.concat(top))); c.clip(); c.drawImage(plan, 0, 0, m.w, m.h); c.restore();
      if (u < .999){ c.fillStyle = roof; trace(c, top); c.fill(); } });
    const f = clamp((t - .74) / .26); if (f > 0){ c.globalAlpha = f; c.drawImage(plan, 0, 0, m.w, m.h); c.globalAlpha = 1; } }
  function go(S, to){ const from = S.t, run = S.run = (S.run || 0) + 1, ms = (to ? 1500 + 60 * Math.min(24, S.m.b.length) : 900) * Math.abs(to - from), T0 = performance.now();
    if (still || !ms){ paint(S, S.t = to); return; }
    const f = now => { if (S.run !== run) return; const k = clamp((now - T0) / ms); paint(S, S.t = from + (to - from) * k); if (k < 1) requestAnimationFrame(f); }; requestAnimationFrame(f); }
  async function wake(v){ try {
      DATA = DATA || fetch("/progress/models/models.json").then(r => r.json()); const m = (await DATA)[v.dataset.m]; if (!m) return;
      const [today, plan] = await Promise.all(["today", "plan"].map(k => load("/progress/models/" + v.dataset.m + "-" + k + ".webp"))), cv = document.createElement("canvas"); cv.width = m.w; cv.height = m.h; cv.setAttribute("aria-hidden", "true");
      const S = v._S = {c: cv.getContext("2d"), m, today, plan, t: still ? 1 : 0}; paint(S, S.t); v.insertBefore(cv, v.querySelector(".mbar")); v.classList.add("live");
      const b = v.querySelector(".mnow"); b.addEventListener("click", () => { const now = b.getAttribute("aria-pressed") !== "true"; b.setAttribute("aria-pressed", now); b.textContent = now ? "See the plan" : "See today"; S.touched = true; go(S, now ? 0 : 1); });
      const io = new IntersectionObserver(es => { if (es.some(e => e.isIntersecting)){ io.disconnect(); if (!S.touched) setTimeout(() => S.touched || go(S, 1), 250); } }, {threshold: .55}); io.observe(v);
    } catch (e) { /* the plain picture stays */ } }
  const near = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting){ near.unobserve(e.target); wake(e.target); } }), {rootMargin: "500px 0px"}); V.forEach(v => near.observe(v));
})();
