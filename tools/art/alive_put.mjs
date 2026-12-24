// After tools/art/alive.py: node tools/art/alive_put.mjs <rendered dir> [path to playwright]
// Copies the sheets to shape/alive/, writes their names into shape/alive.js, and saves each picture's opening frame as the plain
// image in shape/art/ (what shows before the script runs, in print, and with motion turned off).
import fs from "fs"; import path from "path"; import {createRequire} from "module";
const src = process.argv[2], R = path.resolve(path.dirname(new URL(import.meta.url).pathname), "../.."), {chromium} = createRequire(import.meta.url)(process.argv[3] || "playwright");
const walk = d => fs.readdirSync(d, {withFileTypes: true}).flatMap(e => e.isDirectory() ? walk(d + "/" + e.name) : [d + "/" + e.name]);
for (const f of walk(src)) { const to = R + "/shape/alive/" + f.slice(src.length + 1); fs.mkdirSync(path.dirname(to), {recursive: true}); fs.copyFileSync(f, to); }
const names = walk(R + "/shape/alive").filter(f => f.endsWith(".json")).map(f => f.slice((R + "/shape/alive/").length, -5)).sort(), P = R + "/shape/alive.js";
const js = fs.readFileSync(P, "utf8").replace(/const HAS = "[^"]*"/, `const HAS = "${names.join(" ")}"`); fs.writeFileSync(P, js);
const b = await chromium.launch(), p = await b.newPage(), all = new Set(names);
await p.route("http://x/**", r => { const u = new URL(r.request().url()).pathname; if (u === "/") return r.fulfill({contentType: "text/html", body: "<body></body>"}); const f = R + u; return fs.existsSync(f) ? r.fulfill({body: fs.readFileSync(f), contentType: u.endsWith("json") ? "application/json" : u.endsWith("js") ? "text/javascript" : "image/webp"}) : r.fulfill({status: 404, body: ""}); });
await p.goto("http://x/"); await p.addScriptTag({url: "/shape/alive.js"});
for (const k of names){
  const o = await p.evaluate(async k => { document.body.innerHTML = ""; const i = new Image(); i.src = "/shape/art/" + k + ".webp"; document.body.appendChild(i); for (let t = 0; t < 200 && !document.querySelector("canvas"); t++) await new Promise(r => setTimeout(r, 30));
    const L = document.querySelector("canvas")._L; scAlive.live.clear(); const c = document.createElement("canvas"); c.width = L.d.w; c.height = L.d.h; scAlive.frame({...L, x: c.getContext("2d"), k: 1, t0: 0}, 0); return [c.width, c.height, c.toDataURL("image/webp", .9)]; }, k);
  fs.mkdirSync(path.dirname(R + "/shape/art/" + k), {recursive: true}); fs.writeFileSync(R + "/shape/art/" + k + ".webp", Buffer.from(o[2].split(",")[1], "base64")); console.log(k, o[0], o[1]);
}
await b.close();
