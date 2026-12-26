// Works out every rail, bus and joined-Metra proposal with the page's own trip model and saves the results to transit/data/solo.json, so visitors
// don't wait for them. Run after network.py, tripmodel.py, presets.py or through.py change: serve the repo, then
//   node tools/transit/solo.cjs <kit.js: exports launch(), route(context) and BASE> .  The page ignores the file when the network or model has changed.
const fs = require("fs"), path = require("path"), K = require(path.resolve(process.argv[2]));
(async () => {
  const b = await K.launch(), c = await b.newContext({viewport:{width:1200, height:800}}); await K.route(c); await c.route(/solo\.json/, r => r.fulfill({status:404, body:""})); const p = await c.newPage(); await p.goto(K.BASE + "/transit/");
  await p.waitForFunction(() => { try { return NW && TRIPM && PRESETS.length && ROADS; } catch (e) { return false; } }, {timeout:120000});
  const out = await p.evaluate(async () => { const r = {}, log = [];
    for (const P of PRESETS){ if (P.metra) continue; const L = presetToLine(P); lines = [L]; evaluate(); const k = lineKey(L); let t = 0; while (!(TRIPS.get(k) && !TRIPS.get(k).pending)){ await new Promise(q => setTimeout(q, 200)); if (++t > 1500) throw new Error(P.id); }
      const q = TRIPS.get(k); r[keyHash(k)] = [q.new, q.gross, q.carMi, q.zones].map(v => +(+v).toFixed(2)); log.push(P.id + " " + Math.round(q.new) + " new, " + Math.round(q.gross) + " in all"); }
    return {j:{sig:readySig(), r}, log}; });
  fs.writeFileSync(path.join(__dirname, "..", "..", "transit", "data", "solo.json"), JSON.stringify(out.j)); console.log(out.log.join("\n")); await b.close();
})();
