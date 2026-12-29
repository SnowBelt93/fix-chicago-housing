/* The money, drawn as it moved: who gave it on the left, who got it on the right, every stream as wide as its dollars. A question lights part of it; so does a name.
   Numbers from tools/mayor/page.py. Without motion the lit part just appears. */
(function(){
  const D = JSON.parse(document.getElementById("fd").textContent), box = document.getElementById("fl0"), svg = document.getElementById("fs0"), say = document.getElementById("say"), CALM = matchMedia("(prefers-reduced-motion: reduce)").matches, NS = "http://www.w3.org/2000/svg";
  const esc = t => String(t).replace(/[&<>"]/g, c => ({"&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;"}[c])), el = (n, a, p) => { const e = document.createElementNS(NS, n); for (const k in a) e.setAttribute(k, a[k]); if (p) p.appendChild(e); return e; };
  const usd = v => v >= 999500 ? "$" + (v / 1e6).toFixed(1).replace(/\.0$/, "") + " million" : "$" + (v >= 1e4 ? Math.round(v / 1000) * 1000 : Math.round(v)).toLocaleString("en-US"), tiny = v => v >= 999500 ? "$" + (v / 1e6).toFixed(1).replace(/\.0$/, "") + "M" : "$" + Math.max(1, Math.round(v / 1000)) + "K", pct = u => u < .01 ? "under 1%" : Math.round(u * 100) + "%";
  const sum = a => a.reduce((x, y) => x + y, 0), R = D.r, S = D.f.map((_, i) => sum(R.map(r => r[3][i])));
  let mode = D.a[0].k, G = null, wide = 0;
  const lab = R.map(r => { const b = document.createElement("button"); b.type = "button"; b.className = "to"; b.innerHTML = `<b translate="no">${esc(r[1])}</b><i>${tiny(sum(r[3]))}</i>`; b.setAttribute("aria-label", `${r[2]}, ${usd(sum(r[3]))}. Show where it came from`); b.onclick = () => pick(mode === r[0] ? D.a[0].k : r[0]); box.appendChild(b); return b; });
  const src = D.f.map((t, i) => { const d = document.createElement("div"); d.className = "fr0"; d.innerHTML = `<b data-i="Givers: ${esc(t)}">${esc(t)}</b><span>${usd(S[i])}</span>`; box.appendChild(d); return d; });

  /* where everything sits: names get at least a line each; the sources spread out beside them */
  function lay(){
    const W = box.clientWidth, ph = W < 560, k = (ph ? 5.4 : 8.6) / 1e6, row = ph ? 27 : 31, lw = ph ? 137 : 190, slots = R.map(r => Math.max(row, sum(r[3]) * k + (ph ? 7 : 10))), H = sum(slots) + 6, nx = W - lw - 9;
    svg.setAttribute("width", W); svg.setAttribute("height", H); box.style.height = H + "px"; svg.textContent = "";
    let y = 3; const T = R.map((r, i) => { const h = Math.max(1.5, sum(r[3]) * k), t = y + (slots[i] - h) / 2; lab[i].style.cssText = `top:${y}px;height:${slots[i]}px;left:${nx + 9}px;width:${lw}px`; y += slots[i]; return {t, h, at: t}; });
    const th = ph ? 40 : 46, room = (H - sum(S) * k - D.f.length * th) / (D.f.length - 1); let z = 0; const F = S.map((s, i) => { const h = Math.max(1.5, s * k); src[i].style.top = z + "px"; const t = z + th; z = t + h + room; return {t, h, at: t}; });
    const base = el("g", {class: "bs"}, svg), clip = el("clipPath", {id: "fcl"}, svg), cr = el("rect", {x: 0, y: 0, width: W, height: H}, clip), lit = el("g", {class: "lt", "clip-path": "url(#fcl)"}, svg), run = el("g", {class: "rn", "clip-path": "url(#fcl)"}, svg);
    F.forEach(f => el("rect", {x: 0, y: f.t, width: 8, height: f.h, rx: Math.min(2, f.h / 2), class: "nd"}, svg)); T.forEach(t => el("rect", {x: nx, y: t.t, width: 5, height: t.h, rx: Math.min(2, t.h / 2), class: "nd"}, svg));
    const L = []; F.forEach((f, i) => R.forEach((r, j) => { const v = r[3][i]; if (v < 1) return; const h = v * k; L.push({i, j, v, a: f.at, b: 0, h}); f.at += h; })); T.forEach((t, j) => L.filter(l => l.j === j).forEach(l => { l.b = t.at; t.at += l.h; }));
    const x0 = 8, x1 = nx, c = (x1 - x0) * .52, rib = (l, h) => { const w = Math.max(.7, h), a = l.a, b = l.b; return `M${x0} ${a}C${x0 + c} ${a} ${x1 - c} ${b} ${x1} ${b}V${b + w}C${x1 - c} ${b + w} ${x0 + c} ${a + w} ${x0} ${a + w}Z`; };
    L.forEach(l => el("path", {d: rib(l, l.h)}, base)); G = {L, k, W, H, cr, lit, run, rib, x0, x1, c}; light(false);
  }
  const share = l => { const r = R[l.j][0]; return mode === "all" ? l.v : mode === "top" ? (l.j ? 0 : l.v) : mode === "two" || mode === "hall" ? D[mode][r][l.i] : r === mode ? l.v : 0; };
  let tm = 0;
  function light(move){
    G.lit.textContent = G.run.textContent = ""; const am = mode === "hall"; G.lit.classList.toggle("am", am);
    const on = new Set(), from = new Set(); G.L.forEach(l => { const v = share(l); if (v < 1) return; on.add(l.j); from.add(l.i); const h = v * G.k; el("path", {d: G.rib(l, h)}, G.lit);
      if (!CALM && h > 1.4){ const a = l.a + h / 2, b = l.b + h / 2, w = Math.min(3.2, h * .5), len = 900; const p = el("path", {d: `M${G.x0} ${a}C${G.x0 + G.c} ${a} ${G.x1 - G.c} ${b} ${G.x1} ${b}`, "stroke-width": w, "stroke-dasharray": `${w * 1.6} 46`}, G.run); p.style.animationDelay = -((l.i * 7 + l.j * 3) % 11) * .23 + "s"; } });
    lab.forEach((b, j) => { b.classList.toggle("off", !on.has(j)); b.setAttribute("aria-pressed", R[j][0] === mode); }); src.forEach((d, i) => d.classList.toggle("off", !from.has(i)));
    if (move && !CALM){ clearTimeout(tm); G.run.style.opacity = 0; G.cr.animate([{width: "0px"}, {width: G.W + "px"}], {duration: 850, easing: "cubic-bezier(.5,.1,.3,1)"}); tm = setTimeout(() => G.run.style.opacity = "", 700); }
  }
  /* the words above it: a question's answer, or one person's money, told the same way for all 14 */
  function words(k){
    const A = D.a.find(a => a.k === k); if (A) return `<h2>${A.h}</h2><p>${A.p}</p>`;
    const r = R.find(r => r[0] === k), t = sum(r[3]), i = r[3].indexOf(Math.max(...r[3])), h = sum(D.hall[k]), what = ["people", "unions", "businesses", "", "political funds"][i], n = `<span translate="no">${esc(r[2])}</span>`;
    const u = r[3][i] / t; return `<h2>${n} has raised ${usd(t)}.</h2><p>${u > .995 ? "All of it" : (u > .985 ? "Nearly all of it, " : u > .5 ? "Most of it, " : "The largest part, ") + pct(u) + ","} ${i === 3 ? "is their own money or loans" : "came from " + what}. ${h >= 1 ? `At least ${usd(h)}, ${pct(h / t)}, came from groups that deal with City Hall.` : "We found nothing from groups that deal with City Hall."} <a href="/mayor/${k}/">Plans, record and money</a></p>`;
  }
  function pick(k, first){ mode = k; say.innerHTML = words(k); document.querySelectorAll("#flow .ask button").forEach(b => b.setAttribute("aria-pressed", b.dataset.a === k)); if (!CALM && !first) [...say.children].forEach((e, i) => e.animate([{opacity: 0, transform: "translateY(8px)"}, {opacity: 1, transform: "none"}], {duration: 320, delay: i * 60, easing: "ease-out", fill: "backwards"})); light(!first); }
  function still(){ const p = say.cloneNode(); p.removeAttribute("id"); p.removeAttribute("aria-live"); p.style.cssText = `position:absolute;visibility:hidden;min-height:0;width:${say.clientWidth}px`; say.parentNode.appendChild(p); let h = 0; D.a.map(a => a.k).concat(R.map(r => r[0])).forEach(k => { p.innerHTML = words(k); if (window.scWalk) scWalk(p); h = Math.max(h, p.offsetHeight); }); p.remove(); say.style.minHeight = h + "px"; }      // the drawing never jumps when the words change
  document.querySelectorAll("#flow .ask button").forEach(b => b.onclick = () => { pick(b.dataset.a); });
  const size = () => { const w = box.clientWidth; if (!w || w === wide) return; wide = w; lay(); still(); }; size(); new ResizeObserver(size).observe(box); if (document.fonts) document.fonts.ready.then(still); addEventListener("sc-tr", still);
  if (!CALM && "IntersectionObserver" in window){ let once = false; new IntersectionObserver(e => { box.classList.toggle("idle", !e[0].isIntersecting); if (e[0].isIntersecting && !once){ once = true; light(true); } }, {threshold: .15}).observe(box); }
})();
