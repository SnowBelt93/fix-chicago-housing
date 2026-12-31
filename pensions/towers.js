/* The four pension funds as rooftop water tanks (Dec. 23, 2026). A tank's size is what the fund owes in 2025; the water is the money it holds; the dashed line is 90%.
   Towers.draw(el, [{key, name, owed, full (0-1), pay}]) ; one drawing per page, sized to its box. */
"use strict";
window.Towers = (() => {
  const still = matchMedia("(prefers-reduced-motion:reduce)").matches, n1 = v => v.toFixed(1), rnd = s => { const x = Math.sin(s * 91.7) * 43758.5453; return x - Math.floor(x); };
  const R = (x, y, w, h, f, m = "") => `<rect x="${n1(x)}" y="${n1(y)}" width="${n1(Math.max(0, w))}" height="${n1(Math.max(0, h))}" fill="${f}" ${m}/>`, P = (d, f, m = "") => `<path d="${d}" fill="${f}" ${m}/>`;
  const BR = [["#a9563f", "#934734", "#be6d54"], ["#94744a", "#7f6139", "#a98a60"], ["#8c4a3c", "#783c30", "#a35d4d"], ["#b9714f", "#a26042", "#cb8765"]];
  const name = F => F.map(f => window.scTr ? scTr(f.name) : f.name).join("|");
  function stage(el, F){
    const W = el.clientWidth, H = el.clientHeight, sm = W < 620, max = Math.max(...F.map(f => f.owed)), rel = F.map(f => Math.sqrt(f.owed / max));
    const L = sm ? 0 : Math.max(330, (W - 1400) / 2 + 330), area = W - L, gap = sm ? 6 : 18, sumw = rel.reduce((a, b) => a + Math.max(b, sm ? .5 : .56), 0), unit = Math.min((area - gap * 5) / sumw, sm ? 150 : 250), tw = unit * .86;
    const roofY = H * (sm ? .73 : .745), topRoom = sm ? 92 : 14, legs = sm ? 20 : 34, maxH = roofY - topRoom - legs - tw * .3, th0 = Math.min(maxH, tw * .92);
    let g = `<defs><linearGradient id="twS" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#bcd9ea"/><stop offset=".8" stop-color="#eef4f6"/></linearGradient><linearGradient id="twW" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#4ea3cc"/><stop offset="1" stop-color="#22608f"/></linearGradient><linearGradient id="twB" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#fff" stop-opacity=".22"/><stop offset=".35" stop-color="#fff" stop-opacity="0"/><stop offset="1" stop-color="#2a1a10" stop-opacity=".28"/></linearGradient></defs>` + R(0, 0, W, H, "url(#twS)");
    const s = sm ? 1.1 : Math.max(1.5, W / 1000), iw = 1510 * s, ih = 120 * s; for (let x = W - iw * (sm ? .62 : .86); x > -iw; x -= iw) g += `<image href="/shape/art/row.svg" x="${n1(x)}" y="${n1(roofY + 26 - ih)}" width="${n1(iw)}" height="${n1(ih)}" opacity=".7"/>`; g += `<image href="/shape/art/row.svg" x="${n1(W - iw * (sm ? .62 : .86) + iw)}" y="${n1(roofY + 26 - ih)}" width="${n1(iw)}" height="${n1(ih)}" opacity=".7"/>`;
    // the block: one brick building per fund, each with its name painted on the wall
    const slot = F.map((f, i) => Math.max(rel[i], sm ? .5 : .56) * unit), tot = slot.reduce((a, b) => a + b, 0), pad = (area - tot) / 4; let x = L; const T = [];
    if (L){ g += R(0, roofY + 34, L, H, "#cdb591") + R(0, roofY + 28, L, 7, "#e2cfb0"); for (let i = 0; i < L / 46; i++) for (let j = 0; j < 3; j++) g += R(14 + i * 46, roofY + 48 + j * 40, 20, 26, "#7f93a3") + R(14 + i * 46, roofY + 46 + j * 40, 20, 3, "#efe2ca"); }
    F.forEach((f, i) => { const w = slot[i] + pad, c = BR[i % 4], ry = roofY + (sm ? 0 : [0, 14, 4, 18][i]), k = tw / 200; g += R(x, ry, w, H - ry, c[0]); for (let y = ry + 14; y < H; y += 6) g += R(x, y, w, .7, c[1], `opacity=".6"`); for (let q = 0; q < w * (H - ry) / 420; q++) g += R(x + rnd(q + i * 77) * (w - 10), ry + 14 + Math.floor(rnd(q * 3 + i) * (H - ry - 14) / 6) * 6 + .7, 9, 5.3, rnd(q) > .5 ? c[2] : c[1], `opacity=".4"`);
      g += R(x - 2, ry - 3, w + 4, 9, "#e8dcc4") + R(x - 2, ry + 5, w + 4, 3, "#b7a583") + R(x + w - 1.2, ry + 8, 1.2, H, "#5e3329", `opacity=".5"`);
      const cx = x + w / 2, W1 = rel[i] * tw, H1 = Math.max(sm ? 34 : 60, rel[i] * th0), y1 = ry - 4 - legs * (.65 + .35 * rel[i]), y0 = y1 - H1, b = W1 / 2;
      // legs, ladder, the catwalk
      for (const q of [-.8, -.27, .27, .8]) g += `<path d="M${n1(cx + b * q)} ${n1(y1)}V${n1(ry - 3)}" stroke="#4c5863" stroke-width="${n1(Math.max(2, 4 * k))}"/>`; g += `<path d="M${n1(cx - b * .8)} ${n1(y1)}L${n1(cx - b * .27)} ${n1(ry - 3)}M${n1(cx - b * .27)} ${n1(y1)}L${n1(cx - b * .8)} ${n1(ry - 3)}M${n1(cx + b * .8)} ${n1(y1)}L${n1(cx + b * .27)} ${n1(ry - 3)}M${n1(cx + b * .27)} ${n1(y1)}L${n1(cx + b * .8)} ${n1(ry - 3)}" stroke="#66737f" stroke-width="1.4" fill="none"/>` + R(cx - b - 5, y1 - 1, W1 + 10, 5, "#4c5863");
      // the tank: cedar staves and hoops, cut away so the water shows
      const nS = Math.max(7, Math.round(W1 / 11)); for (let q = 0; q < nS; q++) g += R(cx - b + W1 * q / nS, y0, W1 / nS + .3, H1, ["#a97c50", "#b5885b", "#9e7247", "#ad8155"][Math.floor(rnd(q + i * 9) * 4)]);
      const m = Math.max(5, W1 * .075), ix = cx - b + m, iw2 = W1 - 2 * m, it = y0 + m, ih2 = H1 - m - 4; g += R(ix, it, iw2, ih2, "#2f3f4b") + R(ix, it, iw2, ih2, "url(#twB)");
      g += `<clipPath id="twc${i}"><rect x="${n1(ix)}" y="${n1(it)}" width="${n1(iw2)}" height="${n1(ih2)}"/></clipPath><g clip-path="url(#twc${i})"><path class="st" d="M${n1(ix + iw2 * .82)} ${n1(it)}V${n1(it + ih2)}" stroke="#7cc3e2" stroke-width="4" stroke-dasharray="14 5" fill="none"/><g class="wa">${P(`M${n1(ix - 60)} 0` + Array.from({length: Math.ceil((iw2 + 120) / 30)}, () => "q7.5 -5 15 0t15 0").join("") + `V${n1(ih2 + 10)}H${n1(ix - 60)}Z`, "url(#twW)", `class="wv"`)}</g></g>`;
      for (const q of [.16, .5, .86]) g += R(cx - b - 1, y0 + H1 * q, m + 1, 3, "#5b6670") + R(cx + b - m, y0 + H1 * q, m + 1, 3, "#5b6670"); g += R(cx - b, y0, W1, H1, "url(#twB)", `pointer-events="none"`);
      const l9 = it + ih2 * .1; g += `<path d="M${n1(cx - b - 3)} ${n1(l9)}H${n1(cx + b + 3)}" stroke="#ffd166" stroke-width="2" stroke-dasharray="6 4"/>`;
      // conical roof with a hatch and a finial
      const rh = W1 * .27; g += P(`M${n1(cx - b - 7)} ${n1(y0 + 1)}L${n1(cx)} ${n1(y0 - rh)}L${n1(cx + b + 7)} ${n1(y0 + 1)}Z`, "#5d6b76") + P(`M${n1(cx)} ${n1(y0 - rh)}L${n1(cx + b + 7)} ${n1(y0 + 1)}H${n1(cx + b * .1)}Z`, "#495661") + R(cx - 1.2, y0 - rh - 9, 2.4, 10, "#495661") + `<circle cx="${n1(cx)}" cy="${n1(y0 - rh - 10)}" r="3" fill="#e4002b"/>`;
      const fs = sm ? (W1 < 60 ? 13 : 18) : Math.max(19, W1 * .19); g += `<text class="pc" x="${n1(cx)}" y="${n1(it + ih2 * .56)}" text-anchor="middle" font-size="${n1(fs)}" font-weight="700" fill="#fff" stroke="#1c3a52" stroke-width="${n1(fs * .16)}" paint-order="stroke" stroke-linejoin="round"></text>`;
      // painted wall sign
      const sy = ry + (sm ? 30 : 38), nm = (window.scTr ? scTr(f.name) : f.name).split(" "), fz = Math.max(sm ? 10 : 13, Math.min(sm ? 12 : 18, w * (sm ? .155 : .1))); g += nm.map((t, j) => `<text x="${n1(cx)}" y="${n1(sy + j * fz * 1.15)}" text-anchor="middle" font-size="${n1(fz)}" font-weight="700" fill="#fff" opacity=".94">${t}</text>`).join("") + `<text class="ow" x="${n1(cx)}" y="${n1(sy + nm.length * fz * 1.15 + 1)}" text-anchor="middle" font-size="${n1(sm ? Math.min(10.5, w * .15) : 13.5)}" font-weight="500" fill="#fff" opacity=".9"></text>`;
      T.push({it, ih2, lev: null}); x += w; });
    el.innerHTML = `<svg viewBox="0 0 ${W} ${H}" width="${W}" height="${H}" font-family="Instrument Sans,system-ui,sans-serif">${g}</svg>`;
    const q = c => [...el.querySelectorAll(c)]; return {W, H, T, nm: name(F), wa: q(".wa"), pc: q(".pc"), ow: q(".ow"), st: q(".st")}; }
  function draw(el, F){ if (el.clientWidth < 200) return; let S = el._S; if (!S || S.W !== el.clientWidth || S.H !== el.clientHeight || S.nm !== name(F)) S = el._S = stage(el, F);
    const mp = Math.max(...F.map(f => f.pay)); F.forEach((f, i) => { const t = S.T[i], lev = Math.max(0, Math.min(1.02, f.full)); S.wa[i].style.transform = `translateY(${n1(t.it + t.ih2 * (1 - lev))}px)`; S.pc[i].textContent = Math.round(f.full * 100) + "%"; S.ow[i].textContent = f.short; S.st[i].style.strokeWidth = n1(1.5 + 8 * f.pay / mp); }); }
  return {draw};
})();
