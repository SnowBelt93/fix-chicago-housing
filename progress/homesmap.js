/* Progress > Homes: the ward map plays seven years of building. Every dot is a building permitted that year, sized by its homes (tracker/data.json, the same file the permit tracker uses). */
(function(){
  const box = document.querySelector("#homes-wards .wrapm"); if (!box || document.documentElement.classList.contains("noplay")) return;
  const svg = box.querySelector("svg"), still = matchMedia("(prefers-reduced-motion:reduce)").matches;
  const LON0 = -87.945, LON1 = -87.52, LAT1 = 42.03, K = Math.cos(41.85 * Math.PI / 180), SC = 300 / ((LON1 - LON0) * K), VB = svg.viewBox.baseVal;
  const PLAY = '<svg viewBox="0 0 16 16"><path d="M3 1.5v13l11-6.5z"/></svg>', STOP = '<svg viewBox="0 0 16 16"><path d="M3 2h4v12H3zM9 2h4v12H9z"/></svg>';
  const bar = document.createElement("div"); bar.className = "mplay"; bar.innerHTML = '<button type="button" aria-label="Play the years">' + PLAY + '</button><b></b><span>Watch every building permitted since 2019</span>'; document.querySelector("#homes-wards .mside").appendChild(bar);
  const dk = document.createElement("div"); dk.hidden = true; dk.innerHTML = window.scKy ? scKy([["dot", "#c8354a", "A building permitted that year"], ["dot", "#8c8e91", "Permitted in an earlier year"], ["size", "#5a6069", "Larger dots have more homes"]], "col") : ""; bar.after(dk);
  const btn = bar.querySelector("button"), yr = bar.querySelector("b"), tx = bar.querySelector("span"); let P = null, cv = null, raf = 0, t0 = 0, shown = -1;
  function draw(t){ // t = years since the first one, fractional
    const c = cv.getContext("2d"), r = Math.min(2, devicePixelRatio || 1), w = box.clientWidth, h = box.clientHeight; if (cv.width !== Math.round(w * r)){ cv.width = Math.round(w * r); cv.height = Math.round(h * r); }
    const s = w / VB.width; c.setTransform(r * s, 0, 0, r * s, 0, 0); c.clearRect(0, 0, VB.width, VB.height);
    for (const p of P){ const a = t - p.t; if (a < 0) continue; const pop = Math.min(1, a / .12), big = a < .12 ? 1 + .7 * (1 - pop) : 1, R = Math.min(9, .9 + Math.sqrt(p.h) * .42) * big * (.4 + .6 * pop);
      c.beginPath(); c.arc(p.x, p.y, R, 0, 7); c.fillStyle = a < 1 ? "rgba(200,53,74,.88)" : "rgba(26,29,33,.5)"; c.fill(); if (R > 2){ c.lineWidth = .5; c.strokeStyle = "#fff"; c.stroke(); } } }
  function frame(now){ if (!t0) t0 = now; const N = P.n, t = Math.min(N, (now - t0) / 1300); draw(t); const i = Math.min(N - 1, Math.floor(t)); if (i !== shown){ shown = i; const l = P.sum[i].toLocaleString("en-US") + " homes" + (i === N - 1 ? " so far" : ""); yr.textContent = P.y0 + i; tx.textContent = window.scTr ? scTr(l) : l; } if (t < N) raf = requestAnimationFrame(frame); else stop(); }
  function stop(){ cancelAnimationFrame(raf); raf = 0; btn.innerHTML = PLAY; btn.setAttribute("aria-label", "Play again"); }
  async function go(){ if (raf){ stop(); return; }
    if (!P){ btn.disabled = true; try { const T = await (await fetch("/tracker/data.json")).json(), ys = T.points.map(p => p[3]), y0 = Math.min(...ys), y1 = Math.max(...ys);
        const per = {}; P = T.points.map((p, i) => { const k = p[3], n = per[k] = (per[k] || 0) + 1; return {x: (p[0] - LON0) * K * SC, y: (LAT1 - p[1]) * SC, h: p[2], yr: k, n}; }); P.forEach(p => p.t = p.yr - y0 + .9 * p.n / per[p.yr]);
        P.y0 = y0; P.n = y1 - y0 + 1; P.sum = Array.from({length: P.n}, (_, i) => { const y = T.years.find(q => q.year === y0 + i); return y0 + i === T.ytd.year ? T.ytd.homes : y ? y.homes : 0; });
        P.sort((a, b) => a.t - b.t); cv = document.createElement("canvas"); cv.setAttribute("aria-hidden", "true"); box.appendChild(cv); } catch (e){ btn.disabled = false; tx.textContent = "The building list didn’t load. Try again."; return; } btn.disabled = false; }
    dk.hidden = false; if (still){ draw(P.n); yr.textContent = P.y0 + "–" + (P.y0 + P.n - 1); return; }
    btn.innerHTML = STOP; btn.setAttribute("aria-label", "Stop"); t0 = 0; shown = -1; raf = requestAnimationFrame(frame); }
  bar.style.cursor = "pointer"; bar.addEventListener("click", go); addEventListener("resize", () => { if (P && !raf) draw(P.n); });
})();
