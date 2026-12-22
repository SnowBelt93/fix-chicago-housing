/* The living city on the home page. A looping clip of the clay city in four looks (season x hour); picking a problem flies
   in and plays that problem's fix from a frame sheet (22 frames, 4 across, 720x480); Budget's sheet follows the slider.
   Art: tools/art/home_motion.py -> shape/art/home/. Everything holds still for people who turn motion off or save data. */
(function(){
  const $ = i => document.getElementById(i), city = $("city"), pic = $("pic"), cam = $("cam"), fit = $("fit"), still = $("still"), loop = $("loop"), cv = $("act"), cx = cv.getContext("2d");
  const RM = matchMedia("(prefers-reduced-motion: reduce)").matches, LITE = RM || !!(navigator.connection && navigator.connection.saveData);
  const DIR = "/shape/art/home/", COLS = 4, N = 22, FW = 720, FH = 480, SHEET = {};
  let at = null, turn = 0, seen = true;
  const look = () => city.dataset.look;

  /* frame sheets */
  function sheet(k){ const key = k + "-" + look(); return SHEET[key] || (SHEET[key] = new Promise((ok, no) => { const i = new Image(); i.onload = () => ok(i); i.onerror = () => { delete SHEET[key]; no(); }; i.src = DIR + key + ".webp"; })); }
  function frame(img, f){
    const a = Math.min(N - 1, Math.floor(f)), m = f - a, put = q => cx.drawImage(img, (q % COLS) * FW, Math.floor(q / COLS) * FH, FW, FH, 0, 0, FW, FH);
    cx.globalAlpha = 1; put(a); if (m > .02 && a < N - 1){ cx.globalAlpha = m; put(a + 1); cx.globalAlpha = 1; }
  }
  function play(img, id, ms){
    if (RM) return frame(img, N - 1);
    const t0 = performance.now();
    (function step(now){ if (id !== turn) return; const t = Math.min(1, Math.max(0, now - t0) / ms); frame(img, t * (N - 1)); if (t < 1) requestAnimationFrame(step); })(t0);
  }

  /* camera: the whole picture fits its box; flying in centers one spot */
  function lay(){
    const W = pic.clientWidth, H = pic.clientHeight, w = Math.min(W, H * 1.5), h = w / 1.5;
    fit.style.cssText = `width:${w}px;height:${h}px;left:${(W - w) / 2}px;top:${(H - h) / 2}px`;
    cv.style.width = w + "px"; aim();
  }
  function aim(){
    if (!at){ cam.style.transform = "none"; return; }
    const s = fit.querySelector(`.spot[data-k=${at}]`), z = 2.4, x = fit.offsetLeft + parseFloat(s.style.left) / 100 * fit.offsetWidth, y = fit.offsetTop + parseFloat(s.style.top) / 100 * fit.offsetHeight;
    cam.style.transform = `translate(${pic.clientWidth / 2 - x * z}px,${pic.clientHeight / 2 - y * z}px) scale(${z})`;
  }

  function pick(k, quiet){
    const id = ++turn; at = k; city.classList.toggle("zoom", !!k); city.classList.remove("clip"); $("whole").hidden = !k;
    city.querySelectorAll(".hh").forEach(e => e.hidden = e.dataset.k !== (k || "all")); city.querySelectorAll(".pi").forEach(e => e.hidden = e.dataset.k !== k);
    city.querySelectorAll(".pk").forEach(e => e.setAttribute("aria-pressed", e.dataset.k === k));
    aim(); run();
    if (!k) return;
    sheet(k).then(img => setTimeout(() => {
      if (id !== turn) return;
      if (k === "budget"){ have = want; frame(img, have); } else frame(img, RM ? N - 1 : 0);
      city.classList.add("clip"); setTimeout(() => id === turn && run(), 400);
      if (k !== "budget") play(img, id, quiet ? 1 : 2300); else if (!touched && !RM) nudge(id);
    }, RM || quiet ? 0 : 700)).catch(() => {});
  }

  /* the looping city: only the look on screen is downloaded, and it rests when nobody can see it */
  function run(){
    if (LITE) return;
    const want = seen && !document.hidden && !city.classList.contains("clip");
    if (!want) return loop.pause();
    const src = DIR + "city-" + look() + ".mp4";
    if (loop.dataset.src !== src){ loop.classList.remove("on"); loop.dataset.src = src; loop.src = src; }
    const p = loop.play(); if (p) p.catch(() => {});
  }
  loop.addEventListener("playing", () => loop.classList.add("on"));
  addEventListener("pointerdown", () => { if (loop.paused) run(); }, {once: true});          // Low Power Mode blocks autoplay until a touch
  document.addEventListener("visibilitychange", () => { run(); fall(); });
  new IntersectionObserver(es => { seen = es[es.length - 1].isIntersecting; run(); fall(); }).observe(pic);

  /* budget slider */
  const rng = $("gapR"); let want = 0, have = 0, busy = false, touched = false;
  function show(v){
    const left = 919 - v; rng.style.setProperty("--p", v / 9.19 + "%"); want = v / 919 * (N - 1);
    const n = left ? "$" + left + "M" : "Balanced", t = left ? "short in the 2027 city budget" : "That was the easy part. Now choose who pays."; if ($("gapN").textContent !== n) $("gapN").textContent = n; if ($("gapT").textContent !== t) $("gapT").textContent = t;
  }
  function follow(){ if (busy || at !== "budget") return; busy = true; sheet("budget").then(img => (function s(){ if (at !== "budget"){ busy = false; return; } have += (want - have) * (RM ? 1 : .3); if (Math.abs(want - have) < .02) have = want; frame(img, have); if (have !== want) requestAnimationFrame(s); else busy = false; })()).catch(() => busy = false); }
  function nudge(id){ const t0 = performance.now(); (function s(now){ if (id !== turn || touched) return; const t = Math.min(1, Math.max(0, now - t0) / 1500), v = Math.round(190 * Math.sin(Math.PI * t)); rng.value = v; show(v); follow(); if (t < 1) requestAnimationFrame(s); })(t0); }   // shows once that it moves
  let shut = false;
  rng.addEventListener("input", () => { touched = true; show(+rng.value); follow(); const done = +rng.value >= 919; if (done && !shut && window.scBurst) scBurst($("gapN")); shut = done; });

  /* season and hour */
  const IC = {sun: '<circle cx="12" cy="12" r="4"/><path d="M12 2.5v2.4M12 19.1v2.4M2.5 12h2.4M19.1 12h2.4M5.3 5.3L7 7M17 17l1.7 1.7M5.3 18.7L7 17M17 7l1.7-1.7"/>', moon: '<path d="M20 14.2A8.3 8.3 0 1 1 9.8 4a6.6 6.6 0 0 0 10.2 10.2z"/>',
    snow: '<path d="M12 2.5v19M3.8 7.2l16.4 9.6M20.2 7.2L3.8 16.8M9.6 4l2.4 2.3L14.4 4M9.6 20l2.4-2.3 2.4 2.3"/>', leaf: '<path d="M5 19C4 10 9 4.5 20 4c.4 10-4.6 16-13 14.6M5 21c.6-4.4 3.4-8 8-10"/>'}, svg = n => `<svg viewBox="0 0 24 24" aria-hidden="true">${IC[n]}</svg>`;
  const cold = () => look().startsWith("snow"), dark = () => look().endsWith("night");
  function icons(){ $("lkS").innerHTML = svg(cold() ? "leaf" : "snow"); $("lkH").innerHTML = svg(dark() ? "sun" : "moon"); }
  function wear(c, d){
    const l = c ? (d ? "snownight" : "snow") : d ? "night" : "day", im = new Image();
    im.onload = () => { city.dataset.look = l; still.src = im.src; loop.classList.remove("on"); icons(); fall(); run(); if (at){ const id = turn; sheet(at).then(img => id === turn && frame(img, at === "budget" ? have : N - 1)).catch(() => {}); } };
    im.src = DIR + "city-" + l + ".webp";
  }
  $("lkS").onclick = () => wear(!cold(), dark()); $("lkH").onclick = () => wear(cold(), !dark());

  /* snow, on the whole band */
  const sn = $("flakes"), sc = sn.getContext("2d"); let F = [], falling = false;
  function fall(){
    if (falling || RM || !cold()) return; falling = true; let last = performance.now();
    (function s(now){
      if (!cold() || !seen || document.hidden){ falling = false; if (!cold()) { F = []; sc.clearRect(0, 0, sn.width, sn.height); } return; }
      const W = city.clientWidth, H = city.clientHeight, d = Math.min(2, devicePixelRatio || 1); if (sn.width !== Math.round(W * d) || sn.height !== Math.round(H * d)){ sn.width = Math.round(W * d); sn.height = Math.round(H * d); }
      sc.setTransform(d, 0, 0, d, 0, 0); sc.clearRect(0, 0, W, H); const dt = Math.min(50, now - last) / 1000; last = now;
      const n = Math.min(130, Math.round(W * H / 5200)); while (F.length < n) F.push({x: Math.random(), y: Math.random(), r: .8 + Math.random() * 1.8, p: Math.random() * 6});
      sc.fillStyle = dark() ? "rgba(255,255,255,.8)" : "#fff"; sc.beginPath();
      for (const f of F){ f.y += (13 + f.r * 13) * dt / H; if (f.y > 1.01){ f.y = -.01; f.x = Math.random(); } const x = f.x * W + Math.sin(now / 1100 + f.p) * 8, y = f.y * H; sc.moveTo(x + f.r, y); sc.arc(x, y, f.r, 0, 7); }
      sc.fill(); requestAnimationFrame(s); })(last);
  }

  city.addEventListener("click", e => { const b = e.target.closest("[data-k]"); if (b && b.matches(".pk,.spot")) pick(at === b.dataset.k && b.matches(".pk") ? null : b.dataset.k); });
  $("whole").onclick = () => { pick(null); };
  addEventListener("keydown", e => { if (e.key === "Escape" && at) pick(null); });
  city.querySelectorAll(".pk").forEach(b => { const s = fit.querySelector(`.spot[data-k=${b.dataset.k}]`); b.onpointerenter = e => { if (e.pointerType === "mouse"){ s.classList.add("hot"); sheet(b.dataset.k).catch(() => {}); } }; b.onpointerleave = () => s.classList.remove("hot"); });
  new ResizeObserver(lay).observe(pic); icons(); lay(); fall(); show(0);
})();
