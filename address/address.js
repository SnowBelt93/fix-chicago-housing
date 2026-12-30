/* Your address: one address (or a location) -> its alderperson, ballot, zoning, new buildings nearby, grants and ward news. Everything is matched on the device.
   Reads: lot/data (shape/addr.js), lot/rules.js, ballot/all.json + areas.json, wards/data, tracker/data.json, news (shape/topics.js). */
(function(){
  const $ = i => document.getElementById(i), esc = t => String(t == null ? "" : t).replace(/[&<>"]/g, c => ({"&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;"}[c])), num = n => Math.round(n).toLocaleString("en-US");
  const cache = {}, load = u => cache[u] || (cache[u] = fetch(u).then(r => { if (!r.ok) throw 0; return r.json(); })), say = t => { $("amsg").textContent = t || ""; };
  const today = new Intl.DateTimeFormat("en-CA", {timeZone: "America/Chicago"}).format(new Date());
  const inRing = (x, y, R) => { let c = false; for (let i = 0, j = R.length - 1; i < R.length; j = i++){ const [xi, yi] = R[i], [xj, yj] = R[j]; if ((yi > y) !== (yj > y) && x < (xj - xi) * (y - yi) / (yj - yi) + xi) c = !c; } return c; };
  const inside = (x, y, P) => P.some(p => inRing(x, y, p[0]) && !p.slice(1).some(h => inRing(x, y, h)));
  const KX = Math.cos(41.85 * Math.PI / 180) * 69.05, miles = (a, b, c, d) => Math.hypot((a - c) * KX, (b - d) * 69.05);
  const hc = n => `${num(n)} ${n === 1 ? "home" : "homes"}`, cand = n => `${n} ${n === 1 ? "candidate" : "candidates"}`, rows = L => `<ul class="h-rows">${L.map(([a, b]) => `<li>${a}<span>${b}</span></li>`).join("")}</ul>`, go = (...L) => `<div class="h-go">${L.map(([u, t, p]) => `<a class="sc-btn${p ? " primary" : ""}" href="${u}">${t}</a>`).join("")}</div>`;
  const card = (h, b) => `<section class="h-card"><h2>${h}</h2>${b}</section>`, day = d => window.scFmt ? scFmt.month(d) : d;

  function lot(P){      // what the lot tool answers first, in the same words
    if (!P) return card("Zoning on this lot", `<p class="h-p">Type a street address to see what the rules allow on its lot.</p>${go(["/lot/", "Open the zoning tool"])}`);
    const p = P.tile.p[P.k], B = p[8] >= 0 ? P.tile.b[p[8]] : null, I = zoneInfo(P.zone), condo = p[11]; let size = p[4], est = !size; if (!size) size = B ? Math.max(2 * B[0], 3125) : 3125;
    let now = condo || (p[5] >= 0 ? p[5] : B && B[2] ? B[2] : null); if (now === null && /^(100|190|241)$/.test(p[3])) now = 0;
    const can = homesFor(I, size), yr = p[6], a = []; let line = "";
    if (I.pd) line = "This site has its own plan, approved by the City Council."; else if (I.nohomes) line = "The zoning here doesn’t allow homes.";
    else { a.push([`${I.downtown ? "About " : ""}${num(can)}`, `${can === 1 ? "home" : "homes"} allowed today`]); if (now !== null) a.push([num(now), `${now === 1 ? "home" : "homes"} there now${yr ? ", built in " + yr : ""}`]);
      if (now !== null) line = now > can && now >= 2 ? `This building ${est ? "probably couldn’t" : "couldn’t"} be built today.` : can > now ? `The rules leave room for ${can - now === 1 ? "one more" : num(can - now) + " more"}.` : "The building fits today’s rules."; }
    return card("Zoning on this lot", (a.length ? `<div class="h-nums">${a.map(([n, t]) => `<div><b>${n}</b><span>${t}</span></div>`).join("")}</div>` : "") + `<p class="h-p"${a.length ? ' style="margin-top:12px"' : ""}>${P.zone ? `Zoned <span translate="no">${esc(P.zone)}</span>. ` : ""}${line}</p>` + go(["/lot/", "See the lot in 3D", 1]));
  }
  async function show(lon, lat, P, label){
    const note = $("amsg").textContent; say("Looking it up…");
    try {
      const [B, A, W, D] = await Promise.all([load("/ballot/all.json"), load("/ballot/areas.json"), load("/wards.json"), load("/wards/data/wards.json")]);
      const w = (W.find(x => inside(lon, lat, x.polys)) || {}).ward || (P && P.ward); if (!w){ say("That address is outside Chicago."); return; }
      const pd = Object.keys(A.police).find(k => inside(lon, lat, A.police[k])), pre = Object.keys(A.pre).find(k => k.startsWith(w + "-") && inside(lon, lat, A.pre[k])), pn = pre ? +pre.split("-")[1] : 0;
      const R = D.wards.find(x => x.w === w), [L, , , homes, zon, st] = B.w[w], ask = B.q.filter(([, , at]) => !Object.keys(at).length || (w in at && (at[w] === null || at[w].includes(pn)))).length;
      const near = B.s.map(s => [miles(lon, lat, s[3], s[4]), s]).sort((a, b) => a[0] - b[0])[0], d = near[0] < .1 ? "less than 0.1 miles" : near[0].toFixed(1) + " miles";
      const name = R.ald.name.split(", ").reverse().join(" "), up = today <= "2027-02-23", tel = R.ald.phone;
      const v = (R.votes || []).find(x => /2027/.test(x.n || x.t || "") && /budget/i.test(x.n || x.t || ""));
      const T = await load("/tracker/data.json").catch(() => null), hits = T ? T.points.map((p, i) => [p, T.where[i]]).filter(([p, x]) => x && x[1] >= "2023" && miles(lon, lat, p[0], p[1]) <= .5).sort((a, b) => b[1][1].localeCompare(a[1][1])) : [];
      const total = hits.reduce((s, [p]) => s + p[2], 0);
      const ballot = up ? card("Your ballot, Feb. 23", rows([["Mayor", cand(14)], [`Alderperson, Ward ${w}`, cand(L.length)], ["City clerk", cand(1)], ["City treasurer", cand(2)]].concat(pd ? [["Police district council", B.p[pd].length > 3 ? `Choose up to 3 of ${B.p[pd].length}` : cand(B.p[pd].length)]] : [], [["Questions", ask]])) + `<p class="h-note">Nearest early voting, from Feb. 8: <span translate="no">${esc(near[1][1])}</span>, ${d}.</p>` + go(["/ballot/", "See every name", 1], ["/ballot/#where", "Where to vote"])) : card("Elections", `<p class="h-p">The city voted on Feb. 23. If no one won more than half, a runoff decides it on April 6.</p>${go(["/mayor/", "Race for mayor", 1])}`);
      $("ph").querySelector("h1").textContent = label || "Ward " + w; $("ph").querySelector(".sc-lede").textContent = (label ? "Ward " + w : "Your location") + (pd ? ", Police District " + pd : "") + ".";
      const o = (n, h) => h.replace('<section class="h-card"', `<section class="h-card" style="--o:${n}"`);   // the order on a phone; two columns on anything wider
      const ald = card("Your alderperson", `<b class="h-name" translate="no">${esc(name)}</b>` + rows([...(v ? [["Vote on the 2027 budget", esc(v.v)]] : []), ["Homes permitted in the ward since 2023", num(homes)], ["Zoning changes since May 2023", num(zon)], ["Street projects committed in 2026", `$${(st / 1e6).toFixed(1)}&nbsp;million`]]) + go(["/wards/#" + w, "See the full record", 1], ...(tel ? [["tel:" + tel.replace(/[^\d+]/g, ""), "Call the office"]] : []))), built = card("New buildings nearby", `<p class="h-p"${hits.length ? ' style="margin-bottom:10px"' : ""}>${total ? `${hc(total)} permitted within half a mile since 2023.` : "No new homes permitted within half a mile since 2023."}</p>` + (hits.length ? rows(hits.slice(0, 3).map(([p, x]) => [`<span translate="no" style="color:inherit;text-align:left">${esc(x[0])}</span>`, `${hc(p[2])}, ${day(x[1])}`])) : "") + go(["/tracker/#near", "See the map", 1])), grants = card("Grants and assistance", `<p class="h-p">Choose what describes you to see the programs you may qualify for.</p><div class="h-chips">${[["buyer", "Home buyer"], ["owner", "Homeowner"], ["renter", "Renter"], ["landlord", "Landlord"], ["business", "Business owner"]].map(([k, t]) => `<a href="/grants/?for=${k}">${t}</a>`).join("")}</div>`);
      $("aout").innerHTML = `<div class="h-cols"><div>${o(1, ald)}${o(3, lot(P))}${o(5, grants)}</div><div>${o(2, ballot)}${o(4, built)}</div></div>`
        + `<section class="h-card" data-news="ward" data-ward="${w}" data-n="4" hidden></section>`;
      $("amore").hidden = true; if (window.scNews) scNews($("aout")); say(P ? note : ""); try { localStorage.setItem("sc-ward", w); } catch (e) {}
    } catch (e) { say("The records for this address didn’t load. Refresh to try again."); }
  }
  let hit = false; const box = SCAddr.attach($("ain"), $("asg"), P => { hit = true; $("ain").value = P.label; if (window.scSetAddr) scSetAddr(P.label); show(P.lon, P.lat, P, P.label); }, say);
  const find = () => { say(""); hit = false; return box.pickText().then(() => { if (!hit && !$("amsg").textContent) say("We couldn’t find that street. Try a number and a street name."); }); };
  $("af").addEventListener("submit", e => { e.preventDefault(); if ($("ain").value.trim()) find(); else $("ain").focus(); });
  $("aloc").addEventListener("click", () => { if (!navigator.geolocation){ say("Your browser can’t share a location. Type an address."); return; } say("Finding your location…"); navigator.geolocation.getCurrentPosition(p => { $("ain").value = ""; show(p.coords.longitude, p.coords.latitude, null, ""); }, () => say("We couldn’t get your location. Type an address.")); });
  let q = new URLSearchParams(location.search).get("q"); if (!q) try { q = localStorage.getItem("sc-addr"); } catch (e) {} if (q){ $("ain").value = q; find(); }
})();
