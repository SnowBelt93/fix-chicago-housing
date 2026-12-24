/* Charts that draw themselves (Kyle, Dec. 23, 2026). Used by /progress/, /tracker/, /wards/ and the embeds.
   Each chart draws once, when it first comes on screen: bars grow, lines draw, big numbers count up. Nothing loops.
   The page's own HTML is always the finished chart, so with motion off, no script, or in print it is simply there.
   Pictures: <img data-act="x.webp"> shows its first frame, plays the clip once when seen, and again when tapped. */
(function(){
  if (window.scDraw) return;
  const RM = matchMedia("(prefers-reduced-motion: reduce)").matches, OUT = "cubic-bezier(.22,.8,.24,1)", seen = new WeakSet(), all = new Set();
  window.scDraw = scan; if (RM || !Element.prototype.animate || !("IntersectionObserver" in window)) { window.scDraw = () => {}; return; }
  const hold = (el, frames, o) => { const a = el.animate(frames, {duration: 800, easing: OUT, fill: "backwards", ...o}); a.pause(); all.add(a); a.onfinish = () => all.delete(a); return a; };

  /* each maker returns the animations that draw one chart */
  const wide = (els, o = {}) => [...els].map((e, i) => { const r = e.closest(".ax") && e.classList.contains("dn");
    return hold(e, [{transform: "scaleX(0)", transformOrigin: r ? "100% 50%" : "0 50%"}, {transform: "none", transformOrigin: r ? "100% 50%" : "0 50%"}], {delay: Math.min(i * 45, 700), ...o}); });
  const wipe = (els, o = {}) => [...els].map((e, i) => hold(e, [{clipPath: "inset(0 100% 0 0)"}, {clipPath: "inset(0 0 0 0)"}], {delay: Math.min(i * 60, 700), ...o}));
  const fade = (els, delay) => [...els].map(e => hold(e, [{opacity: 0}, {opacity: 1}], {duration: 350, delay}));
  function columns(c){                                   /* HTML bar charts: the whole column grows from the ground and its number rides on top */
    const cols = [...c.querySelectorAll(".bc")], step = Math.min(70, 600 / cols.length), end = 650 + step * cols.length, A = [];
    cols.forEach((b, k) => { const bars = [...b.children].filter(e => e.tagName === "I"), full = bars.reduce((t, e) => t + e.offsetHeight, 0); let above = 0;
      for (const e of bars){ const o = `50% ${full - above}px`; A.push(hold(e, [{transform: "scaleY(0)", transformOrigin: o}, {transform: "none", transformOrigin: o}], {delay: k * step})); above += e.offsetHeight; }
      const v = b.querySelector(".bv"); if (v) A.push(hold(v, [{transform: `translateY(${full}px)`}, {transform: "none"}], {delay: k * step})); });
    return [...A, ...wipe(c.querySelectorAll(".ref"), {delay: end * .75, duration: 600}), ...fade(c.querySelectorAll(".reft"), end + 200)];
  }
  function drawing(s){                                   /* SVG charts: bars grow from the axis, solid lines are drawn, dashed ones wiped in */
    const A = [], bars = [...s.querySelectorAll("rect")].filter(r => +r.getAttribute("height") > 0), xs = [...new Set(bars.map(r => r.getAttribute("x")))];
    const base = Math.max(0, ...bars.map(r => +r.getAttribute("y") + +r.getAttribute("height")));
    for (const r of bars){ const o = `0px ${base}px`; r.style.transformBox = "view-box"; A.push(hold(r, [{transform: "scaleY(0)", transformOrigin: o}, {transform: "none", transformOrigin: o}], {delay: xs.indexOf(r.getAttribute("x")) * 40})); }
    const end = bars.length ? xs.length * 40 + 350 : 0;
    s.querySelectorAll("path,line,polyline").forEach(p => { if (/^#(eef0f3|e|f)/.test(p.getAttribute("stroke") || "") || (p.getAttribute("fill") || "none") !== "none" && p.tagName === "path") return;
      if (p.getAttribute("stroke-dasharray")) { A.push(hold(p, [{clipPath: "inset(-9px 100% -9px 0)"}, {clipPath: "inset(-9px 0 -9px 0)"}], {duration: bars.length ? 600 : 1200, delay: end})); return; }
      const n = p.getTotalLength ? p.getTotalLength() : 0; if (n > 30) A.push(hold(p, [{strokeDasharray: `${n} ${n}`, strokeDashoffset: n}, {strokeDasharray: `${n} ${n}`, strokeDashoffset: 0}], {duration: 1300, delay: end, easing: "cubic-bezier(.45,.05,.3,1)"})); });
    const dots = [...s.querySelectorAll("circle")]; dots.forEach((c, i) => A.push(hold(c, [{opacity: 0}, {opacity: 1}], {duration: 200, delay: end + 1100 * i / dots.length})));
    return [...A, ...fade(s.querySelectorAll("text.halo"), end + 350)];
  }
  function shades(s){                                    /* ward maps: the lightest wards first, the darkest last, so the eye lands on where the most is */
    const lum = p => { const m = getComputedStyle(p).fill.match(/\d+/g) || [255, 255, 255]; return +m[0] * .3 + +m[1] * .6 + +m[2] * .1; };
    const P = [...s.querySelectorAll("path")].map(p => [p, lum(p)]).sort((a, b) => b[1] - a[1]);
    return P.map(([p], i) => hold(p, [{fill: "#eef1f4"}, {}], {duration: 500, delay: i * 16, easing: "ease-out"}));
  }
  const KINDS = [[".pg .chart, body.emb .chart", columns], ["svg.chart, svg.lawsvg", drawing], ["svg.wmap", shades],
    [".pg .ub", e => wipe(e.querySelectorAll(".tr i"), {duration: 1100, easing: "ease-out"})], [".pg .hb:not(.ub), .pg .dv", e => wide(e.querySelectorAll(".tr i, .ax i"))], [".pg .fin", e => wipe(e.querySelectorAll(".st, .lots"), {duration: 1000, easing: "ease-out"})], [".pg .funnel", e => wide(e.querySelectorAll(".fb i"))],
    [".pg .split, .pg .stack", e => wipe([e])], [".pg .meter", e => wide(e.querySelectorAll("i"))], [".mdraw svg, .pg .yb svg, .pg .brow svg", e => [...e.querySelectorAll(".up")].map((g, i) => { g.style.transformBox = "fill-box"; return hold(g, [{transform: "scaleY(0)", transformOrigin: "50% 100%"}, {transform: "scaleY(1.06)", transformOrigin: "50% 100%", offset: .8}, {transform: "none", transformOrigin: "50% 100%"}], {duration: 620, delay: Math.min(i * 34, 1100)}); })],
    [".mbars", e => wide(e.querySelectorAll(".t i"))]];

  /* numbers count up; a number that changes (another ward) rolls from the old value to the new one. Years, dates, votes and scores stay put. */
  const NUM = ".pg .tile > b, .pg .facts b, .pg .lead .n b, .nums b, .hero .big b", LAST = new Map();
  const key = b => { const g = b.closest("[id]"); return g && g.matches(".nums") ? g.id + [...g.querySelectorAll("b")].indexOf(b) : null; };
  function count(b){
    const t = b.childNodes.length === 1 && b.firstChild.nodeType === 3 ? b.firstChild.nodeValue : ""; const m = t.match(/^([^\d]{0,3})(\d{1,3}(?:,\d{3})+|\d+)(\.\d+)?([^\d]*)$/);
    if (!m || /^(19|20)\d\d$/.test(m[2]) || /[a-z]{3,}\.? ?$/i.test(m[1]) || m[1].includes("#")) return null;
    const to = +(m[2].replace(/,/g, "") + (m[3] || "")), dp = m[3] ? m[3].length - 1 : 0, k = key(b), from = k && LAST.has(k) ? LAST.get(k) : 0; if (k) LAST.set(k, to); if (to === from || to < 3) return null;
    const fmt = v => m[1] + (m[2].includes(",") || to >= 1000 && m[2].length > 4 ? v.toLocaleString("en-US", {minimumFractionDigits: dp, maximumFractionDigits: dp}) : v.toFixed(dp)) + m[4];
    return () => { const t0 = performance.now(), D = 900, n = b.firstChild; b.style.fontVariantNumeric = "tabular-nums";
      const f = now => { const u = Math.min(1, (now - t0) / D), e = 1 - Math.pow(1 - u, 4); if (b.firstChild !== n) return; n.nodeValue = u < 1 ? fmt(from + (to - from) * e) : t; if (u < 1) requestAnimationFrame(f); else b.style.fontVariantNumeric = ""; };
      requestAnimationFrame(f); };
  }

  const jobs = new Map();
  const io = new IntersectionObserver(es => es.forEach(e => { if (!e.isIntersecting) return; const j = jobs.get(e.target); io.unobserve(e.target); jobs.delete(e.target); if (j) j(); }), {rootMargin: "0px 0px -14% 0px"});
  const ion = new IntersectionObserver(es => es.forEach(e => { if (!e.isIntersecting) return; const j = jobs.get(e.target); ion.unobserve(e.target); jobs.delete(e.target); if (j) j(); }));
  function scan(root){
    root = root && root.querySelectorAll ? root : document;
    const each = (sel, f) => { if (root.matches && root.matches(sel)) f(root); root.querySelectorAll(sel).forEach(f); };
    for (const [sel, make] of KINDS) each(sel, e => { if (seen.has(e) || !e.getClientRects().length) return; seen.add(e); const A = make(e); if (!A.length) return; jobs.set(e, () => A.forEach(a => a.play())); io.observe(e); });
    each(NUM, b => { if (seen.has(b)) return; seen.add(b); const go = count(b); if (go){ jobs.set(b, go); ion.observe(b); } });
    each("img[data-act]", act);
  }
  function act(img){
    if (seen.has(img)) return; seen.add(img); let data = null, busy = 0; const still = img.src, ms = +img.dataset.ms || 4000;
    const load = () => data || (data = fetch(img.dataset.act).then(r => { if (!r.ok) throw 0; return r.blob(); }));
    const play = () => { if (busy) return; busy = 1; load().then(b => { const u = URL.createObjectURL(b.slice(0, b.size, "image/webp")); img.src = u; setTimeout(() => { busy = 0; }, ms); }).catch(() => { img.src = still; busy = 0; }); };
    img.classList.add("sc-act"); img.addEventListener("click", play); jobs.set(img, () => setTimeout(play, 500)); io.observe(img);
  }
  addEventListener("beforeprint", () => { all.forEach(a => a.finish()); });
  const go = () => { scan(document); new MutationObserver(ms => ms.forEach(m => m.addedNodes.forEach(n => { if (n.nodeType === 1) scan(n); }))).observe(document.body, {childList: true, subtree: true});
    document.addEventListener("toggle", e => scan(e.target), true); };
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", go); else go();
})();
