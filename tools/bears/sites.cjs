/* Works out every proposed site's numbers ahead of time, so the page opens without downloading the census blocks and roads.
     node tools/bears/sites.cjs <kit.js of a local test server, or nothing for the default>
   Run it after changing a site, an assumption or the game-day model in bears/index.html, or any data file (tools/bears/slim.py first).
   If it hasn't been run, the page notices (SIG) and works everything out itself, just slower. */
const fs = require("fs"), path = require("path"), ROOT = path.resolve(__dirname, "../.."), k = require(process.argv[2] ? path.resolve(process.argv[2]) : "/home/claude/work/kit.js"), out = ROOT + "/bears/data/sites.json";
(async () => {
  const b = await k.launch(), c = await b.newContext({viewport: {width: 900, height: 700}}); await k.route(c); const g = await c.newPage();
  await g.route("**/bears/data/sites.json", r => r.fulfill({status: 404, body: ""}));   // never start from the old answers
  await g.goto((k.BASE || "http://localhost:8765") + "/bears/"); await g.waitForFunction(() => document.body.classList.contains("ready"), null, {timeout: 120000});
  const d = await g.evaluate(() => { const B = window.__bears, r = {sig: B.SIG(), sites: {}}, n = (k, v) => typeof v === "number" && !Number.isInteger(v) ? +v.toFixed(6) : v;
    for (const s of B.SITES){ const K = B.sim(B.M[s.id]); r.sites[s.id] = JSON.parse(JSON.stringify({...B.M[s.id], day: {jam: K.jam, worst: K.worst, drive: K.drive}}, n)); } return r; });
  d.files = Object.fromEntries(["blocks.gz", "roads.gz", "net.json", "places.json", "land.json"].map(f => [f, fs.statSync(ROOT + "/bears/data/" + f).size]));
  fs.writeFileSync(out, JSON.stringify(d)); console.log("bears/data/sites.json", fs.statSync(out).size, "bytes,", Object.keys(d.sites).length, "sites, sig", d.sig); await b.close();
})();
