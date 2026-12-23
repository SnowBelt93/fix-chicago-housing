/* The living city on the home page: a sharp picture of downtown in the season and hour it is right now (when.js picks it), with the traffic,
   trains, boats and everything else that moves drawn on top (shape/live.js). The view drifts slowly and can be dragged; picking a problem flies
   the camera in. A few things answer a tap. Art: tools/art/real -> shape/art/home/. Everything holds still for people who turn motion off. */
(function(){
  const $ = i => document.getElementById(i), city = $("city"), pic = $("pic"), fit = $("fit"), pins = $("pins"), tags = $("tags"), still = $("still");
  const RM = matchMedia("(prefers-reduced-motion: reduce)").matches, DIR = "/shape/art/home/", ASPECT = 3040 / 1600, clamp = (a, v, b) => Math.max(a, Math.min(b, v));
  let at = null, turn = 0, seen = true, W = 1, H = 1, w = 1, h = 1, pan = .3, drag = null, drift = !RM, live = null;
  const look = () => city.dataset.look, part = i => look().split("-")[i];

  /* where each topic is (share of the picture), how near the camera goes on a computer and on a phone, and how high on the screen it sits */
  const VIEW = {housing: [.2393, .150, 2.35, 1.5, .36], transit: [.6579, .4226, 8.6, 6.4, .4], budget: [.6239, .3777, 3.7, 3.3, .46], pensions: [.5023, .2608, 3.1, 2.8, .46], bears: [.0577, .3416, 2.9, 2.6, .22]};

  /* camera: the picture always covers the screen. cam eases toward goal(); the picture, the markers and the drawing share it */
  const cam = {x: 0, y: 0, z: 1}; let fly = null, t0Pan = 0, frame = 0;
  let TG = [];                                                              // the labels sit on the screen, not in the zoomed picture, so their text stays sharp
  function lay(){
    const cin = city.querySelector(".cin"), wh = $("whole"), to = pic.clientWidth <= 640 ? city : cin; if (wh.parentNode !== to) to.prepend(wh);
    TG = [...tags.children].map(e => { const c = getComputedStyle(e); return [e, c.getPropertyValue("--x") / 100, c.getPropertyValue("--y") / 100]; });
    W = pic.clientWidth; H = pic.clientHeight; w = Math.max(W * 1.07, H * ASPECT); h = w / ASPECT; [fit, pins].forEach(e => e.style.cssText = `width:${w}px;height:${h}px;left:0;top:0`);
    if (live) live.size(W, H, Math.min(2, devicePixelRatio || 1)); Object.assign(cam, goal()); fly = null; put(); crisp(!!at); if (RM) paint(performance.now());
  }
  function goal(){
    if (!at) return {x: -(w - W) * pan, y: -Math.max(0, h - H) * (W <= 640 ? .1 : .5), z: 1};
    const ph = W <= 640, [sx, sy, z0, z1, ty0] = VIEW[at], left = !ph && sx < .3, z = ph ? z1 : z0, tx = ph ? .5 : .66, ty = ph ? .275 : ty0;
    return {x: clamp(W - w * z, W * tx - sx * w * z, 0), y: clamp(H - h * z, H * ty - sy * h * z, 0), z};
  }
  function put(){ if (at) TG.forEach(([e, x, y]) => { const hw = e.offsetWidth / 2 + 12; e.style.left = Math.round(clamp(hw, cam.x + x * w * cam.z, W - hw)) + "px"; e.style.top = Math.round(cam.y + y * h * cam.z) + "px"; }); const t = `translate(${cam.x}px,${cam.y}px) scale(${cam.z})`; fit.style.transform = t; pins.style.transform = t; }
  /* while it moves the picture is its own layer (smooth); once a close-up has arrived it's redrawn at full sharpness */
  const crisp = on => { fit.style.willChange = on ? "auto" : "transform"; };
  function go(ms){ crisp(false); fly = RM || !ms ? null : {a: {...cam}, t: performance.now(), ms}; if (!fly){ Object.assign(cam, goal()); put(); crisp(!!at); if (RM) paint(performance.now()); } wake(); }
  const ease = t => t < .5 ? 4 * t * t * t : 1 - (2 - 2 * t) ** 3 / 2;
  /* the picked topic stands out: a sharp close-up of its place (tools/art/real/zoom.py) with the rest dimmed fades in over the picture. City Hall, the Board of Trade and Clark/Lake
     are hidden from this side, so there the towers in front are cut down. Housing builds The 78's plan group by group; Transit lays the eight L lines over the city. */
  const dim = $("dim"), hl = $("hl"); let since = 0, net = null;
  const img = src => new Promise((ok, no) => { const i = new Image(); i.onload = () => ok(i); i.onerror = no; i.src = src; });
  function show_(k, swap){
    const id = turn; dim.style.opacity = k ? 1 : 0; const old = [...hl.children]; const gone = () => old.forEach(e => { e.style.opacity = 0; setTimeout(() => e.remove(), 700); }); if (!swap) since = performance.now(); if (!k){ gone(); if (live) live.zone(null); return; }
    if (!live) return; const b = live.D.zooms[k], D = live.D, e = document.createElement("div"), pc = v => v * 100 + "%", f = DIR + "zoom-" + look() + "-" + k, n = k === "housing" ? 5 : 0; if (!b) return gone(); if (!swap) gone();
    Object.assign(e.style, {left: pc(b[0] / D.w), top: pc(b[1] / D.h), width: pc(b[2] / D.w), height: pc(b[3] / D.h)});
    if (k === "transit" && !net) fetch(DIR + "live-net.json").then(r => r.json()).then(q => { net = q; if (RM) paint(performance.now()); }).catch(() => {});
    Promise.all([img(f + ".webp"), ...Array.from({length: n}, (_, i) => img(`${f}-${i + 1}.webp`))]).then(I => {
      if (id !== turn || at !== k) return; I.forEach((i, j) => { i.alt = ""; if (j) i.style.transitionDelay = swap ? "0s" : 1.1 + j * .32 + "s"; e.append(i); }); hl.append(e); void e.offsetWidth; e.classList.add("in"); if (swap) setTimeout(gone, 500);
    }).catch(() => {});
    if (!swap) Promise.all(["g", "l", "m"].map(q => img(`${DIR}live-z-${k}-${q}.webp`))).then(([g, l, m]) => { if (id === turn && at === k) live.zone({box: b, g, l, m}); if (RM) paint(performance.now()); }).catch(() => {});
  }
  function extra(now){
    if (at !== "transit" || !net) return; const g = live.g, D = live.D, k = w * cam.z / D.w * live.dpr(), d = live.dpr(), t = RM ? 1e6 : now - since - 900; if (t < 0) return;
    g.setTransform(k, 0, 0, k, d * cam.x, d * cam.y); g.lineCap = "butt"; g.lineJoin = "round"; const a = Math.min(1, t / 900), P = net.map(([c, s, p]) => { if (!p.path){ p.path = new Path2D(); for (let i = 0; i < p.length; i += 2) i ? p.path.lineTo(p[i], p[i + 1]) : p.path.moveTo(p[i], p[i + 1]); } return [c, s, p.path]; });
    const [cx, cy] = [.6565 * D.w, .4226 * D.h], fade = c => { const q = g.createRadialGradient(cx, cy, 58, cx, cy, 84); q.addColorStop(0, c + "00"); q.addColorStop(1, c); return q; };      // the lines run into the station and leave it clear
    g.globalAlpha = a; g.strokeStyle = fade("#ffffff"); g.lineWidth = 2.8; P.forEach(([, s, p]) => { if (!s) g.stroke(p); });
    P.forEach(([c, s, p]) => { g.globalAlpha = s ? .9 * a : a; g.strokeStyle = fade(c); g.lineWidth = s ? 1.7 : 1.75; g.setLineDash(s ? [6, 3.4] : []); g.stroke(p); });
    g.strokeStyle = fade("#ffffff"); g.lineWidth = .8; g.setLineDash([7, 60]); P.forEach(([, s, p], i) => { g.lineDashOffset = -now / 60 * (i % 2 ? 1 : -1) + i * 23; g.stroke(p); }); g.setLineDash([]); g.globalAlpha = 1;
  }
  function paint(now){ if (live) live.draw(now, {x: cam.x, y: cam.y, k: w * cam.z / live.D.w}, RM); if (live && at) extra(now); if (live && acts.length) stage(now); }
  function tick(now){
    frame = 0; if (!seen || document.hidden) return;
    if (fly){ const u = clamp(0, (now - fly.t) / fly.ms, 1), e = ease(u), g = goal(), a = fly.a, z = a.z * (g.z / a.z) ** e, q = Math.abs(g.z - a.z) < .01 ? e : (z - a.z) / (g.z - a.z); cam.z = z; cam.x = a.x + (g.x - a.x) * q; cam.y = a.y + (g.y - a.y) * q; if (u >= 1){ fly = null; settle(now); crisp(!!at); } put(); }
    else if (drift && !at && w > W + 8 && !drag){ pan = .5 + .46 * Math.sin(t0Pan + (now - t0Pan0) / (W <= 640 ? 24000 : 20000)); Object.assign(cam, goal()); put(); }
    paint(now); if (live){ const p = live.train(), b = $("egT"); if (p && b && now - egAt > 120){ egAt = now; b.style.left = p[0] / 40 + "%"; b.style.top = p[1] / live.D.h * 100 + "%"; } }
    if (!RM) wake();
  }
  let t0Pan0 = 0, egAt = 0; const settle = now => { t0Pan = Math.asin(clamp(-1, (pan - .5) / .46, 1)); t0Pan0 = now; }, wake = () => { if (!frame && !RM) frame = requestAnimationFrame(tick); };
  let rest = 0;
  pic.addEventListener("pointerdown", e => { if (!at) drag = {x: e.clientX, pan, on: false}; });
  addEventListener("pointermove", e => { if (!drag) return; const d = e.clientX - drag.x; if (!drag.on && Math.abs(d) < 7) return; if (!drag.on){ drag.on = true; drift = false; clearTimeout(rest); } pan = clamp(0, drag.pan - d / Math.max(1, w - W), 1); fly = null; Object.assign(cam, goal()); put(); if (RM) paint(performance.now()); });
  ["pointerup", "pointercancel"].forEach(n => addEventListener(n, () => { if (drag && drag.on){ pic.dataset.dragged = 1; setTimeout(() => delete pic.dataset.dragged, 60); rest = setTimeout(() => { settle(performance.now()); drift = !RM; }, 7000); } drag = null; }));

  function pick(k){
    const id = ++turn; at = k; city.classList.toggle("zoom", !!k); city.dataset.at = k || ""; $("whole").hidden = !k;
    city.querySelectorAll(".hh").forEach(e => e.hidden = e.dataset.k !== (k || "all")); city.querySelectorAll(".pi").forEach(e => e.hidden = e.dataset.k !== k);
    city.querySelectorAll(".pk").forEach(e => e.setAttribute("aria-pressed", e.dataset.k === k));
    show_(k); go(1500); if (!k) return;
    if (k === "budget" && !touched && !RM) setTimeout(() => id === turn && nudge(id), 900);
  }

  /* scrolling: the page slides up over the picture, which dims; nothing is drawn once it's covered */
  let near_ = true, open_ = true; const cinE = city.querySelector(".cin"), veil = $("veil"), look2 = () => { const v = near_ && open_; if (v !== seen){ seen = v; settle(performance.now()); wake(); fall(); } };
  function slid(){ const p = clamp(0, scrollY / Math.max(1, H), 1); veil.style.opacity = p * .55; if (!RM){ cinE.style.transform = p ? `translateY(${-p * 46}px)` : ""; } cinE.style.opacity = clamp(0, 1.15 - p * 1.7, 1); open_ = p < .97; look2(); }
  addEventListener("scroll", slid, {passive: true}); slid();
  document.addEventListener("visibilitychange", () => { settle(performance.now()); wake(); fall(); });
  new IntersectionObserver(es => { near_ = es[es.length - 1].isIntersecting; look2(); }).observe(pic);
  fetch(DIR + "live.json").then(r => r.json()).then(D => { live = SCLive($("live"), D, {base: DIR + "live", ready: () => RM && paint(performance.now()), look, get fountain(){ return fountainOn(); }}); live.size(W, H, Math.min(2, devicePixelRatio || 1)); if (RM) paint(performance.now()); wake(); }).catch(() => {});
  const fountainOn = () => { const s = part(0), t = SCWhen.chi(new Date()), n = t.getMonth() * 100 + t.getDate(); return s === "summer" || (s === "fall" && (n < 1015 || SCWhen.season(new Date()) !== "fall")); };      // it runs from early May to mid October

  /* budget slider */
  const rng = $("gapR"); let touched = false, shut = false;
  function show(v){ const left = 919 - v, n = left ? "$" + left + "M" : "Balanced.", t = left ? "short in the 2027 city budget" : "That was the easy part. Now choose who pays."; rng.style.setProperty("--p", v / 9.19 + "%"); if ($("gapN").textContent !== n) $("gapN").textContent = n; if ($("gapT").textContent !== t) $("gapT").textContent = t; }
  function nudge(id){ const t0 = performance.now(); (function s(now){ if (id !== turn || touched) return; const t = clamp(0, (now - t0) / 1500, 1), v = Math.round(190 * Math.sin(Math.PI * t)); rng.value = v; show(v); if (t < 1) requestAnimationFrame(s); })(t0); }      // shows once that it moves
  rng.addEventListener("input", () => { touched = true; show(+rng.value); const done = +rng.value >= 919; if (done && !shut && window.scBurst) scBurst($("gapN")); shut = done; });

  /* season and hour buttons */
  const IC = {day: '<circle cx="12" cy="12" r="4"/><path d="M12 2.5v2.4M12 19.1v2.4M2.5 12h2.4M19.1 12h2.4M5.3 5.3L7 7M17 17l1.7 1.7M5.3 18.7L7 17M17 7l1.7-1.7"/>', night: '<path d="M20 14.2A8.3 8.3 0 1 1 9.8 4a6.6 6.6 0 0 0 10.2 10.2z"/>', dawn: '<path d="M3 18h18M7 18a5 5 0 0 1 10 0M12 3v6M9.600 5.400L12 3l2.400 2.400M4.800 10.800l1.600 1.600M19.200 10.800l-1.600 1.600M7 21.500h10"/>', dusk: '<path d="M3 18h18M7 18a5 5 0 0 1 10 0M12 3v6M9.600 6.600L12 9l2.400-2.400M4.800 10.800l1.600 1.600M19.200 10.800l-1.600 1.600M7 21.500h10"/>',
    winter: '<path d="M12 2.5v19M3.8 7.2l16.4 9.6M20.2 7.2L3.8 16.8M9.6 4l2.4 2.3L14.4 4M9.6 20l2.4-2.3 2.4 2.3"/>', fall: '<path d="M5 19C4 10 9 4.5 20 4c.4 10-4.6 16-13 14.6M5 21c.6-4.4 3.4-8 8-10"/>', spring: '<circle cx="12" cy="12" r="2.4"/><path d="M12 9.6c-3-1.600-2.400-6 0-6s3 4.400 0 6zM14.300 11.200c.700-3.400 5-4 5.700-1.800s-2.900 4.300-5.700 1.800zM13.400 14c3.400.400 5.200 4.300 3.400 5.700s-4.700-1.900-3.400-5.700zM10.600 14c1.300 3.800-1.600 7.100-3.400 5.700s0-5.300 3.400-5.700zM9.700 11.200c-2.800 2.500-6.400.400-5.700-1.800s5-1.600 5.700 1.800z"/>', summer: '<path d="M4 13a8 8 0 0 1 16 0zM12 5V3.500M12 13v6a2 2 0 0 0 4 0"/>', holiday: '<path d="M12 3l4.500 6H14l4 5h-3l3.500 4.500h-13L9 14H6l4-5H7.500zM12 18.500V21.500"/>'};
  const svg = n => `<svg viewBox="0 0 24 24" aria-hidden="true">${IC[n]}</svg>`, ORDER = {spring: "summer", green: "summer", summer: "fall", fall: "winter", winter: "spring", holiday: "spring"}, HOURS = {dawn: "day", day: "dusk", dusk: "night", night: "dawn"};
  const nextS = () => part(0) === "fall" && SCWhen.season(new Date()) === "holiday" ? "holiday" : ORDER[part(0)];
  function icons(){ $("lkS").innerHTML = svg(nextS()); $("lkH").innerHTML = svg(HOURS[part(1)]); }
  let worn = 0;
  function wear(l){ const id = ++worn, im = new Image(); im.onload = () => { if (id !== worn) return; const g = still.cloneNode(); g.removeAttribute("id"); g.alt = ""; still.after(g); g.animate([{opacity: 1}, {opacity: 0}], RM ? 1 : 900).onfinish = () => g.remove(); city.dataset.look = l; still.src = im.src; icons(); if (at) show_(at, true); F = []; fall(); if (RM) paint(performance.now()); }; im.src = DIR + "city-" + l + ".webp"; }
  $("lkS").onclick = () => wear(SCWhen.fix(nextS(), part(1))); $("lkH").onclick = () => wear(SCWhen.fix(part(0) === "green" ? "spring" : part(0), HOURS[part(1)]));

  /* what is in the air: snow, petals, leaves */
  const sn = $("flakes"), sc = sn.getContext("2d"), AIR = {winter: [1, 14, "#fff"], holiday: [1, 14, "#fff"], fall: [.16, 24, "#d9822f", "#c1452b", "#e6b13c"], spring: [.16, 15, "#f7c9d5", "#fbe1e8"], green: [.16, 15, "#f7c9d5", "#fbe1e8"]}; let F = [], falling = false;
  function fall(){
    if (falling || RM || !AIR[part(0)]) return sc.clearRect(0, 0, sn.width, sn.height); falling = true; let last = performance.now();
    (function s(now){
      const A = AIR[part(0)], D = Math.min(2, devicePixelRatio || 1); if (!A || !seen || document.hidden){ falling = false; sc.clearRect(0, 0, sn.width, sn.height); return; }
      if (sn.width !== Math.round(W * D) || sn.height !== Math.round(H * D)){ sn.width = Math.round(W * D); sn.height = Math.round(H * D); }
      sc.setTransform(D, 0, 0, D, 0, 0); sc.clearRect(0, 0, W, H); const dt = Math.min(50, now - last) / 1000, snow = A[0] === 1, n = Math.round(Math.min(120, W * H / 7500) * A[0]); last = now;
      while (F.length < n) F.push({x: Math.random(), y: Math.random(), r: snow ? .8 + Math.random() * 1.9 : 2.2 + Math.random() * 1.8, p: Math.random() * 6, c: A[2 + Math.floor(Math.random() * (A.length - 2))]});
      F.forEach(f => { f.y += (A[1] + f.r * 11) * dt / H; f.x += (snow ? 0 : 16) * dt / W; if (f.y > 1.02){ f.y = -.02; f.x = Math.random(); } const x = (f.x % 1) * W + Math.sin(now / 1100 + f.p) * (snow ? 8 : 16), y = f.y * H; sc.fillStyle = f.c; sc.globalAlpha = snow ? .85 : .9; sc.beginPath(); snow ? sc.arc(x, y, f.r, 0, 7) : sc.ellipse(x, y, f.r * 1.5, f.r * (.35 + .5 * Math.abs(Math.sin(now / 500 + f.p))), now / 900 + f.p, 0, 7); sc.fill(); });
      requestAnimationFrame(s); })(last);
  }

  /* things to find: fireworks off the pier, lightning on the tall tower, the fountain's big show, a touchdown, stars over the planetarium, the train's bell */
  let acts = [], g = null;
  function act(f, ms){ if (live){ acts.push({f, ms, t0: performance.now()}); wake(); } }
  function stage(now){ g = live.g; const k = w * cam.z / 1000, d = live.dpr(); g.setTransform(d * k, 0, 0, d * k, d * cam.x, d * cam.y); acts = acts.filter(a => { const t = (now - a.t0) / a.ms; if (t >= 1) return false; if (t >= 0) a.f(t); return true; }); }      // drawn on a 1000-wide picture
  const spot = e => live.at[e].map(v => v / 4);
  const glow = (x, y, r, c, a) => { const q = g.createRadialGradient(x, y, 0, x, y, r); q.addColorStop(0, c); q.addColorStop(1, "rgba(0,0,0,0)"); g.globalAlpha = a; g.fillStyle = q; g.fillRect(x - r, y - r, 2 * r, 2 * r); };
  function shell(x, y, x1, y1, c, wait, big){
    const P = Array.from({length: 84}, (_, i) => [i / 84 * 6.283 + Math.random() * .12, big * (i % 3 ? .82 + Math.random() * .22 : .42 + Math.random() * .2)]);
    setTimeout(() => act(t => {
      g.globalCompositeOperation = "lighter";
      if (t < .26){ const u = t / .26, X = x + (x1 - x) * u, Y = y + (y1 - y) * (1 - (1 - u) ** 2); glow(X, Y, 5, "#ffdf9e", 1); }
      else { const u = (t - .26) / .74, e = 1 - (1 - u) ** 3.2, e0 = Math.max(0, 1 - (1 - Math.max(0, u - .09)) ** 3.2), f = u < .55 ? 1 : 1 - (u - .55) / .45; if (u < .16) glow(x1, y1, big * 1.7, c, .85 * (1 - u / .16)); g.lineCap = "round"; g.lineWidth = 1.9;
        P.forEach(([a, r], i) => { const C = Math.cos(a), S = Math.sin(a), d = 26 * u * u; g.globalAlpha = f * (u > .6 && i % 2 ? .4 + .6 * Math.random() : 1); g.strokeStyle = i % 3 ? c : "#fff3d6"; g.beginPath(); g.moveTo(x1 + C * r * e0, y1 + S * r * e0 + d * .8); g.lineTo(x1 + C * r * e, y1 + S * r * e + d); g.stroke(); }); }
      g.globalAlpha = 1; g.globalCompositeOperation = "source-over"; }, 2600), wait);
  }
  function fireworks(n){
    const [x, y] = spot("wheel"), C = ["#ff4d5a", "#ffc233", "#41b6e6", "#a98bff", "#4fd67c", "#ff8a3d"], ms = n * 420 + 2600;
    act(t => { g.fillStyle = `rgba(6,12,38,${.5 * Math.min(1, t * 9, (1 - t) * 6)})`; g.fillRect(0, 0, 1000, 1000 / ASPECT); }, ms);      // the city dims while they go off
    for (let i = 0; i < n; i++) shell(x, y - 8, x - 120 + ((i * 97) % 260), y - 130 - ((i * 61) % 150), C[i % 6], i * 420, 52 + (i * 29) % 40);
  }
  const EGGS = {
    wheel: ["Fireworks off Navy Pier", () => fireworks(9)],
    willis: ["Willis Tower gets hit by lightning every year", () => { const [x, y] = spot("willis_a"), B = [[x, y]]; while (B[B.length - 1][1] > -10){ const [a, b] = B[B.length - 1]; B.push([a + (Math.random() - .5) * 13, b - 7 - Math.random() * 7]); } act(t => { const k = t < .12 || (t > .2 && t < .3) || (t > .38 && t < .62) ? 1 - t * .7 : 0; if (!k) return; g.fillStyle = `rgba(225,235,255,${.3 * k})`; g.fillRect(0, 0, 1000, 1000 / ASPECT); g.strokeStyle = `rgba(255,255,255,${k})`; g.lineJoin = "round"; [[5, .25], [1.6, 1]].forEach(([l, o]) => { g.globalAlpha = o; g.lineWidth = l; g.beginPath(); B.forEach(([a, b], i) => i ? g.lineTo(a, b) : g.moveTo(a, b)); g.stroke(); }); g.globalAlpha = 1; }, 900); }],
    fountain: ["Buckingham Fountain shoots 150 feet up", () => live.show(), () => fountainOn() ? "" : "Buckingham Fountain is off until May"],
    soldier: ["Touchdown!", () => { const [x, y] = spot("soldier"), C = ["#ffffff", "#41b6e6", "#ffc233", "#e4002b"]; act(t => { const u = Math.min(1, t / .5), X = x - 34 + 56 * u, Y = y + 6 - 150 * u * (1 - u); if (t < .5){ g.save(); g.translate(X, Y); g.rotate(-.9 + 1.8 * u); g.fillStyle = "#7a4326"; g.beginPath(); g.ellipse(0, 0, 4.4, 2.5, 0, 0, 7); g.fill(); g.strokeStyle = "#fff"; g.lineWidth = .6; g.beginPath(); g.moveTo(-1.7, 0); g.lineTo(1.7, 0); g.stroke(); g.restore(); } else { const v = (t - .5) / .5; for (let i = 0; i < 90; i++){ const a = i * 2.4, r = (18 + (i * 37) % 52) * (1 - (1 - v) ** 2); g.globalAlpha = 1 - v * v; g.fillStyle = C[i % 4]; g.fillRect(x + Math.cos(a) * r, y - 12 + Math.sin(a) * r * .6 + 46 * v * v - 26 * v, 1.7, 1.1 + Math.abs(Math.sin(v * 14 + i))); } g.globalAlpha = 1; } }, 2800); }],
    adler: ["The first planetarium in the Americas, 1930", () => { const [x, y] = spot("adler"), S = [[-14, -34], [4, -52], [22, -44], [34, -66], [56, -60], [66, -84], [44, -92], [34, -66]], X0 = Math.max(x, 24) + 4; act(t => { const k = Math.min(1, t * 6, (1 - t) * 5), q = g.createRadialGradient(x, y - 40, 10, x, y - 40, 190); q.addColorStop(0, `rgba(8,14,46,${.8 * k})`); q.addColorStop(1, "rgba(8,14,46,0)"); g.fillStyle = q; g.fillRect(x - 200, y - 240, 400, 400); for (let i = 0; i < 60; i++){ const a = i * 2.4, r = 12 + (i * 53) % 130; g.globalAlpha = k * (.35 + .6 * Math.abs(Math.sin(t * 9 + i))); g.fillStyle = "#fff"; g.fillRect(x + Math.cos(a) * r, y - 40 + Math.sin(a) * r * .7, 1, 1); } g.globalAlpha = k; const n = Math.min(S.length - 1, t * 1.8 * (S.length - 1)); g.strokeStyle = "rgba(150,200,255,.9)"; g.lineWidth = .8; g.beginPath(); S.forEach(([a, b], i) => { if (i > n) return; i ? g.lineTo(X0 + a, y + b) : g.moveTo(X0 + a, y + b); }); g.stroke(); S.forEach(([a, b], i) => { if (i <= n) glow(X0 + a, y + b, 5, "#dff0ff", k); }); g.globalAlpha = 1; }, 4600); }],
    train: ["Ding dong. Doors closing.", () => { const p = live.train(), [x, y] = p ? [p[0] / 4, p[1] / 4] : spot("train"); [0, 260].forEach(d => setTimeout(() => act(t => { g.strokeStyle = `rgba(65,182,230,${1 - t})`; g.lineWidth = 2.4; g.beginPath(); g.arc(x, y, 3 + 20 * t, 0, 7); g.stroke(); }, 900), d)); }]};
  EGGS.crane = ["Nearly 400 apartments are going up at 1010 S. Wells", () => { const [x, y] = spot("crane"), X = x + 9; act(t => { const u = Math.min(1, t / .75), e = u < .5 ? 2 * u * u : 1 - (2 - 2 * u) ** 2 / 2, Y = y + 16 - 42 * e; g.globalAlpha = Math.min(1, (1 - t) * 6); g.strokeStyle = "#2b2e31"; g.lineWidth = .7; g.beginPath(); g.moveTo(X, y - 32); g.lineTo(X, Y - 3); g.lineTo(X - 5, Y); g.moveTo(X, Y - 3); g.lineTo(X + 5, Y); g.stroke(); g.fillStyle = "#e07a2e"; g.fillRect(X - 7, Y, 14, 2.4); g.globalAlpha = 1; }, 3000); }];
  EGGS.fire = ["Goal! The Fire’s new stadium opens in 2028", () => { const [x, y] = spot("fire"), C = ["#ffffff", "#41b6e6", "#e4002b", "#1b2a4a"]; act(t => { const u = Math.min(1, t / .5), X = x + 20 - 38 * u, Y = y + 8 - 120 * u * (1 - u) - 8 * u; if (t < .5){ g.save(); g.translate(X, Y); g.rotate(u * 9); g.fillStyle = "#fff"; g.strokeStyle = "#20252b"; g.lineWidth = .5; g.beginPath(); g.arc(0, 0, 3.3, 0, 7); g.fill(); g.stroke(); g.fillStyle = "#20252b"; for (let i = 0; i < 5; i++){ g.beginPath(); g.arc(Math.cos(i * 1.257) * 2.1, Math.sin(i * 1.257) * 2.1, .75, 0, 7); g.fill(); } g.beginPath(); g.arc(0, 0, .9, 0, 7); g.fill(); g.restore(); } else { const v = (t - .5) / .5; for (let i = 0; i < 90; i++){ const a = i * 2.4, r = (16 + (i * 37) % 48) * (1 - (1 - v) ** 2); g.globalAlpha = 1 - v * v; g.fillStyle = C[i % 4]; g.fillRect(x + Math.cos(a) * r, y - 8 + Math.sin(a) * r * .6 + 46 * v * v - 26 * v, 1.7, 1.1 + Math.abs(Math.sin(v * 14 + i))); } g.globalAlpha = 1; } }, 2800); }];
  let found; try { found = new Set(JSON.parse(localStorage.getItem("sc-home-found") || "[]")); } catch(_) { found = new Set(); }
  let hush = 0;
  function egg(k){
    if (!live) return; let [t, f, off] = EGGS[k]; const no = off && off(); if (no) t = no; else if (!RM) f(); const fresh = !found.has(k); found.add(k); try { localStorage.setItem("sc-home-found", JSON.stringify([...found])); } catch(_) {}
    const e = $("egg"), n = Object.keys(EGGS).length; e.hidden = true; e.textContent = t; if (fresh){ const s = document.createElement("small"); s.textContent = found.size === n ? "You found all " + n + " surprises" : "Surprise " + found.size + " of " + n; e.append(s); } void e.offsetWidth; e.hidden = false; clearTimeout(hush); hush = setTimeout(() => e.hidden = true, 3600);
  }
  { const d = SCWhen.chi(new Date()), m = d.getMonth(), hr = d.getHours(); if (!RM && ((m === 6 && d.getDate() === 4 && hr >= 21) || (m === 0 && d.getDate() === 1 && hr === 0) || (part(0) === "summer" && (d.getDay() === 3 ? hr === 21 : d.getDay() === 6 && hr === 22)))) setTimeout(() => live && fireworks(14), 4000); }      // summer Wednesdays and Saturdays, the Fourth, New Year

  city.addEventListener("click", e => { if (pic.dataset.dragged) return; const g_ = e.target.closest(".eg"); if (g_) return egg(g_.dataset.e); const b = e.target.closest(".pk,.spot"); if (b) pick(at === b.dataset.k && b.matches(".pk") ? null : b.dataset.k); });
  $("whole").onclick = () => pick(null); addEventListener("keydown", e => { if (e.key === "Escape" && at) pick(null); });
  city.querySelectorAll(".pk").forEach(b => { const s = pins.querySelector(`.spot[data-k=${b.dataset.k}]`); b.onpointerenter = e => { if (e.pointerType === "mouse") s.classList.add("hot"); }; b.onpointerleave = () => s.classList.remove("hot"); });
  new ResizeObserver(lay).observe(pic); icons(); lay(); settle(performance.now()); fall(); show(0); wake(); setInterval(() => { if (!at && SCWhen.look === look()){ const n = SCWhen.fix(SCWhen.season(new Date()), SCWhen.hour(new Date())); if (n !== look()){ SCWhen.look = n; wear(n); } } }, 6e4);
})();
