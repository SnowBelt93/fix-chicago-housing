/* The living city on the home page: a sharp picture of downtown in the season and hour it is right now (when.js picks it), with the traffic, trains, boats and everything else that moves
   drawn on top (shape/live.js). The news plays across it (shape/today.js): the words slide sideways and the camera goes to that story's place, six seconds each, round and round.
   Swiping, tapping a bar or an arrow stops it; the round button starts it again. A few things answer a tap. Art: tools/art/real -> shape/art/home/. Nothing moves by itself for people who turn motion off. */
(function(){
  const $ = i => document.getElementById(i), city = $("city"), pic = $("pic"), fit = $("fit"), pins = $("pins"), still = $("still"), dim = $("dim"), hl = $("hl"), trk = $("trk"), bars = $("bars"), play = $("play"), cap = $("cap");
  const RM = matchMedia("(prefers-reduced-motion: reduce)").matches, DIR = "/shape/art/home/", ASPECT = 3040 / 1600, clamp = (a, v, b) => Math.max(a, Math.min(b, v)), STAY = 6000;
  let seen = true, W = 1, H = 1, w = 1, h = 1, pan = .3, drift = !RM, live = null, frame = 0, t0 = 0, t1 = 0, egAt = 0;
  const look = () => city.dataset.look, part = i => look().split("-")[i], phone = () => W < 700;

  /* where each story's place is (share of the picture), how near the camera goes on a computer and on a phone, and what the picture shows there */
  const VIEW = {budget: [.6239, .3777, 3.7, 3.3, "City Hall"], housing: [.2393, .150, 2.6, 1.7, "The 78 as proposed", "Building heights are our estimate"], transit: [.6579, .4226, 7.4, 6.2, "Clark/Lake", "Six of the eight L lines stop here"], bears: [.0577, .3416, 3.7, 2.8, "Soldier Field"], race: [.5683, .3, 1.7, 1.45]};
  let at = null, turn = 0, fly = null, since = 0, net = null;
  const cam = {x: 0, y: 0, z: 1}, ease = t => t < .5 ? 4 * t * t * t : 1 - (2 - 2 * t) ** 3 / 2;
  const room = () => { const st = trk.children[i] && trk.children[i].firstElementChild; return st ? st.getBoundingClientRect().top - city.getBoundingClientRect().top : H * .5; };      // where the words start
  function goal(){
    if (!at) return {x: -(w - W) * pan, y: -Math.max(0, h - H) * (phone() ? .1 : .34), z: 1};
    const [sx, sy, z0, z1] = VIEW[at], z = phone() ? z1 : z0, tx = phone() ? .5 : .7, ty = phone() ? clamp(.2, (30 + room()) / 2 / H, .5) : at === "bears" ? .34 : .46;
    return {x: clamp(W - w * z, W * tx - sx * w * z, 0), y: clamp(H - h * z, H * ty - sy * h * z, 0), z};
  }
  function put(){ const t = `translate(${cam.x}px,${cam.y}px) scale(${cam.z})`; fit.style.transform = t; pins.style.transform = t; pins.style.setProperty("--iz", 1 / cam.z); }
  const crisp = on => { fit.style.willChange = on ? "auto" : "transform"; };      // a close-up that has arrived is redrawn at full sharpness
  function lay(){ W = pic.clientWidth; H = pic.clientHeight; w = Math.max(W * 1.07, H * ASPECT); h = w / ASPECT; [fit, pins].forEach(e => { e.style.width = w + "px"; e.style.height = h + "px"; }); if (live) live.size(W, H, Math.min(2, devicePixelRatio || 1)); fly = null; city.style.setProperty("--ct", room() + "px"); Object.assign(cam, goal()); put(); crisp(!!at); lock = performance.now() + 400; trk.scrollLeft = i * W; if (RM) paint(performance.now()); }
  function paint(now){ if (!live) return; live.draw(now, {x: cam.x, y: cam.y, k: w * cam.z / live.D.w}, RM); if (at === "transit") lines(now); if (acts.length) stage(now); }
  const settle = now => { t0 = Math.asin(clamp(-1, (pan - .5) / .46, 1)); t1 = now; }, wake = () => { if (!frame && !RM) frame = requestAnimationFrame(tick); };
  let was = 0;
  function tick(now){
    frame = 0; if (!seen || document.hidden){ was = 0; return; }
    if (fly){ const u = clamp(0, (now - fly.t) / fly.ms, 1), e = ease(u), g = goal(), a = fly.a, z = a.z * (g.z / a.z) ** e, q = Math.abs(g.z - a.z) < .01 ? e : (z - a.z) / (g.z - a.z); cam.z = z; cam.x = a.x + (g.x - a.x) * q; cam.y = a.y + (g.y - a.y) * q; if (u >= 1){ fly = null; settle(now); crisp(!!at); } put(); }
    else if (drift && !at && w > W + 8){ pan = .5 + .46 * Math.sin(t0 + (now - t1) / (phone() ? 24000 : 20000)); Object.assign(cam, goal()); put(); }
    if (was) count(Math.min(100, now - was)); was = now;
    paint(now); if (live){ const p = live.train(), b = $("egT"); if (p && b && now - egAt > 120){ egAt = now; b.style.left = p[0] / 40 + "%"; b.style.top = p[1] / live.D.h * 100 + "%"; } } wake();
  }
  new IntersectionObserver(es => { const v = es[es.length - 1].isIntersecting; if (v !== seen){ seen = v; settle(performance.now()); wake(); fall(); } }, {threshold: .35}).observe(pic);
  document.addEventListener("visibilitychange", () => { if (!document.hidden){ settle(performance.now()); wake(); fall(); } });
  const fountainOn = () => { const s = part(0), t = SCWhen.chi(new Date()), n = t.getMonth() * 100 + t.getDate(); return s === "summer" || (s === "fall" && (n < 1015 || SCWhen.season(new Date()) !== "fall")); };      // it runs from early May to mid October
  fetch(DIR + "live.json").then(r => r.json()).then(D => { live = SCLive($("live"), D, {base: DIR + "live", ready: () => RM && paint(performance.now()), look, get fountain(){ return fountainOn(); }}); live.size(W, H, Math.min(2, devicePixelRatio || 1)); if (at) near(at); if (RM) paint(performance.now()); wake(); }).catch(() => {});

  /* the close-up: a sharp picture of the place (tools/art/real/zoom.py) fades in over the city. City Hall and Clark/Lake are hidden from this side, so the towers in front are cut down there.
     Housing builds The 78's plan group by group; Getting around lays the eight L lines over the streets. */
  const got = {}, img = src => got[src] = got[src] || new Promise((ok, no) => { const m = new Image(); m.onload = () => ok(m); m.onerror = () => { delete got[src]; no(src); }; m.src = src; });
  const files = k => [`${DIR}zoom-${look()}-${k}.webp`, ...Array.from({length: k === "housing" ? 5 : 0}, (_, j) => `${DIR}zoom-${look()}-${k}-${j + 1}.webp`)];
  function near(k, swap){
    const id = turn, old = [...hl.children], gone = () => old.forEach(e => { e.style.opacity = 0; setTimeout(() => e.remove(), 700); }), b = live && k && live.D.zooms[k]; dim.style.opacity = b ? 1 : 0; if (!swap) since = performance.now();
    if (!b){ gone(); if (live) live.zone(null); return; }
    const D = live.D, e = document.createElement("div"), pc = v => v * 100 + "%"; if (!swap) gone(); Object.assign(e.style, {left: pc(b[0] / D.w), top: pc(b[1] / D.h), width: pc(b[2] / D.w), height: pc(b[3] / D.h)});
    if (k === "transit" && !net) fetch(DIR + "live-net.json").then(r => r.json()).then(q => { net = q; if (RM) paint(performance.now()); }).catch(() => {});
    Promise.all(files(k).map(img)).then(I => { if (id !== turn || at !== k) return; I.forEach((m, j) => { const c = m.cloneNode(); c.alt = ""; if (j) c.style.transitionDelay = swap ? "0s" : 1 + j * .28 + "s"; e.append(c); }); hl.append(e); void e.offsetWidth; e.classList.add("in"); if (swap) setTimeout(gone, 500); }).catch(() => {});
    if (!swap) Promise.all(["g", "l", "m"].map(q => img(`${DIR}live-z-${k}-${q}.webp`))).then(([g, l, m]) => { if (id === turn && at === k) live.zone({box: b, g, l, m}); if (RM) paint(performance.now()); }).catch(() => {});
  }
  function lines(now){
    if (!net) return; const g = live.g, D = live.D, k = w * cam.z / D.w * live.dpr(), d = live.dpr(), t = RM ? 1e6 : now - since - 900; if (t < 0) return;
    g.setTransform(k, 0, 0, k, d * cam.x, d * cam.y); g.lineCap = "butt"; g.lineJoin = "round"; const a = Math.min(1, t / 900), P = net.map(([c, s, p]) => { if (!p.path){ p.path = new Path2D(); for (let j = 0; j < p.length; j += 2) j ? p.path.lineTo(p[j], p[j + 1]) : p.path.moveTo(p[j], p[j + 1]); } return [c, s, p.path]; });
    const [cx, cy] = [.6565 * D.w, .4226 * D.h], fade = c => { const q = g.createRadialGradient(cx, cy, 58, cx, cy, 84); q.addColorStop(0, c + "00"); q.addColorStop(1, c); return q; };      // the lines run into the station and leave it clear
    g.globalAlpha = a; g.strokeStyle = fade("#ffffff"); g.lineWidth = 2.8; P.forEach(([, s, p]) => { if (!s) g.stroke(p); });
    P.forEach(([c, s, p]) => { g.globalAlpha = s ? .9 * a : a; g.strokeStyle = fade(c); g.lineWidth = s ? 1.7 : 1.75; g.setLineDash(s ? [6, 3.4] : []); g.stroke(p); });
    g.strokeStyle = fade("#ffffff"); g.lineWidth = .8; g.setLineDash([7, 60]); P.forEach(([, s, p], j) => { g.lineDashOffset = -now / 60 * (j % 2 ? 1 : -1) + j * 23; g.stroke(p); }); g.setLineDash([]); g.globalAlpha = 1;
  }
  function look_(k){                                                       // send the camera to a story's place
    k = VIEW[k] ? k : null; if (k === at && turn) return; ++turn; at = k; city.dataset.at = k || ""; const v = VIEW[k], q = v && v[4]; cap.hidden = !q; if (q){ cap.innerHTML = `<b>${v[4]}</b>${v[5] ? `<span>${v[5]}</span>` : ""}`; if (window.scWalk) scWalk(cap); } city.style.setProperty("--ct", room() + "px");
    near(k); crisp(false); fly = RM ? null : {a: {...cam}, t: performance.now(), ms: 1500}; if (RM){ Object.assign(cam, goal()); put(); crisp(!!at); paint(performance.now()); } wake();
  }

  /* the stories: one at a time, sideways */
  let i = 0, el = 0, going = false, held = 0, lock = 0, opened = false;
  const key = j => trk.children[j].dataset.k, n = () => trk.children.length;
  function mark(){ [...trk.children].forEach((e, j) => e.toggleAttribute("inert", j !== i)); [...bars.children].forEach((b, j) => { b.setAttribute("aria-current", j === i); b.firstElementChild.firstElementChild.style.transform = `scaleX(${j < i ? 1 : j > i ? 0 : going ? el / STAY : 1})`; }); play.setAttribute("aria-label", going ? "Pause" : "Play"); play.classList.toggle("on", going); if (window.scWalk) scWalk(play.parentNode); }
  function to(j, keep){ if (!n()) return; const on = j > i; i = (j + n()) % n(); const from = Math.round(trk.scrollLeft / W); el = 0; const far = Math.abs(i - from) > 1; if (!keep) going = false; lock = performance.now() + 900; trk.scrollTo({left: i * W, behavior: RM || !opened || far ? "auto" : "smooth"}); if (far && !RM && opened) trk.children[i].firstElementChild.animate([{opacity: 0, transform: `translateX(${on ? 60 : -60}px)`}, {opacity: 1, transform: "none"}], {duration: 480, easing: "cubic-bezier(.2,.8,.2,1)"}); mark(); look_(key(i)); const nx = trk.children[(i + 1) % n()]; if (nx && live && live.D.zooms[nx.dataset.k] && going) setTimeout(() => files(nx.dataset.k).forEach(f => img(f).catch(() => {})), 2500); }
  function count(dt){ if (!going || held || fly) return; el += dt; if (el >= STAY) return to(i + 1, true); const b = bars.children[i]; if (b) b.firstElementChild.firstElementChild.style.transform = `scaleX(${el / STAY})`; }
  let hand = -1e9; ["pointerdown", "touchmove", "wheel"].forEach(e => trk.addEventListener(e, () => { hand = performance.now(); }, {passive: true}));      // only a hand on it counts as a swipe
  trk.addEventListener("scroll", () => { const t = performance.now(); if (t < lock || trk.clientWidth !== W) return; if (t - hand > 3000){ if (Math.abs(trk.scrollLeft - i * W) > 2) trk.scrollLeft = i * W; return; } const j = clamp(0, Math.round(trk.scrollLeft / W), n() - 1); if (j !== i){ i = j; el = 0; going = false; mark(); look_(key(i)); } }, {passive: true});
  city.addEventListener("pointerdown", () => { held |= 1; lock = 0; }); ["pointerup", "pointercancel"].forEach(e => addEventListener(e, () => { held &= ~1; }));
  trk.addEventListener("pointerover", e => { if (e.pointerType === "mouse") held = e.target.closest(".st-in") ? held | 2 : held & ~2; }); trk.addEventListener("pointerleave", () => { held &= ~2; });
  city.addEventListener("focusin", e => { if (e.target.matches(":focus-visible")) held |= 4; }); city.addEventListener("focusout", () => { held &= ~4; });
  bars.addEventListener("click", e => { const b = e.target.closest("button"); if (b) to([...bars.children].indexOf(b)); });
  $("prev").onclick = () => to(i - 1); $("next").onclick = () => to(i + 1); play.onclick = () => { going = !going; held = 0; mark(); wake(); };
  city.addEventListener("keydown", e => { const d = {ArrowLeft: -1, ArrowRight: 1}[e.key]; if (d){ e.preventDefault(); to(i + d); } });
  window.scReel = () => { if (!n()) return; i = Math.min(i, n() - 1); mark(); trk.scrollLeft = i * W; if (opened) look_(key(i)); };
  const open_ = () => { if (opened || !n()) return; going = !RM && !(navigator.connection && navigator.connection.saveData); to(0, true); opened = true; };      // the whole city first, then the first story's place
  scReel(); setTimeout(open_, RM ? 0 : 1400);

  /* the light follows the day */
  let worn = 0; function wear(l){ const id = ++worn, im = new Image(); im.onload = () => { if (id !== worn) return; city.dataset.look = l; still.src = im.src; if (at) near(at, true); F = []; fall(); if (RM) paint(performance.now()); }; im.src = DIR + "city-" + l + ".webp"; }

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

  city.addEventListener("click", e => { if (e.target.closest("a,button:not(.eg)")) return; const g_ = e.target.closest(".eg") || document.elementsFromPoint(e.clientX, e.clientY).find(q => q.matches(".eg")); if (g_) egg(g_.dataset.e); });      // the words lie over the picture, so look under them
  new ResizeObserver(lay).observe(pic); lay(); settle(performance.now()); fall(); wake(); setInterval(() => { if (SCWhen.look !== look()) return; const n = SCWhen.fix(SCWhen.season(new Date()), SCWhen.hour(new Date())); if (n !== look()){ SCWhen.look = n; wear(n); } }, 6e4);
})();
