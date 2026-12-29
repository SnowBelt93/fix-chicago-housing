/* The numbers beside each transit and housing idea on the campaigns' form (campaign/form.js), read from our own two simulators, one idea at a time.
   node tools/mayor/facts.cjs ../work/kit.js  (a server on 8765 must be serving this folder) → tools/mayor/facts.json; then python3 tools/mayor/items.py.
   Rerun after any change to the housing model, the transit model, the network or the proposals. */
const K = require(require("path").resolve(process.argv[2])), fs = require("fs"), path = require("path"), ROOT = path.join(__dirname, "../.."), BASE = K.BASE || "http://localhost:8765";
(async () => {
  const b = await K.launch(), c = await b.newContext({viewport:{width:1200, height:800}, reducedMotion:"reduce"}); await K.route(c); const out = {read:new Date().toISOString().slice(0, 10)};
  /* housing: each idea alone, on the city goal. Rules that only change what rezoned land yields are measured on top of six stories near the L */
  let p = await c.newPage(); await p.route("**/housing/?qa=1", r => r.fulfill({contentType:"text/html", body:fs.readFileSync(ROOT + "/housing/index.html", "utf8").replace("window.__fch = {", "window.__fch = {compute, totals, blankPlan, ready: () => loaded === 77 && dataReady, set: q => { plan = q; }, ")}));
  await p.goto(BASE + "/housing/?qa=1"); await p.waitForFunction(() => window.__fch && __fch.ready(), null, {timeout:150000, polling:1000});
  out.homes = await p.evaluate(() => { const F = window.__fch, run = f => { const q = F.blankPlan(); q.g = 3; f(q); F.set(q); for (const k in F.AREAS) F.compute(F.AREAS[k], true); const t = F.totals(); return [Math.round(t.total), Math.round(t.affordable ?? t.aff ?? 0)]; }, o = {}, base = run(q => q.tod = 3);
    o._keys = Object.keys(F.totals()); for (const [k, n] of [["tod", 6], ["metra", 4], ["corr", 4], ["office", 3]]) o[k] = Array.from({length:n}, (_, i) => run(q => q[k] = i + 1)[0]); o.str = [1, 2].map(v => run(q => q.p.str = v)[0]);
    for (const k of ["build", "adu", "lots", "camb", "vac", "social", "comm", "mega", "vland", "down", "rentc"]) o[k] = run(q => q.p[k] = 1)[0];
    for (const k of ["stair", "pre", "permits"]) o[k + "+"] = run(q => { q.tod = 3; q.p[k] = 1; })[0] - base[0];
    o.aro = [0, 1, 2, 3].map(v => run(q => { q.tod = 3; q.p.aro = v; })); return o; });
  await p.close();
  p = await c.newPage(); await p.goto(BASE + "/transit/"); await p.waitForFunction(() => typeof PRESETS !== "undefined" && PRESETS.length && typeof soloRiders === "function", null, {timeout:60000}); await p.waitForTimeout(9000);
  out.transit = await p.evaluate(async () => { const o = {}, nap = t => new Promise(r => setTimeout(r, t)); for (const P of PRESETS){ let r = null; for (let i = 0; i < 40 && r == null; i++){ r = soloRiders(P); if (r == null) await nap(500); } loadPreset(P); await nap(900); const L = cur || {}; o[P.id] = {riders:Math.round(r), cost:(L.capitalToday || []).map(Math.round)}; setPreset(P, false); } return o; });
  fs.writeFileSync(path.join(__dirname, "facts.json"), JSON.stringify(out, null, 1) + "\n"); console.log(JSON.stringify(out)); await b.close();
})();
