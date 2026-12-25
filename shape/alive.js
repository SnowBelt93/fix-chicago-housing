/* Clay pictures that move (Dec. 24, 2026). Made by tools/art/alive.py: one sheet per picture holding the still scene and its moving parts,
   plus where each part goes. A picture on the page turns into a canvas of the same size and class, so layouts don't change; its first frame is
   the plain image, which is also what shows with motion off, in print, or if anything here fails.
   Only pictures on screen are drawn. Data: /shape/alive/<name>.json + .webp. */
(function(){
  if (window.scAlive) return; window.scAlive = () => {};
  const HAS = "about bears/arlington bears/bridgeport bears/hammond bears/lakefront bears/onecentral bears/pin bears/reese bears/soldier bears/southworks grants icons/b_biz icons/b_buy icons/b_civic icons/b_drive icons/b_people icons/b_property icons/b_safety icons/b_sales icons/b_savings icons/b_services icons/b_spend icons/b_state icons/brt icons/build icons/elevated icons/infill icons/m_care icons/m_from icons/m_fund icons/m_globe icons/m_police icons/m_school icons/m_split icons/m_vote icons/m_vs icons/m_water icons/metra icons/p_bond icons/p_cut icons/p_extra icons/p_pay icons/p_returns icons/q_cops icons/q_flats icons/q_head icons/q_shot icons/stadium icons/streetcar icons/subway icons/train icons/w_board icons/w_council icons/w_mayor icons/w_none icons/w_state learn/aro learn/cards/aro learn/cards/deal learn/cards/funding learn/cards/history learn/cards/illegal learn/cards/megaprojects learn/cards/modes learn/cards/nita learn/cards/prerogative learn/cards/rents learn/cards/riders learn/cards/shortage learn/cards/zoning learn/deal learn/funding learn/history learn/illegal learn/megaprojects learn/modes learn/nita learn/prerogative learn/rents learn/riders learn/shortage learn/zoning learn_head mayor news plans press progress progress/affordable progress/capital progress/decisions progress/homes progress/projects progress/rents progress/springfield progress/streets progress/transit progress/zoning tracker".split(" ");
  if (matchMedia("(prefers-reduced-motion: reduce)").matches || !("IntersectionObserver" in window) || !window.createImageBitmap && !window.Image) return;
  const ROOT = new URL("alive/", document.currentScript.src).href, SET = new Set(HAS), got = new Map(), live = new Set(), seen = new WeakSet(); let raf = 0, n = 0;
  const EZ = {in: t => t * t * t * .4 + t * t * .6, out: t => { t = 1 - t; return 1 - (t * t * t * .4 + t * t * .6); }, io: t => t < .5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2, back: t => { const c = 1.4; return 1 + (c + 1) * Math.pow(t - 1, 3) + c * Math.pow(t - 1, 2); }};
  const ready = new Map(), T0 = new Map(), load = k => { if (!got.has(k)) got.set(k, Promise.all([fetch(ROOT + k + ".json").then(r => { if (!r.ok) throw 0; return r.json(); }), new Promise((ok, no) => { const i = new Image(); i.onload = () => ok(i); i.onerror = no; i.src = ROOT + k + ".webp"; })]).then(v => { ready.set(k, v); return v; })); return got.get(k); };
  const at = (K, t) => { let i = K.length - 1; while (i > 0 && K[i][0] > t) i--; const a = K[i], b = K[i + 1]; if (!b) return a[1]; const u = (t - a[0]) / (b[0] - a[0] || 1); return a[1] + (b[1] - a[1]) * (b[2] ? EZ[b[2]](u) : u); };
  const shade = (c, l) => `rgb(${c.map(v => Math.min(255, v * l) | 0).join()})`;

  /* a box on the crane's arm: r0..r1 along the arm, w wide, z0..z1 high. The camera sees its top and two of its sides. */
  function bar(x, m, col, a, r0, r1, w, z0, z1){
    const c = Math.cos(a), s = Math.sin(a), P = (r, q, z) => [m.p[0] + m.ex[0] * (r * c - q * s) + m.ey[0] * (r * s + q * c) + m.ez[0] * z, m.p[1] + m.ex[1] * (r * c - q * s) + m.ey[1] * (r * s + q * c) + m.ez[1] * z];
    const face = (pts, l) => { x.beginPath(); pts.forEach((p, i) => i ? x.lineTo(p[0], p[1]) : x.moveTo(p[0], p[1])); x.closePath(); x.fillStyle = shade(col, l); x.fill(); };
    const nx = (dx, dy) => -(m.ey[1] * dy + m.ex[1] * dx), lit = (dx, dy) => .74 + .2 * Math.max(0, dx * .47 - dy * .88);      /* sides that point down the screen face the camera; the sun is front right */
    const h = w / 2; for (const [dx, dy, A, B] of [[-s, c, [r0, h], [r1, h]], [s, -c, [r0, -h], [r1, -h]], [c, s, [r1, -h], [r1, h]], [-c, -s, [r0, -h], [r0, h]]])
      if (nx(dx, dy) < 0) face([P(...A, z0), P(...B, z0), P(...B, z1), P(...A, z1)], lit(dx, dy));
    face([P(r0, -h, z1), P(r1, -h, z1), P(r1, h, z1), P(r0, h, z1)], 1.06); return P;
  }
  function crane(x, m, t){
    /* swing out, lower the load, lift it, swing back */
    const T = m.T, u = ((t + m.o) % T) / T, k = u < .32 ? EZ.io(u / .32) : u < .5 ? 1 : u < .82 ? 1 - EZ.io((u - .5) / .32) : 0, d = u < .32 ? 0 : u < .5 ? Math.sin((u - .32) / .18 * Math.PI) : u < .82 ? 0 : Math.sin((u - .82) / .18 * Math.PI);
    const a = (m.A[0] + (m.A[1] - m.A[0]) * k) * Math.PI / 180, red = [222, 48, 66], r = m.j - 7, len = m.low * (.34 + .5 * d), sway = Math.sin(t * 1.7) * .012;
    const c = Math.cos(a + sway), s = Math.sin(a + sway), H = z => [m.p[0] + (m.ex[0] * c + m.ey[0] * s) * r + m.ez[0] * z, m.p[1] + (m.ex[1] * c + m.ey[1] * s) * r + m.ez[1] * z], q0 = H(0), q1 = H(-len);
    x.strokeStyle = "#3a4048"; x.lineWidth = Math.max(.8, Math.abs(m.ez[1]) * .1); x.beginPath(); x.moveTo(q0[0], q0[1]); x.lineTo(q1[0], q1[1]); x.stroke();
    bar(x, m, [214, 208, 194], a + sway, r - 1.5, r + 1.5, 1.7, -len - .9, -len);
    bar(x, m, red, a, -7.5, m.j - 4, .9, 0, .9); bar(x, m, [176, 181, 187], a, -7.3, -4.9, 1.6, .9, 2.2); bar(x, m, red, a, -.5, .5, 1, .9, 3.3);
  }
  function draw(L, now){
    const {d, im, x, k} = L, t = (now - L.t0) / 1000; x.setTransform(k, 0, 0, k, 0, 0); x.clearRect(0, 0, d.w, d.h); x.drawImage(im, 0, 0, d.w, d.h, 0, 0, d.w, d.h);
    const pic = m => d.s[typeof m.s === "string" ? m.s : m.s[(Math.floor(t * m.r) % m.s.length + m.s.length) % m.s.length]], put = (s, X, Y) => x.drawImage(im, s[0], s[1], s[2], s[3], X - s[4], Y - s[5], s[2], s[3]);
    for (const m of d.i){
      if (m.k === "fg") { const s = d.s[m.s]; if (s) x.drawImage(im, s[0], s[1], s[2], s[3], -s[4], -s[5], s[2], s[3]); }
      else if (m.k === "run"){ const p = (((t + m.o) % m.T) + m.T) % m.T, u = at(m.K, p); let X = m.a[0] + m.v[0] * u, Y = m.a[1] + m.v[1] * u; if (m.b) Y -= m.b[0] < 1 ? Math.sin(t * m.b[0] * 6.28) * m.b[1] : Math.abs(Math.sin(t * m.b[0] * 3.14)) * m.b[1];
        if (m.f) x.globalAlpha = Math.max(0, Math.min(1, 1 - (Math.abs(u) - m.f[0]) / (m.f[1] - m.f[0])));
        if (m.c){ x.save(); x.beginPath(); m.c.forEach((q, i) => i ? x.lineTo(q[0], q[1]) : x.moveTo(q[0], q[1])); x.closePath(); x.clip(); put(pic(m), X, Y); x.restore(); } else put(pic(m), X, Y); x.globalAlpha = 1; }
      else if (m.k === "beat"){ const p = ((t % m.T) + m.T) % m.T / m.T, s = d.s[m.s], g = c => Math.exp(-((p - c) ** 2) / .003), z = 1 + m.z * (g(.18) + .6 * g(.42)); x.save(); x.translate(m.a[0], m.a[1]); x.scale(z, z); put(s, 0, 0); x.restore(); }
      else if (m.k === "crane") crane(x, m, t);
      else if (m.k === "spin") put(d.s[m.s[Math.floor(((t % m.T) + m.T) % m.T / m.T * m.s.length)]], m.a[0], m.a[1]);
      else if (m.k === "wave"){ const s = d.s[m.s], N = Math.ceil(s[2] / 2), left = m.a[0] - s[4], top = m.a[1] - s[5]; for (let i = 0; i < N; i++){ const f = i / N, w = Math.min(2, s[2] - i * 2); x.drawImage(im, s[0] + i * 2, s[1], w, s[3], left + i * 2, top + Math.sin(t * 5 - f * 5) * f * s[3] * .09, w + .3, s[3]); } }
    }
  }
  const tick = now => { raf = 0; live.forEach(L => draw(L, now)); if (live.size && !document.hidden) raf = requestAnimationFrame(tick); }, go = () => { if (!raf && live.size && !document.hidden) raf = requestAnimationFrame(tick); };
  document.addEventListener("visibilitychange", go);
  const shown = new IntersectionObserver(es => es.forEach(e => { const L = e.target._L; if (!L) return; e.isIntersecting ? live.add(L) : live.delete(L); go(); }), {rootMargin: "40px"});
  const near = new IntersectionObserver(es => es.forEach(e => { if (!e.isIntersecting) return; near.unobserve(e.target); start(e.target); }), {rootMargin: "300px"});
  const size = L => { const r = L.c.getBoundingClientRect(), f = getComputedStyle(L.c).objectFit, a = L.d.w / L.d.h; let w = r.width; if (!w) return; if (f === "contain" && r.width / r.height > a) w = r.height * a; if (f === "cover" && r.width / r.height < a) w = r.height * a;
    const W = Math.round(Math.min(L.d.w * 1.0, Math.max(32, w * Math.min(3, devicePixelRatio || 1)))); if (Math.abs(W - L.c.width) > 1){ L.c.width = W; L.c.height = Math.round(W / a); L.k = W / L.d.w; L.x.imageSmoothingQuality = "high"; draw(L, performance.now()); } };
  const rs = new ResizeObserver(es => es.forEach(e => e.target._L && size(e.target._L)));
  /* the picture's own clock keeps going when a page redraws its options, so nothing jumps back to the start */
  function swap(img, k, [d, im]){
    const pop = img.closest(".sc-popgo"); if (pop){ setTimeout(() => img.isConnected && swap(img, k, [d, im]), 300); return; }        /* let it finish popping in first */
    const c = document.createElement("canvas"); for (const a of img.attributes) if (!["src", "srcset", "loading", "decoding", "alt", "width", "height"].includes(a.name)) c.setAttribute(a.name, a.value);
    if (img.alt){ c.setAttribute("role", "img"); c.setAttribute("aria-label", img.alt); } else c.setAttribute("aria-hidden", "true");
    const sq = d.w === d.h; if (!T0.has(k)) T0.set(k, performance.now() + (sq ? n++ % 6 * 900 : 0)); const L = {d, im, c, x: c.getContext("2d"), k: 1, t0: T0.get(k)};
    c.width = d.w; c.height = d.h; c._L = L; c.classList.add("sc-live"); draw(L, performance.now()); const w = img.getAttribute("width"); img.replaceWith(c); if (sq && c.getBoundingClientRect().width === d.w && w){ c.style.width = w + "px"; c.style.height = w + "px"; }
    shown.observe(c); rs.observe(c);
  }
  function start(img){ const k = name(img); load(k).then(v => { if (img.isConnected && name(img) === k) swap(img, k, v); }).catch(() => {}); }
  const name = img => { const m = (img.getAttribute("src") || "").match(/shape\/art\/([\w/-]+?)(?:_still)?\.webp/); return m ? m[1] : ""; };
  function scan(root){ (root.matches && root.matches("img") ? [root] : root.querySelectorAll("img")).forEach(i => { if (seen.has(i) || !SET.has(name(i)) || i.closest("[data-still]") || i.classList.contains("tart") && !i.closest(".lead")) return; seen.add(i); const k = name(i); ready.has(k) && !i.closest("[data-popin]") ? swap(i, k, ready.get(k)) : near.observe(i); }); }
  window.scAlive = scan; window.scAlive.live = live; window.scAlive.frame = draw;
  const boot = () => { scan(document); new MutationObserver(ms => ms.forEach(m => m.addedNodes.forEach(q => { if (q.nodeType === 1) scan(q); }))).observe(document.body, {childList: true, subtree: true}); };
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", boot); else boot();
})();
