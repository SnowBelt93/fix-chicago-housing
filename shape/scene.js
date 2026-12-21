/* A city that feels alive (Dec. 2026): light by the time of day in Chicago, snow in winter, and sound if you ask for it.
   One set of settings for every map, kept in this browser (localStorage sc-scene): light auto/day/eve/night, snow auto/on/off,
   sound off/on. "auto" light follows the real sun over Chicago; "auto" snow is on from December through February.
     scScene.attach({host, map, mapctl, before, sound, onChange})   host: the element the map fills; map: a MapLibre map (gets a
       button in its controls and winter colors) or mapctl: an element to put the button in; sound: show the sound switch
     scScene.now() -> {phase: "day"|"eve"|"night", snow: bool, sound: bool, walk: phase}
     scScene.flakes(true|false)   snow in the air for as long as something wants it (housing's simulation)
   Everything that moves is off under prefers-reduced-motion. */
(function(){
  const KEY = "sc-scene", RM = matchMedia("(prefers-reduced-motion: reduce)").matches;
  let S = {light:"auto", snow:"auto", sound:false}; try { S = Object.assign(S, JSON.parse(localStorage.getItem(KEY) || "{}")); } catch (e) {}
  const q = new URLSearchParams(location.search); if (/^(day|eve|night)$/.test(q.get("light") || "")) S.light = q.get("light"); if (/^(on|off)$/.test(q.get("snow") || "")) S.snow = q.get("snow");
  const spots = [];
  // the sun's height over Chicago now, in degrees (NOAA's short formula; good to about half a degree)
  function sunAlt(d){ const r = Math.PI / 180, n = d / 864e5 - 10957.5, L = (280.46 + .9856474 * n) % 360, g = (357.528 + .9856003 * n) * r, lam = (L + 1.915 * Math.sin(g) + .02 * Math.sin(2 * g)) * r, e = 23.439 * r, dec = Math.asin(Math.sin(e) * Math.sin(lam)), ra = Math.atan2(Math.cos(e) * Math.sin(lam), Math.cos(lam)), st = ((18.697374558 + 24.06570982441908 * n) % 24) * 15 * r - 87.63 * r, H = st - ra, la = 41.88 * r;
    return Math.asin(Math.sin(la) * Math.sin(dec) + Math.cos(la) * Math.cos(dec) * Math.cos(H)) / r; }
  const phase = () => { if (S.light !== "auto") return S.light; const a = sunAlt(Date.now()); return a > 7 ? "day" : a > -6 ? "eve" : "night"; };
  const winter = () => { const m = +new Intl.DateTimeFormat("en-US", {month:"numeric", timeZone:"America/Chicago"}).format(new Date()); return m === 12 || m < 3; };
  const now = () => { const p = phase(); return {phase:p, walk:p, snow:S.snow === "auto" ? winter() : S.snow === "on", sound:!!S.sound}; };
  function apply(){ const n = now(); for (const s of spots){ s.sky.dataset.p = n.phase; if (s.map && window.scMap){ const o = scMap._base || (scMap._base = {land:scMap.land, water:scMap.water, green:scMap.green}); Object.assign(scMap, n.snow ? {land:"#f7f9fc", water:"#9fcbe6", green:"#e6efe9"} : o); const go = () => { try { scMap.style(s.map, s.style); } catch (e) {} }; s.map.isStyleLoaded && s.map.isStyleLoaded() ? go() : s.map.once("idle", go); } s.onChange && s.onChange(n); s.sync && s.sync(); } }
  function set(k, v){ S[k] = v; try { localStorage.setItem(KEY, JSON.stringify(S)); } catch (e) {} apply(); }
  const ICON = {day:'<circle cx="10" cy="10" r="3.6"/><path d="M10 2.2v2M10 15.8v2M2.2 10h2M15.8 10h2M4.5 4.5l1.4 1.4M14.1 14.1l1.4 1.4M15.5 4.5l-1.4 1.4M5.9 14.1l-1.4 1.4"/>', eve:'<path d="M2.5 14.5h15M5.6 14.5a4.4 4.4 0 0 1 8.8 0M10 4.5v2.6M4.2 8.2l1.6 1.4M15.8 8.2l-1.6 1.4M6 17.5h8"/>', night:'<path d="M16.3 11.9A6.8 6.8 0 0 1 8.1 3.7a6.8 6.8 0 1 0 8.2 8.2z"/>'};
  function button(b){ const n = now(); b.innerHTML = `<svg viewBox="0 0 20 20" aria-hidden="true" class="sc-scenei">${ICON[n.phase]}</svg>`; }
  let pop = null;
  function open(b, o){
    if (pop){ const same = pop.b === b; close(); if (same) return; }
    const seg = (k, opts) => `<div class="sc-seg" role="group" aria-label="${k === "light" ? "Light" : "Snow"}">${opts.map(([v, t]) => `<button type="button" data-k="${k}" data-v="${v}" class="${S[k] === v ? "on" : ""}" aria-pressed="${S[k] === v}">${t}</button>`).join("")}</div>`;
    const el = document.createElement("div"); el.className = "sc-scene"; el.setAttribute("role", "dialog"); el.setAttribute("aria-label", "Scene");
    el.innerHTML = `<b>Light</b>${seg("light", [["auto", "Now"], ["day", "Day"], ["eve", "Evening"], ["night", "Night"]])}<b>Snow</b>${seg("snow", [["auto", "In winter"], ["on", "On"], ["off", "Off"]])}${o.sound ? `<label class="sc-scsnd"><span><b>Sound</b><small>Construction and the L while your plan runs</small></span><button type="button" class="sc-switch" role="switch" aria-checked="${!!S.sound}" aria-label="Sound"></button></label>` : ""}`;
    document.body.appendChild(el); const r = b.getBoundingClientRect(), w = Math.min(340, innerWidth - 24); el.style.width = w + "px"; const h = el.offsetHeight; el.style.left = Math.max(12, Math.min(innerWidth - w - 12, r.left - w - 10 > 12 ? r.left - w - 10 : r.right - w)) + "px"; el.style.top = Math.max(12, Math.min(innerHeight - h - 12, r.left - w - 10 > 12 ? r.top - 6 : r.top - h - 10 > 12 ? r.top - h - 10 : r.bottom + 10)) + "px";
    pop = {el, b}; b.setAttribute("aria-expanded", "true");
    el.querySelectorAll(".sc-seg button").forEach(x => x.onclick = () => { set(x.dataset.k, x.dataset.v); x.parentNode.querySelectorAll("button").forEach(y => { y.classList.toggle("on", y === x); y.setAttribute("aria-pressed", y === x); }); });
    const sw = el.querySelector(".sc-switch"); if (sw) sw.onclick = () => { set("sound", !S.sound); sw.setAttribute("aria-checked", !!S.sound); if (window.scSound && S.sound) scSound.hello(); };
    el.querySelector("button").focus({preventScroll:true});
  }
  function close(){ if (!pop) return; pop.el.remove(); pop.b.setAttribute("aria-expanded", "false"); pop = null; }
  addEventListener("pointerdown", e => { if (pop && !pop.el.contains(e.target) && !pop.b.contains(e.target)) close(); }, true);
  addEventListener("keydown", e => { if (pop && e.key === "Escape"){ const b = pop.b; e.stopPropagation(); close(); b.focus(); } }, true);
  // snow in the air: a light canvas over the map, only while something asks for it
  let want = false;
  function flakes(on){ want = on && !RM && now().snow; if (!want) return; for (const s of spots){ if (s.fl) continue; const c = s.fl = document.createElement("canvas"); c.className = "sc-flakes"; c.setAttribute("aria-hidden", "true"); s.host.appendChild(c); const x = c.getContext("2d"), W = c.width = s.host.clientWidth, H = c.height = s.host.clientHeight, N = Math.min(150, Math.round(W * H / 9000)), P = Array.from({length:N}, () => [Math.random() * W, Math.random() * -H, 1 + Math.random() * 2.2, Math.random() * 6.3]); let last = performance.now(), dying = false;
      const f = t => { const dt = Math.min(.05, (t - last) / 1000); last = t; if (!want || !now().snow) dying = true; x.clearRect(0, 0, W, H); let live = 0; x.fillStyle = "#fff"; x.shadowColor = "rgba(60,80,110,.55)"; x.shadowBlur = 2; for (const p of P){ p[1] += (26 + p[2] * 24) * dt; p[0] += Math.sin(t / 900 + p[3]) * 14 * dt + 8 * dt; if (p[1] > H){ if (dying) continue; p[1] = -6; p[0] = Math.random() * W; } live++; x.beginPath(); x.arc(p[0], p[1], p[2], 0, 6.3); x.fill(); } if (dying && !live){ c.remove(); s.fl = null; return; } requestAnimationFrame(f); }; requestAnimationFrame(f); } }
  function attach(o){
    const sky = document.createElement("div"); sky.className = "sc-sky"; sky.setAttribute("aria-hidden", "true"); o.before ? o.host.insertBefore(sky, o.before) : o.host.appendChild(sky);
    const b = document.createElement("button"); b.type = "button"; b.className = "sc-sceneb"; b.title = "Light, snow" + (o.sound ? " and sound" : ""); b.setAttribute("aria-label", b.title); b.setAttribute("aria-expanded", "false"); b.setAttribute("aria-haspopup", "dialog");
    const s = Object.assign({sky, sync:() => button(b)}, o); spots.push(s); b.onclick = () => open(b, o); button(b);
    if (o.mapctl) o.mapctl.appendChild(b); else if (o.map) o.map.addControl({onAdd(){ const d = document.createElement("div"); d.className = "maplibregl-ctrl maplibregl-ctrl-group"; d.appendChild(b); return d; }, onRemove(){}}, o.pos || "bottom-right");
    apply(); return s;
  }
  setInterval(() => { if (S.light === "auto" && !document.hidden) apply0(); }, 300000); let lastP = ""; function apply0(){ const p = phase(); if (p !== lastP){ lastP = p; apply(); } }
  window.scScene = {attach, now, set, flakes, refresh: apply, sunAlt, get settings(){ return Object.assign({}, S); }};
})();

/* Sound, made in the browser (no recordings): scSound.start("build"|"street"), .stop(), .train(seconds), .hello(). Quiet, and
   never on until someone turns it on. */
(function(){
  let A = null, out = null, on = [], timers = [];
  function ctx(){ if (!A){ const C = window.AudioContext || window.webkitAudioContext; if (!C) return null; A = new C(); out = A.createGain(); out.gain.value = .5; const k = A.createDynamicsCompressor(); out.connect(k); k.connect(A.destination); } if (A.state === "suspended") A.resume(); return A; }
  let NB = null; const noise = () => { if (!NB){ NB = A.createBuffer(1, A.sampleRate * 3, A.sampleRate); const d = NB.getChannelData(0); let b = 0; for (let i = 0; i < d.length; i++){ const w = Math.random() * 2 - 1; b = (b + .02 * w) / 1.02; d[i] = b * 3.4; } } const s = A.createBufferSource(); s.buffer = NB; s.loop = true; return s; };
  let WB = null; const white = () => { if (!WB){ WB = A.createBuffer(1, A.sampleRate, A.sampleRate); const d = WB.getChannelData(0); for (let i = 0; i < d.length; i++) d[i] = Math.random() * 2 - 1; } const s = A.createBufferSource(); s.buffer = WB; s.loop = true; return s; };
  const env = (g, t, a, v, d) => { g.gain.setValueAtTime(.0001, t); g.gain.linearRampToValueAtTime(v, t + a); g.gain.exponentialRampToValueAtTime(.0001, t + a + d); };
  function hit(t, f, v, pan){ const s = white(), b = A.createBiquadFilter(), g = A.createGain(), p = A.createStereoPanner ? A.createStereoPanner() : A.createGain(); b.type = "bandpass"; b.frequency.value = f; b.Q.value = 5; if (p.pan) p.pan.value = pan; env(g, t, .002, v, .09); s.connect(b); b.connect(g); g.connect(p); p.connect(out); s.start(t); s.stop(t + .2);
    const o = A.createOscillator(), g2 = A.createGain(); o.type = "triangle"; o.frequency.setValueAtTime(f * .7, t); o.frequency.exponentialRampToValueAtTime(f * .4, t + .07); env(g2, t, .001, v * .5, .08); o.connect(g2); g2.connect(p); o.start(t); o.stop(t + .15); }
  function hammer(){ const t = A.currentTime + .05, n = 3 + Math.floor(Math.random() * 4), f = 900 + Math.random() * 900, p = Math.random() * 1.4 - .7, v = .05 + Math.random() * .07; for (let i = 0; i < n; i++) hit(t + i * (.27 + Math.random() * .04), f, v, p); }
  function beeper(){ const t = A.currentTime + .05; for (let i = 0; i < 4; i++){ const o = A.createOscillator(), g = A.createGain(); o.type = "square"; o.frequency.value = 1050; g.gain.setValueAtTime(0, t + i * .8); g.gain.setValueAtTime(.006, t + i * .8 + .01); g.gain.setValueAtTime(0, t + i * .8 + .4); o.connect(g); g.connect(out); o.start(t + i * .8); o.stop(t + i * .8 + .45); } }
  function car(){ const t = A.currentTime, s = noise(), b = A.createBiquadFilter(), g = A.createGain(), p = A.createStereoPanner ? A.createStereoPanner() : A.createGain(), d = 3 + Math.random() * 2, L = Math.random() < .5 ? -1 : 1; b.type = "bandpass"; b.frequency.setValueAtTime(420, t); b.frequency.linearRampToValueAtTime(700, t + d / 2); b.frequency.linearRampToValueAtTime(330, t + d); b.Q.value = .6; g.gain.setValueAtTime(0, t); g.gain.linearRampToValueAtTime(.22, t + d / 2); g.gain.linearRampToValueAtTime(0, t + d); if (p.pan){ p.pan.setValueAtTime(-.8 * L, t); p.pan.linearRampToValueAtTime(.8 * L, t + d); } s.connect(b); b.connect(g); g.connect(p); p.connect(out); s.start(t); s.stop(t + d); }
  function train(sec){ if (!ctx()) return; sec = sec || 7; const t = A.currentTime, s = noise(), lp = A.createBiquadFilter(), g = A.createGain(); lp.type = "lowpass"; lp.frequency.value = 190; g.gain.setValueAtTime(0, t); g.gain.linearRampToValueAtTime(.9, t + sec * .42); g.gain.setValueAtTime(.9, t + sec * .6); g.gain.linearRampToValueAtTime(0, t + sec); s.connect(lp); lp.connect(g); g.connect(out); s.start(t); s.stop(t + sec);
    for (let u = .4; u < sec - .3; u += .62){ const v = .09 * Math.sin(Math.PI * u / sec); hit(t + u, 520, v, 0); hit(t + u + .13, 470, v * .85, 0); } 
    const q = white(), bp = A.createBiquadFilter(), qg = A.createGain(); bp.type = "bandpass"; bp.frequency.value = 3100; bp.Q.value = 26; qg.gain.setValueAtTime(0, t); qg.gain.linearRampToValueAtTime(.035, t + sec * .5); qg.gain.linearRampToValueAtTime(0, t + sec * .8); q.connect(bp); bp.connect(qg); qg.connect(out); q.start(t); q.stop(t + sec); }
  function every(fn, a, b){ const go = () => { timers.push(setTimeout(() => { if (!on.length) return; if (!document.hidden) fn(); go(); }, a + Math.random() * (b - a))); }; go(); }
  function start(kind){ if (!ctx()) return; stop(true); const s = noise(), lp = A.createBiquadFilter(), g = A.createGain(), t = A.currentTime; lp.type = "lowpass"; lp.frequency.value = 380; g.gain.setValueAtTime(0, t); g.gain.linearRampToValueAtTime(kind === "street" ? .16 : .12, t + 1.2); s.connect(lp); lp.connect(g); g.connect(out); s.start(); on.push([s, g]);
    if (kind === "build"){ every(hammer, 350, 1300); every(beeper, 5000, 9000); every(() => train(6), 6000, 11000); hammer(); } else { every(car, 2500, 7000); every(hammer, 9000, 20000); } }
  function stop(now){ timers.forEach(clearTimeout); timers = []; if (!A) return; for (const [s, g] of on){ const t = A.currentTime; g.gain.cancelScheduledValues(t); g.gain.setValueAtTime(g.gain.value, t); g.gain.linearRampToValueAtTime(0, t + (now ? .1 : .8)); s.stop(t + 1); } on = []; }
  window.scSound = {start, stop:() => stop(false), train, hello:() => { if (ctx()){ hammer(); } }};
})();
