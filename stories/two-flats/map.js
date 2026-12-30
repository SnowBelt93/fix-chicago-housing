/* The two-flats map: every small flat torn down since 2013, on the site's own drawing of the city. Zoomed in, a neighborhood's
   real building outlines (b/<area>.wasm) load around the gaps. No map tiles and nothing sent anywhere. */
(async function(){
  const $ = i => document.getElementById(i), RM = matchMedia("(prefers-reduced-motion: reduce)").matches;
  /* ---- the block: tap an outcome, or let it show each one once ---- */
  const imgs = [...document.querySelectorAll("#exp img")], btns = [...document.querySelectorAll(".exb button")]; let tour = 0;
  const show = k => { const im = imgs[k]; if (im.dataset.src){ im.src = im.dataset.src; im.removeAttribute("data-src"); }
    const go = () => { imgs.forEach((e, i) => e.classList.toggle("on", i === k)); btns.forEach((b, i) => b.setAttribute("aria-pressed", i === k)); }; im.complete && im.naturalWidth ? go() : im.decode().then(go, go); };
  btns.forEach((b, k) => b.addEventListener("click", () => { clearInterval(tour); show(k); }));
  if (!RM && "IntersectionObserver" in window) new IntersectionObserver((e, o) => { if (!e[0].isIntersecting) return; o.disconnect(); let k = 0; tour = setInterval(() => { k++; if (k > 4) return clearInterval(tour); show(k % 4 || (k === 4 ? 1 : 0)); if (k === 4) clearInterval(tour); }, 2600); }, {threshold: .6}).observe($("exp"));

  /* ---- a real block, 2013 and today: drag the line; it slides once by itself so people see that it moves ---- */
  (() => { const b = document.getElementById("bks"); if (!b) return; const w = b.querySelector(".bkw"), r = w.querySelector("input"), nw = w.querySelector(".nw"), th = w.querySelector(".th img"); let raf = 0, own = false; const set = v => { r.value = v; w.style.setProperty("--x", v + "%"); };
    r.addEventListener("input", () => { own = true; cancelAnimationFrame(raf); set(r.value); });
    const sweep = () => { if (RM || own) return set(50); const t0 = performance.now(), f = t => { if (own) return; const u = Math.min(1, (t - t0) / 3200), e = u < .5 ? 2 * u * u : 1 - Math.pow(-2 * u + 2, 2) / 2; set(u < 1 ? 100 - e * 62 : 38); if (u < 1) raf = requestAnimationFrame(f); }; set(100); raf = requestAnimationFrame(f); };
    b.querySelectorAll(".sc-seg button").forEach(x => x.addEventListener("click", async () => { const k = x.dataset.k; b.querySelectorAll(".sc-seg button").forEach(y => y.setAttribute("aria-pressed", String(y === x))); b.querySelectorAll(".bkc").forEach(c => c.hidden = c.dataset.k !== k);
      const u = t => "/shape/art/stories/block-" + k + "-" + t + ".webp", I = ["now", "then"].map(t => { const i = new Image(); i.src = u(t); return i.decode().catch(() => {}); }); await Promise.all(I); nw.src = u("now"); th.src = u("then"); own = false; cancelAnimationFrame(raf); sweep(); }));
    if ("IntersectionObserver" in window) new IntersectionObserver((e, o) => { if (e[0].isIntersecting){ o.disconnect(); sweep(); } }, {threshold: .5}).observe(w); })();

  const J = u => fetch(u).then(r => { if (!r.ok) throw 0; return r.json(); });
  let D, L, M; try { [D, L, M] = await Promise.all([J("data.json"), J("lots.json"), J("/meta.json")]); } catch (e){ $("info").innerHTML = "<p>The map data didn’t load. Refresh to try again.</p>"; return; }
  const LAB = ["Empty lot", "One house", "As many homes or more", "Something else"], COL = ["#e09a2b", "#c8354a", "#2b5da0", "#8a97a6"], KIND = {2: "two-flat", 3: "three-flat", 4: "four-flat"};
  const F = n => n.toLocaleString("en-US"), ALL = Object.values(D.areas), BY = {}; ALL.forEach(a => BY[a.name] = a);
  const NUM = {}; for (const k in D.areas) NUM[D.areas[k].name] = +k;
  const four = a => [a.out[0], a.out[1], a.out[3] + a.out[4], a.out[2] + a.out[5]];

  /* ---- world = meters east and south of the map picture's top left corner ---- */
  const DEG = 111319.49, LON0 = -87.945, LON1 = -87.52, LAT1 = 42.03, K = Math.cos(41.85 * Math.PI / 180), X = lon => (lon - LON0) * DEG * K, Y = lat => (LAT1 - lat) * DEG;
  const PW = X(LON1), PH = PW * 370 / 300;
  const pts = L.map(q => { const o = q[8]; let r = 0; const g = []; for (let i = 0; i < o.length; i += 2){ g.push(o[i] / 10, -o[i + 1] / 10); r = Math.max(r, Math.hypot(o[i], o[i + 1]) / 10); }
    return {x: X(q[0]), y: Y(q[1]), yr: q[2], was: q[3], c: q[4], a: q[5], now: q[6], ad: q[7], g, r}; });
  const area = {}, cityBox = [1e9, 1e9, -1e9, -1e9];
  for (const f of M.outlines.features){ const p = new Path2D(), b = [1e9, 1e9, -1e9, -1e9], G = f.geometry, P = G.type === "Polygon" ? [G.coordinates] : G.coordinates;
    for (const poly of P) for (const ring of poly){ ring.forEach(([lo, la], i) => { const x = X(lo), y = Y(la); i ? p.lineTo(x, y) : p.moveTo(x, y); b[0] = Math.min(b[0], x); b[1] = Math.min(b[1], y); b[2] = Math.max(b[2], x); b[3] = Math.max(b[3], y); }); p.closePath(); }
    area[f.properties.num] = {p, b, name: f.properties.name}; for (const i of [0, 1]){ cityBox[i] = Math.min(cityBox[i], b[i]); cityBox[i + 2] = Math.max(cityBox[i + 2], b[i + 2]); } }
  const pic = s => { const im = new Image(); im.onload = () => draw(); im.src = "/shape/map/" + s + ".svg"; return im; }, under = pic("under"), over = pic("over");
  const LBL = (M.streetLabels || []).map(l => ({x: X(l[0]), y: Y(l[1]), r: l[2], t: l[3], k: l[4]}));

  const cv = $("cv"), cx = cv.getContext("2d"); let w = 0, h = 0, dpr = 1, sel = 0, year = +$("ys").value, on = [1, 1, 1, 1], pick = null, raf = 0, fresh = null;
  const cam = {x: 0, y: 0, s: .01};
  const fitBox = (b, pad) => { const t = Math.min((w - pad * 2) / (b[2] - b[0]), (h - 74 - pad * 2) / (b[3] - b[1])); return {x: (b[0] + b[2]) / 2, y: (b[1] + b[3]) / 2 + 31 / t, s: t}; };
  const home = () => fitBox(cityBox, 8), minS = () => home().s;
  function size(){ const r = cv.getBoundingClientRect(); w = r.width; h = r.height; dpr = Math.min(2, devicePixelRatio || 1); cv.width = w * dpr; cv.height = h * dpr; }

  /* ---- a neighborhood's buildings, drawn as one shape ---- */
  const bld = {}; let gone = null;
  async function load(n){ if (bld[n]) return; bld[n] = {}; try {
      if (!gone){ const b = await (await fetch("/b/extra.wasm")).arrayBuffer(), v = new DataView(b); gone = {}; let o = 4; for (let i = v.getUint32(0, true); i--;){ const k = v.getUint32(o, true), N = v.getUint32(o + 4, true); gone[k] = new Uint8Array(b, o + 8, N); o += 8 + N; } }
      const b = await (await fetch(`/b/${n}.wasm`)).arrayBuffer(), v = new DataView(b), N = v.getUint32(0, true), V = v.getUint32(4, true), lo = v.getFloat64(8, true), la = v.getFloat64(16, true);
      const q = new Int16Array(b, 24, 2 * V), nv = new Uint8Array(b, 24 + 4 * V, N), p = new Path2D(), x0 = X(lo), y0 = Y(la), kx = K / Math.cos(la * Math.PI / 180) * .5; let o = 0;
      for (let i = 0; i < N; i++){ const m = nv[i]; if (!(gone[n] && gone[n][i] & 64)){ for (let j = 0; j < m; j++){ const x = x0 + q[2 * (o + j)] * kx, y = y0 - q[2 * (o + j) + 1] * .5; j ? p.lineTo(x, y) : p.moveTo(x, y); } p.closePath(); } o += m; }
      bld[n].p = p; bld[n].t = performance.now(); draw(); } catch (e){ delete bld[n]; } }

  const tx = x => (x - cam.x) * cam.s + w / 2, ty = y => (y - cam.y) * cam.s + h / 2;
  const seen = p => p.yr <= year && on[p.c] && (!sel || p.a === sel);
  function draw(){ if (!raf) raf = requestAnimationFrame(paint); }
  function paint(){ raf = 0; if (!w) return; const s = cam.s, near = s > .045;
    cx.setTransform(dpr, 0, 0, dpr, 0, 0); cx.fillStyle = "#e7ebe6"; cx.fillRect(0, 0, w, h);
    if (under.complete && under.naturalWidth) cx.drawImage(under, tx(0), ty(0), PW * s, PH * s);
    const world = () => cx.setTransform(dpr * s, 0, 0, dpr * s, dpr * (w / 2 - cam.x * s), dpr * (h / 2 - cam.y * s));
    world(); cx.fillStyle = "#fbfcfa"; for (const n in area) cx.fill(area[n].p); cx.strokeStyle = "#cfd8dc"; cx.lineWidth = .8 / s; for (const n in area) cx.stroke(area[n].p);
    if (over.complete && over.naturalWidth && !near){ cx.setTransform(dpr, 0, 0, dpr, 0, 0); cx.globalAlpha = .45; cx.drawImage(over, tx(0), ty(0), PW * s, PH * s); cx.globalAlpha = 1; }
    let again = false;
    if (sel){ world(); const B = bld[sel]; if (B && B.p && s > .02){ const a = RM ? 1 : Math.min(1, (performance.now() - B.t) / 500); cx.globalAlpha = a; cx.fillStyle = "#cdd6dd"; cx.fill(B.p); cx.globalAlpha = 1; if (a < 1) again = true; } cx.strokeStyle = "#1a1d21"; cx.lineWidth = 1.6 / s; cx.stroke(area[sel].p); }
    cx.setTransform(dpr, 0, 0, dpr, 0, 0);
    const now = performance.now();
    for (let pass = 0; pass < 2; pass++) for (const p of pts){ if (!seen(p)) continue; const x = tx(p.x), y = ty(p.y); if (x < -20 || y < -20 || x > w + 20 || y > h + 20) continue;
      const pop = fresh && p.yr === fresh.y ? Math.max(0, 1 - (now - fresh.t) / 600) : 0; if ((pop > 0) !== (pass === 1)) continue; if (pop) again = true;
      cx.fillStyle = COL[p.c]; const big = p.r * s;
      if (big > 4.5){ cx.beginPath(); for (let i = 0; i < p.g.length; i += 2){ const a = x + p.g[i] * s, b = y + p.g[i + 1] * s; i ? cx.lineTo(a, b) : cx.moveTo(a, b); } cx.closePath(); cx.fill(); cx.strokeStyle = "#fff"; cx.lineWidth = 1; cx.stroke(); }
      else { cx.beginPath(); cx.arc(x, y, Math.max(sel ? 3.4 : 1.75, Math.min(4, s * 60)) + pop * 3.5, 0, 7); cx.fill(); } }
    if (pick && seen(pick)){ const x = tx(pick.x), y = ty(pick.y), r = Math.max(10, pick.r * s + 5); cx.strokeStyle = "#1a1d21"; cx.lineWidth = 2.5; cx.beginPath(); cx.arc(x, y, r, 0, 7); cx.stroke(); }
    cx.textAlign = "center"; cx.textBaseline = "middle"; cx.lineJoin = "round"; const text = (t, x, y, f, c) => { cx.font = f; cx.strokeStyle = "rgba(255,255,255,.92)"; cx.lineWidth = 3.5; cx.strokeText(t, x, y); cx.fillStyle = c; cx.fillText(t, x, y); };
    if (near){ const put = []; for (const l of LBL){ const x = tx(l.x), y = ty(l.y); if (x < 20 || y < 20 || x > w - 20 || y > h - 80 || (y < 66 && (x < 175 || x > w - 90))) continue; if (sel && !hit(area[sel], l.x, l.y, 250)) continue; if (put.some(q => q[2] === l.t && Math.hypot(q[0] - x, q[1] - y) < 160)) continue; put.push([x, y, l.t]); cx.save(); cx.translate(x, y); let r = -l.r * Math.PI / 180; if (r > Math.PI / 2) r -= Math.PI; if (r < -Math.PI / 2) r += Math.PI; cx.rotate(r); text(l.t, 0, 0, "500 12px Instrument Sans, sans-serif", "#4a535d"); cx.restore(); } }
    else if (!sel) for (const [n, dx, dy] of [["Englewood", 0, 0], ["North Center", 0, 0], ["Austin", 0, 0], ["West Town", 0, 0], ["South Chicago", 0, 0], ["Roseland", 0, 0]]){ const m = M.areas.find(a => a.name === n); if (m){ cx.font = "600 12.5px Instrument Sans, sans-serif"; const hw = cx.measureText(n).width / 2 + 6; text(n, Math.max(hw, Math.min(w - hw, tx(X(m.lon)) + dx)), ty(Y(m.lat)) + dy, cx.font, "#1a1d21"); } }
    if (again) draw(); }
  function hit(A, x, y, pad = 0){ return x > A.b[0] - pad && x < A.b[2] + pad && y > A.b[1] - pad && y < A.b[3] + pad; }

  let fly = 0; function goTo(t, ms = 800){ cancelAnimationFrame(fly); if (RM) ms = 0; const a = {...cam}, t0 = performance.now(); const step = n => { const k = ms ? Math.min(1, (n - t0) / ms) : 1, e = k < .5 ? 4 * k * k * k : 1 - (2 - 2 * k) ** 3 / 2, s = a.s * (t.s / a.s) ** e, m = Math.abs(t.s - a.s) < 1e-9 ? e : (1 / a.s - 1 / s) / (1 / a.s - 1 / t.s); cam.s = s; cam.x = a.x + (t.x - a.x) * m; cam.y = a.y + (t.y - a.y) * m; draw(); if (k < 1) fly = requestAnimationFrame(step); }; step(t0 + (ms ? 0 : 1)); }
  function keep(){ const lo = minS() * .9; cam.s = Math.max(lo, Math.min(3, cam.s)); const b = sel ? area[sel].b : cityBox; cam.x = Math.max(b[0], Math.min(b[2], cam.x)); cam.y = Math.max(b[1], Math.min(b[3], cam.y)); cv.classList.toggle("in", !!sel || cam.s > lo * 1.4); draw(); }

  /* ---- words beside the map ---- */
  function info(){ const name = sel ? area[sel].name : "Chicago", a = sel ? D.areas[sel] : D.city, q = four(a), t = q.reduce((x, y) => x + y, 0), later = a.all - a.n;
    $("info").innerHTML = `<h3${sel ? ' translate="no"' : ""}>${name}</h3><p class="nn">${F(t)}</p><p>torn down, 2013 to ${D.last}</p>` + (t ? `<span class="sb big">${q.map((v, i) => v ? `<i class="c${i}" style="flex:${v}"></i>` : "").join("")}</span>` : "") +
      `<p class="kh">Each dot is a building torn down. Its color is what’s there now.</p><ul class="kk">${LAB.map((l, i) => `<li><button type="button" class="c${i}" aria-pressed="${!!on[i]}" data-k="${i}"><span>${l}</span><b>${F(q[i])}</b></button></li>`).join("")}</ul>` + (later > 0 ? `<p class="fine">The map also shows ${F(later)} more since ${D.last + 1}. Those lots have had less time to be rebuilt.</p>` : "") + (window.scKy ? scKy([sel && ["box", "#cdd6dd", "Buildings standing today"], sel && ["ring", "#1a1d21", "The lot you tapped"]].filter(Boolean), "km") : "");
    $("back").hidden = !sel; $("pick").value = sel ? name : ""; }
  $("info").addEventListener("click", e => { const b = e.target.closest("[data-k]"); if (!b) return; on[b.dataset.k] = on[b.dataset.k] ? 0 : 1; if (!on.some(Boolean)) on = [1, 1, 1, 1]; info(); draw(); });
  function lot(p){ pick = p; const el = $("lot"); if (!p){ el.innerHTML = ""; draw(); return; }
    const n = p.c === 0 ? (p.yr > D.last ? "Empty so far." : "An empty lot today.") : p.c === 1 ? "One house today." : p.c === 2 ? `${p.now} homes today.` : p.now ? `${p.now} homes today.` : "Something other than new homes today.";
    el.innerHTML = `<h3 translate="no">${p.ad}</h3><p>A ${KIND[p.was]}, torn down in ${p.yr}. ${n}</p><p><a href="/lot/?q=${encodeURIComponent(p.ad)}">What zoning allows here ›</a></p>`; draw(); }
  function choose(n, move = true){ sel = n || 0; lot(null); info(); if (sel) load(sel); if (move) goTo(sel ? fitBox(area[sel].b, 16) : home()); cv.classList.toggle("in", !!sel); draw(); }
  $("pick").addEventListener("change", e => choose(NUM[e.target.value])); $("back").addEventListener("click", () => choose(0));
  document.querySelectorAll(".rw").forEach(b => b.addEventListener("click", () => { choose(NUM[b.dataset.area]); $("map").scrollIntoView({behavior: RM ? "auto" : "smooth"}); }));

  /* ---- years ---- */
  const ys = $("ys"), play = $("play"); let timer = 0; const setY = (y, pop) => { year = y; ys.value = y; $("yv").textContent = y; if (pop && !RM) fresh = {y, t: performance.now()}; draw(); };
  const stop = () => { clearInterval(timer); timer = 0; play.classList.remove("on"); play.setAttribute("aria-label", "Play the years"); };
  const run = () => { if (timer) return stop(); let y = year >= +ys.max ? +ys.min : year; setY(y, true); play.classList.add("on"); play.setAttribute("aria-label", "Pause"); timer = setInterval(() => { if (y >= +ys.max) return stop(); setY(++y, true); }, 650); };
  play.addEventListener("click", run); ys.addEventListener("input", () => { stop(); setY(+ys.value, true); });
  if (!RM && "IntersectionObserver" in window) new IntersectionObserver((e, o) => { if (e[0].isIntersecting){ o.disconnect(); if (!sel && !timer) run(); } }, {threshold: .55}).observe(cv);

  /* ---- hands ---- */
  const P = new Map(); let moved = 0, d0 = 0; const at = e => { const r = cv.getBoundingClientRect(); return [e.clientX - r.left, e.clientY - r.top]; };
  const zoom = (k, x, y) => { const wx = cam.x + (x - w / 2) / cam.s, wy = cam.y + (y - h / 2) / cam.s, s = Math.max(minS() * .9, Math.min(3, cam.s * k)); cam.x = wx - (x - w / 2) / s; cam.y = wy - (y - h / 2) / s; cam.s = s; keep(); };
  cv.addEventListener("pointerdown", e => { P.set(e.pointerId, at(e)); if (P.size === 1) moved = 0; cancelAnimationFrame(fly); if (P.size === 2){ const [a, b] = [...P.values()]; d0 = Math.hypot(a[0] - b[0], a[1] - b[1]); } });
  cv.addEventListener("pointermove", e => { if (!P.has(e.pointerId)) return; const a = P.get(e.pointerId), b = at(e); if (e.buttons === 0 && e.pointerType === "mouse"){ P.delete(e.pointerId); return; }
    P.set(e.pointerId, b); moved += Math.hypot(b[0] - a[0], b[1] - a[1]); if (moved < 5) return; try { cv.setPointerCapture(e.pointerId); } catch (x){}
    if (P.size === 2){ const [p, q] = [...P.values()], d = Math.hypot(p[0] - q[0], p[1] - q[1]); if (d0) zoom(d / d0, (p[0] + q[0]) / 2, (p[1] + q[1]) / 2); d0 = d; }
    else if (cv.classList.contains("in")){ cv.classList.add("drag"); cam.x -= (b[0] - a[0]) / cam.s; cam.y -= (b[1] - a[1]) / cam.s; keep(); } });
  const up = e => { P.delete(e.pointerId); d0 = 0; cv.classList.remove("drag"); }; addEventListener("pointerup", up); addEventListener("pointercancel", up);
  cv.addEventListener("click", e => { if (moved > 6) return; const [x, y] = at(e), wx = cam.x + (x - w / 2) / cam.s, wy = cam.y + (y - h / 2) / cam.s;
    if (sel){ let best = null, bd = 18; for (const p of pts) if (seen(p)){ const d = Math.hypot(tx(p.x) - x, ty(p.y) - y) - Math.min(8, p.r * cam.s * .5); if (d < bd){ bd = d; best = p; } } if (best) return lot(best); }
    cx.save(); cx.setTransform(1, 0, 0, 1, 0, 0); let n = 0; for (const k in area) if (cx.isPointInPath(area[k].p, wx, wy)){ n = +k; break; } cx.restore(); if (n && n !== sel) choose(n); else if (sel) lot(null); });
  cv.addEventListener("wheel", e => { if (!sel && !e.ctrlKey) return; e.preventDefault(); const [x, y] = at(e); zoom(Math.exp(-e.deltaY * (e.ctrlKey ? .01 : .0015)), x, y); }, {passive: false});
  $("zi").onclick = () => zoom(1.6, w / 2, h / 2); $("zo").onclick = () => zoom(1 / 1.6, w / 2, h / 2);
  const Z = Math.log2(40075016 * K / 512); if (window.scKeyCam) scKeyCam({get: () => ({lng: cam.x / DEG / K + LON0, lat: LAT1 - cam.y / DEG, zoom: Z + Math.log2(cam.s), bearing: 0, pitch: 0, minZoom: Z + Math.log2(minS() * .9), maxZoom: Z + Math.log2(3)}), set: v => { cam.x = X(v.lng); cam.y = Y(v.lat); cam.s = 2 ** (v.zoom - Z); keep(); }, size: () => [w, h]});

  size(); Object.assign(cam, home()); info(); draw();
  new ResizeObserver(() => { const o = w; size(); if (Math.abs(o - w) > 1) Object.assign(cam, sel ? fitBox(area[sel].b, 16) : home()); draw(); }).observe(cv);
  const q = decodeURIComponent(location.hash.slice(1)).replace(/-/g, " ").toLowerCase(), m = Object.keys(NUM).find(k => k.toLowerCase() === q); if (m) choose(NUM[m]);
  window.__tf = {choose, NUM, cam, lot, pts, setY};
})();
