/* Build your block (Kyle, Dec. 23, 2026): a real Chicago block as a clay model. Pick a building, see which lots today's zoning allows it on, drop it in.
   Lots come from the lot tool's tiles (lot/data/t, tools/prep_lots.py), streets from b/streets.wasm (tools/prep_streets.py), buildings from tools/art/blockkit.py.
   Lot shapes aren't in the city's data as points, so each is drawn from the Assessor's land area and point: depth = twice the distance from the point to the
   front property line, width = area / depth (assumption). Zoning rules are the lot tool's: lot area per home, floor area, height, and shops-below rules. */
import * as THREE from "three";
const $ = id => document.getElementById(id), tx = t => window.scTr ? window.scTr(t) : t, FT = 0.3048, SF = 10.7639;
const still = matchMedia("(prefers-reduced-motion:reduce)").matches;

/* ---- zoning rules (same table as lot/index.html) ---- */
const RES = {"RS-1":{mla:6250, far:.5, h:30}, "RS-2":{mla:5000, far:.65, h:30}, "RS-3":{mla:2500, far:.9, h:30}, "RT-3.5":{mla:1250, far:1.05, h:35}, "RT-4":{mla:1000, far:1.2, h:38}, "RT-4A":{mla:1000, far:1.2, h:38},
  "RM-4.5":{mla:700, far:1.7, h:45}, "RM-5":{mla:400, far:2, h:47}, "RM-5.5":{mla:400, far:2.5, h:47}, "RM-6":{mla:300, far:4.4, h:0}, "RM-6.5":{mla:300, far:6.6, h:0}};
const SUF = {"1":{mla:2500, far:1.2, h:38}, "1.5":{mla:1350, far:1.5, h:38}, "2":{mla:1000, far:2.2, h:50}, "3":{mla:400, far:3, h:65}, "5":{mla:200, far:5, h:70}};
const NAME = {"RS-1":"Houses on big lots", "RS-2":"Houses", "RS-3":"Houses, and two-flats on some blocks", "RT-3.5":"Houses and two-flats", "RT-4":"Two-flats and three-flats", "RT-4A":"Two-flats and three-flats", "RM-4.5":"Small apartment buildings",
  "RM-5":"Apartment buildings", "RM-5.5":"Larger apartment buildings", "RM-6":"Mid-rise apartments", "RM-6.5":"High-rise apartments"};
function zoneOf(raw){
  const z = (raw || "").toUpperCase().replace(/^RM-?(\d)-?(\.5)?$/, "RM-$1$2").trim();
  if (RES[z]) return {z, R:true, ...RES[z], name:NAME[z]};
  let m = z.match(/^(B[123]|C[123])-(1\.5|1|2|3|5)$/);
  if (m) return {z, B:true, ...SUF[m[2]], up:m[1] !== "B2", none:m[1] === "C3", name:m[1] === "C3" ? "Shops and offices, no homes" : m[1] === "B2" ? "Shops and homes" : "Shops with homes upstairs"};
  m = z.match(/^D([XRCS])-(\d+)$/);
  if (m) return {z, D:true, mla:900 / +m[2], far:+m[2], h:0, none:m[1] === "S", name:"Downtown"};
  if (/^PD/.test(z)) return {z, pd:true, name:"Its own set of rules"};
  return {z:z || "Unknown", none:true, name:/^POS/.test(z) ? "Park" : /^(M|PMD)/.test(z) ? "Industry, no homes" : "No homes"};
}
/* ---- the buildings: w = lot width needed (m), gsf = floor area, ht = height (ft) ---- */
const KIT = [
  {id:"bungalow", t:"Bungalow", n:1, w:7, gsf:6.4 * 11 * 1.5 * SF, ht:24},
  {id:"flats2", t:"Two-flat", n:2, w:7, gsf:6.4 * 14 * 2 * SF, ht:25},
  {id:"flats3", t:"Three-flat", n:3, w:7, gsf:6.4 * 14 * 3 * SF, ht:35},
  {id:"coach", t:"Coach house", n:1, w:6.8, gsf:700, ht:22, back:true},
  {id:"sixflat", t:"Six-flat", n:6, w:13.6, gsf:13 * 13 * 3 * SF, ht:35},
  {id:"midrise", t:"Shops + 10 homes", n:10, w:18.4, gsf:18 * 13 * 5 * SF, ht:55, shop:true},
  {id:"tower", t:"Tower", n:28, w:18.4, gsf:(18 * 14 * 2 + 14 * 12 * 16) * SF, ht:185, shop:true},
  {id:"garden", t:"Garden", n:0, w:6.5, gsf:0, ht:0, park:true}];
const kitOf = id => KIT.find(k => k.id === id);
const fmt = n => Math.round(n).toLocaleString("en-US");
function check(ls, k){                      // -> {v:"ok"|"no"|"maybe", why}
  if (k.park) return {v:"ok", why:"Green space is always allowed."};
  const I = ZONE ? zoneOf(ZONE) : ls.map(l => l.zone).sort((a, b) => (a.far || 0) - (b.far || 0))[0], area = ls.reduce((t, l) => t + l.area, 0), hs = n => n === 1 ? "1 home" : n + " homes";
  if (I.pd) return {v:"maybe", why:"This lot has its own ordinance. We can't check it."};
  if (I.none) return {v:"no", why:`${I.z} doesn't allow homes.`};
  if (k.back){ if (!ls[0].homes && !ls[0].put) return {v:"no", why:"A coach house needs a home in front."};
    return /^RS/.test(I.z) ? {v:"maybe", why:`${I.z} allows it only where the alderperson opted in.`} : I.D ? {v:"maybe", why:"Downtown lots rarely have room."} : {v:"ok", why:"Allowed since April 2026."}; }
  if (k.shop && I.R) return {v:"no", why:`${I.z} doesn't allow shops.`};
  const max = Math.max(I.R ? 1 : 0, Math.floor(area / I.mla));
  if (/^RS-[12]/.test(I.z) && k.n > 1) return {v:"no", why:`${I.z} allows only houses.`};
  if (k.n > max) return I.z === "RS-3" && k.n === 2 ? {v:"maybe", why:"RS-3 allows 1 home here, or 2 where most of the block already has two-flats."} : {v:"no", why:`${I.z} allows ${hs(max)} on this lot.`};
  if (I.h && k.ht > I.h) return {v:"no", why:`${I.z} stops at ${I.h} feet. This is ${k.ht}.`};
  if (k.gsf > I.far * area * 1.02) return {v:"no", why:`Too much floor space for ${I.z} on this lot.`};
  if (I.B && I.up && !k.shop) return {v:"maybe", why:`${I.z} wants shops on the ground floor.`};
  return {v:"ok", why:`${I.z} allows up to ${hs(max)} here.`};
}

/* ---- data ---- */
const KY = 111320, S = {lots:[], builds:[], put:[], lon:0, lat:0}; let ZONE = "", ARM = null;
const tiles = new Map(), tile = (ix, iy) => { const k = ix + "_" + iy; if (!tiles.has(k)) tiles.set(k, fetch("/lot/data/t/" + k + ".json").then(r => r.ok ? r.json() : null).catch(() => null)); return tiles.get(k); };
let STREETS = null;
async function streets(){
  if (STREETS) return STREETS; const b = await (await fetch("/b/streets.wasm")).arrayBuffer(), dv = new DataView(b), n = dv.getUint32(0, true), nv = dv.getUint32(4, true), lon0 = dv.getFloat64(8, true), lat0 = dv.getFloat64(16, true);
  const cls = new Uint8Array(b, 24, n); let o = 24 + n; o += (4 - o % 4) % 4; const st = new Uint32Array(b.slice(o, o + 4 * (n + 1))); o += 4 * (n + 1); const xy = new Int16Array(b.slice(o, o + 4 * nv));
  return STREETS = {n, cls, st, xy, lon0, lat0};
}
const HX = 68, HY = 54;                    // half size of the model, meters
async function build(lon, lat, addr){
  const kx = KY * Math.cos(lat * Math.PI / 180), W = await streets(), segs = [];
  const sx = (W.lon0 - lon) * 111319.49 * Math.cos(W.lat0 * Math.PI / 180), sy = (W.lat0 - lat) * 111319.49;
  for (let i = 0; i < W.n; i++){ if (W.cls[i] === 1) continue; for (let j = W.st[i]; j < W.st[i + 1] - 1; j++){ const a = [sx + W.xy[2 * j] * 2, sy + W.xy[2 * j + 1] * 2], b = [sx + W.xy[2 * j + 2] * 2, sy + W.xy[2 * j + 3] * 2];
    if (Math.max(a[0], b[0]) < -190 || Math.min(a[0], b[0]) > 190 || Math.max(a[1], b[1]) < -190 || Math.min(a[1], b[1]) > 190) continue; const L = Math.hypot(b[0] - a[0], b[1] - a[1]); if (L > .5) segs.push({a, b, L, u:[(b[0] - a[0]) / L, (b[1] - a[1]) / L], c:W.cls[i]}); } }
  const near = (p, ns) => { let best = null; for (const s of segs){ if (ns !== null && (Math.abs(s.u[1]) > Math.abs(s.u[0])) !== ns) continue; const t = Math.max(0, Math.min(s.L, (p[0] - s.a[0]) * s.u[0] + (p[1] - s.a[1]) * s.u[1])), q = [s.a[0] + s.u[0] * t, s.a[1] + s.u[1] * t], d = Math.hypot(p[0] - q[0], p[1] - q[1]); if (d < 90 && (!best || d < best.d)) best = {s, d, q}; } return best; };
  const front = near([0, 0], addr ? /^\d+\s+[NS]\b/i.test(addr) : null) || near([0, 0], null); if (!front) throw new Error("no street");
  let th = Math.atan2(front.s.u[1], front.s.u[0]); if (th > Math.PI / 2) th -= Math.PI; if (th <= -Math.PI / 2) th += Math.PI;
  { const nx = -front.q[0], ny = -front.q[1]; if (-Math.sin(th) * nx + Math.cos(th) * ny < 0) th += Math.PI; }       // the picked lot's street runs along the near edge
  const c = Math.cos(-th), s = Math.sin(-th), rot = p => [p[0] * c - p[1] * s, p[0] * s + p[1] * c];
  const [ix, iy] = [Math.floor((lon + 88) * 100), Math.floor((lat - 41) * 100)], T = [];
  for (let dx = -1; dx <= 1; dx++) for (let dy = -1; dy <= 1; dy++){ const x0 = (ix + dx) / 100 - 88, y0 = (iy + dy) / 100 + 41; if (lon - x0 - .01 > .0016 || x0 - lon > .0016 || lat - y0 - .01 > .0012 || y0 - lat > .0012) continue; T.push(tile(ix + dx, iy + dy).then(t => t && {t, x0, y0})); }
  const lots = [], builds = [];
  for (const R of (await Promise.all(T)).filter(Boolean)){
    const {t, x0, y0} = R, loc = (x, y) => [(x0 + x / 1e6 - lon) * kx, (y0 + y / 1e6 - lat) * KY], by = new Map();
    t.p.forEach((p, i) => { const q = loc(p[1], p[2]); if (Math.hypot(q[0], q[1]) > 110) return; const k = p[8] >= 0 ? "b" + p[8] : "p" + i; if (!by.has(k)) by.set(k, []); by.get(k).push([p, q]); });
    for (const [k, ps] of by){
      const pt = [0, 1].map(i => ps.reduce((a, x) => a + x[1][i], 0) / ps.length), P = ps[0][0], ad = (ps.find(x => x[0][12]) || ps[0])[0][12] || "", B = k[0] === "b" ? t.b[P[8]] : null;
      const f = near(pt, ad ? /^\d+\s+[NS]\b/.test(ad) : null) || near(pt, null); if (!f) continue;
      let area = ps.reduce((a, x) => a + (x[0][4] || 0), 0); const guess = !area; if (guess) area = B ? Math.max(3125, 2 * B[0]) : 3125;
      const half = f.s.c === 2 ? 13 : 10, nrm = [(pt[0] - f.q[0]) / f.d, (pt[1] - f.q[1]) / f.d]; let D = 2 * (f.d - half); if (!(D > 17 && D < 62)) D = 38; const Wd = Math.max(5.5, Math.min(75, area / SF / D));
      const u = rot([f.s.u[0], f.s.u[1]]), n = rot(nrm), q = rot(pt), cls = String(P[3]), units = /^[239]/.test(cls) ? ps.reduce((a, x) => a + (x[0][11] || (x[0][5] > 0 ? x[0][5] : 0)), 0) : 0;   // unit counts on commercial classes can be storage or offices
      const homes = units || (/^(2(0[2-9]|10|34|78|95))/.test(cls) ? 1 : cls === "211" ? 2 : B && /^2|^3/.test(cls) ? B[2] || 0 : 0);
      const L = {pt:q, u, n, D, W:Wd, area, guess, homes, addr:ad, zone:zoneOf(P[9] >= 0 ? t.zn[P[9]] : ""), b:null, cls, year:P[6]};
      if (B){ const r = []; for (let i = 0; i < B[4].length; i += 2) r.push(rot(loc(B[4][i], B[4][i + 1]))); if (r.length > 3 && Math.hypot(r[0][0] - r[r.length - 1][0], r[0][1] - r[r.length - 1][1]) < .3) r.pop(); L.b = {ring:r, st:Math.max(1, B[1] || 1), cls, year:P[6], homes}; }
      lots.push(L);
    }
  }
  // the picked lot's street runs through the middle, so both sides show
  const oy = -front.d + 2; for (const l of lots){ l.pt[1] -= oy; if (l.b) l.b.ring.forEach(p => p[1] -= oy); }
  const inside = (p, m) => Math.abs(p[0]) < HX - m && Math.abs(p[1]) < HY - m;
  for (const l of lots) if (l.b){ if (l.b.ring.every(p => inside(p, .3))) builds.push(l.b); else l.cut = true; }
  const corner = (l, a, b) => [l.pt[0] + l.u[0] * a * l.W / 2 + l.n[0] * b * l.D / 2, l.pt[1] + l.u[1] * a * l.W / 2 + l.n[1] * b * l.D / 2]; for (const l of lots) if (![[1, 1], [1, -1], [-1, 1], [-1, -1]].every(([a, b]) => inside(corner(l, a, b), -1.5))) l.cut = true;
  S.edge = lots.filter(l => l.cut); S.edge.forEach(l => { if (l.b) l.b.ring = clipRing(l.b.ring); });
  S.lots = lots.filter(l => inside(l.pt, 2) && !l.cut).sort((a, b) => a.pt[1] - b.pt[1] || a.pt[0] - b.pt[0]); S.lots.forEach((l, i) => l.i = i); S.builds = builds;
  S.segs = segs.map(g => { const a = rot(g.a), b = rot(g.b); return {a:[a[0], a[1] - oy], b:[b[0], b[1] - oy], c:g.c}; }); S.lon = lon; S.lat = lat; S.put = [];
  const m = (addr || "").match(/^(\d+)\s+(.+)$/) || ((S.lots.slice().sort((a, b) => Math.hypot(a.pt[0], a.pt[1] + oy) - Math.hypot(b.pt[0], b.pt[1] + oy)).find(l => l.addr) || {}).addr || "").match(/^(\d+)\s+(.+)$/);
  S.name = m ? `${Math.floor(+m[1] / 100) * 100} block of ${m[2].toLowerCase().replace(/\b[a-z]/g, x => x.toUpperCase()).replace(/\b(\d+)(St|Nd|Rd|Th)\b/g, (a, b, d) => b + d.toLowerCase()).replace(/Kingjr/i, "King Jr").replace(/ (Ave|St|Blvd|Rd|Pl|Dr|Ct|Pkwy|Ter|Ln)$/, "")}` : "This block";
  S.before = S.lots.reduce((t, l) => t + l.homes, 0);
}

function clipRing(r){                     // cut an outline at the edge of the model
  for (const [ax, sg, lim] of [[0, 1, HX - .2], [0, -1, HX - .2], [1, 1, HY - .2], [1, -1, HY - .2]]){ const o = []; for (let i = 0; i < r.length; i++){ const a = r[i], b = r[(i + 1) % r.length], ia = a[ax] * sg <= lim, ib = b[ax] * sg <= lim, x = () => { const t = (lim * sg - a[ax]) / (b[ax] - a[ax]); return [a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t]; }; if (ia) o.push(a); if (ia !== ib) o.push(x()); } r = o; if (r.length < 3) return []; }
  return r;
}

/* ---- the scene ---- */
const canvas = $("c"), R3 = new THREE.WebGLRenderer({canvas, antialias:true, alpha:true, preserveDrawingBuffer:false}); R3.setPixelRatio(Math.min(2, devicePixelRatio || 1)); R3.shadowMap.enabled = true; R3.shadowMap.type = THREE.PCFSoftShadowMap; R3.localClippingEnabled = true; R3.toneMapping = THREE.NoToneMapping;
const scene = new THREE.Scene(), cam = new THREE.OrthographicCamera(-1, 1, 1, -1, -500, 900); cam.up.set(0, 0, 1);
scene.add(new THREE.HemisphereLight("#f7fafc", "#e6dccb", 2.35)); const sun = new THREE.DirectionalLight("#fff0dc", 2.7); sun.position.set(-118, -30, 96); sun.castShadow = true; sun.shadow.mapSize.set(2048, 2048); Object.assign(sun.shadow.camera, {left:-105, right:105, top:105, bottom:-105, near:1, far:360}); sun.shadow.bias = -.0006; sun.shadow.normalBias = .35; scene.add(sun);
const M = (col, o) => new THREE.MeshStandardMaterial({color:col, roughness:.92, metalness:0, ...o});
const world = new THREE.Group(), overlay = new THREE.Group(), placed = new THREE.Group(); scene.add(world, overlay, placed);
const PL = [new THREE.Plane(new THREE.Vector3(1, 0, 0), HX), new THREE.Plane(new THREE.Vector3(-1, 0, 0), HX), new THREE.Plane(new THREE.Vector3(0, 1, 0), HY), new THREE.Plane(new THREE.Vector3(0, -1, 0), HY)];
const MODELS = {};
async function models(){ const {GLTFLoader} = await import("https://unpkg.com/three@0.169.0/examples/jsm/loaders/GLTFLoader.js"), G = new GLTFLoader();
  await Promise.all([...KIT.map(k => k.id), "tree", "car"].map(async id => { const g = (await G.loadAsync("/block/kit/" + id + ".glb")).scene; g.traverse(o => { if (o.isMesh){ o.castShadow = o.receiveShadow = true; o.material.side = THREE.DoubleSide; if (o.material.metalness > .4) o.material.metalness = .2; } }); MODELS[id] = g; })); }
const rnd = s => { let x = Math.sin(s * 127.1) * 43758.5453; return x - Math.floor(x); };
function shape(ring){ const s = new THREE.Shape(); ring.forEach((p, i) => i ? s.lineTo(p[0], p[1]) : s.moveTo(p[0], p[1])); return s; }
const area2 = r => r.reduce((t, p, i) => { const q = r[(i + 1) % r.length]; return t + p[0] * q[1] - q[0] * p[1]; }, 0) / 2;
function obb(r){ let best = null; for (let i = 0; i < r.length; i++){ const a = r[i], b = r[(i + 1) % r.length], L = Math.hypot(b[0] - a[0], b[1] - a[1]); if (L < 1) continue; const u = [(b[0] - a[0]) / L, (b[1] - a[1]) / L]; let x0 = 1e9, x1 = -1e9, y0 = 1e9, y1 = -1e9; for (const p of r){ const x = p[0] * u[0] + p[1] * u[1], y = -p[0] * u[1] + p[1] * u[0]; x0 = Math.min(x0, x); x1 = Math.max(x1, x); y0 = Math.min(y0, y); y1 = Math.max(y1, y); } const A = (x1 - x0) * (y1 - y0); if (!best || A < best.A) best = {A, u, w:x1 - x0, d:y1 - y0, c:[(x0 + x1) / 2 * u[0] - (y0 + y1) / 2 * u[1], (x0 + x1) / 2 * u[1] + (y0 + y1) / 2 * u[0]]}; } return best; }
const BRICK = ["#b0654a", "#c08a63", "#9c5a44", "#d6cbb4", "#c2a079", "#a87355"], FRAME = ["#9db3c0", "#e6e0d3", "#b4bfa6", "#d9c7a8", "#c9b8b0"], SHOP = ["#cdbfa9", "#b98a68", "#d8d3c8"];
function instanced(parts, xf){ for (const [geo, mat] of parts){ const im = new THREE.InstancedMesh(geo, mat, xf.length); xf.forEach((m, i) => im.setMatrixAt(i, m)); im.castShadow = im.receiveShadow = true; world.add(im); } }
function partsOf(g){ const out = []; g.updateMatrixWorld(true); g.traverse(o => { if (o.isMesh) out.push([o.geometry.clone().applyMatrix4(o.matrixWorld), o.material]); }); return out; }
function clear(g){ while (g.children.length){ const o = g.children.pop(); o.traverse && o.traverse(x => { if (x.geometry && !x.userData.keep) x.geometry.dispose(); }); } }
function strip(a, b, w, z, mat){ const L = Math.hypot(b[0] - a[0], b[1] - a[1]), m = new THREE.Mesh(new THREE.PlaneGeometry(L + (w > 13 ? 0 : 0), w), mat); m.position.set((a[0] + b[0]) / 2, (a[1] + b[1]) / 2, z); m.rotation.z = Math.atan2(b[1] - a[1], b[0] - a[0]); m.receiveShadow = true; world.add(m); }
function lotMesh(l, mat, z, inset = .25){ const m = new THREE.Mesh(new THREE.PlaneGeometry(Math.max(1, l.W - inset * 2), Math.max(1, l.D - inset * 2)), mat); m.position.set(l.pt[0], l.pt[1], z); m.rotation.z = Math.atan2(l.u[1], l.u[0]); m.receiveShadow = true; return m; }
function drawWorld(){
  clear(world); clear(overlay); clear(placed); S.put = []; const cl = {clippingPlanes:PL};
  const base = new THREE.Mesh(new THREE.BoxGeometry(HX * 2, HY * 2, 5), [M("#cfc4ae"), M("#cfc4ae"), M("#cfc4ae"), M("#cfc4ae"), M("#ddd5c5"), M("#cfc4ae")]); base.position.z = -2.5; base.receiveShadow = true; world.add(base);
  const walk = M("#ebe7de", cl), road = M("#b9bfc1", cl), dash = M("#f6f2e4", cl), lawn = M("#b7cf9f", cl), lawn2 = M("#adc795", cl), pave = M("#d8d2c6", cl);
  const cross = p => S.segs.some(s => { const L = Math.hypot(s.b[0] - s.a[0], s.b[1] - s.a[1]), u = [(s.b[0] - s.a[0]) / L, (s.b[1] - s.a[1]) / L], t = Math.max(0, Math.min(L, (p[0] - s.a[0]) * u[0] + (p[1] - s.a[1]) * u[1])); return Math.hypot(p[0] - s.a[0] - u[0] * t, p[1] - s.a[1] - u[1] * t) < (s.c === 2 ? 9 : 6.4); });
  const trees = [], cars = [], dashes = [], m4 = new THREE.Matrix4(), q = new THREE.Quaternion(), e = new THREE.Euler(), v = (x, y, z) => new THREE.Vector3(x, y, z), T = (x, y, z, r, sc = 1) => new THREE.Matrix4().compose(v(x, y, z), new THREE.Quaternion().setFromEuler(new THREE.Euler(0, 0, r)), v(sc, sc, sc));
  let n = 0;
  for (const s of S.segs){ const wide = s.c === 2 ? 9 : 5.4; strip(s.a, s.b, (s.c === 2 ? 13 : 10) * 2, .07, walk); strip(s.a, s.b, wide * 2, .08, road);
    const j = new THREE.Mesh(new THREE.CircleGeometry(wide, 20), road); j.position.set(s.b[0], s.b[1], .08); j.receiveShadow = true; world.add(j);
    const L = Math.hypot(s.b[0] - s.a[0], s.b[1] - s.a[1]), u = [(s.b[0] - s.a[0]) / L, (s.b[1] - s.a[1]) / L], r = Math.atan2(u[1], u[0]), at = (t, o) => [s.a[0] + u[0] * t - u[1] * o, s.a[1] + u[1] * t + u[0] * o], ok = p => Math.abs(p[0]) < HX - 2.6 && Math.abs(p[1]) < HY - 2.6 && !cross(p);
    for (let t = 5; t < L; t += 9.5) for (const sd of [-1, 1]){ const p = at(t + 3 * rnd(++n), sd * (wide + 1.6)); if (ok(p) && rnd(n + .5) > .2) trees.push(T(p[0], p[1], .05, rnd(n) * 6, .75 + .4 * rnd(n + .2))); }
    for (let t = 4; t < L; t += 6.4) for (const sd of [-1, 1]){ const p = at(t, sd * (wide - 1.3)); n++; if (Math.abs(p[0]) < HX - 3 && Math.abs(p[1]) < HY - 3 && rnd(n) > .45 && !S.segs.some(o => o !== s && (() => { const l2 = Math.hypot(o.b[0] - o.a[0], o.b[1] - o.a[1]), w = [(o.b[0] - o.a[0]) / l2, (o.b[1] - o.a[1]) / l2]; if (Math.abs(w[0] * u[0] + w[1] * u[1]) > .9) return false; const k = Math.max(0, Math.min(l2, (p[0] - o.a[0]) * w[0] + (p[1] - o.a[1]) * w[1])); return Math.hypot(p[0] - o.a[0] - w[0] * k, p[1] - o.a[1] - w[1] * k) < 14; })())) cars.push([T(p[0], p[1], .1, r + (sd > 0 ? Math.PI : 0)), n]); }
    for (let t = 2; t < L; t += 6){ const p = at(t, 0); if (Math.abs(p[0]) < HX - 2 && Math.abs(p[1]) < HY - 2) dashes.push(T(p[0], p[1], .1, r)); } }
  S.lots.concat(S.edge).forEach((l, i) => { const m = lotMesh(l, l.homes || !l.b ? (i % 2 ? lawn : lawn2) : pave, .036 + (i % 40) * .0007); world.add(m); l.yard = m; });
  if (dashes.length) instanced([[new THREE.BoxGeometry(2.4, .16, .02), dash]], dashes);
  instanced(partsOf(MODELS.tree), trees);
  { const P = partsOf(MODELS.car), cols = ["#e9ecef", "#2b5da0", "#5b6168", "#b8bfc6", "#a23b3b", "#3f6b57"]; cols.forEach((c, k) => { const xf = cars.filter(x => x[1] % cols.length === k).map(x => x[0]); if (xf.length) instanced(P.map(([g, m], i) => [g, m.color.getHexString() === P[0][1].color.getHexString() || i === 0 ? M(c, {roughness:.5}) : m]), xf); }); }
  // today's buildings: real outlines and heights
  const win = new THREE.BoxGeometry(1, .08, 1), wm = M("#46586b", {roughness:.35}), fm = M("#f3efe6");
  S.lots.concat(S.edge).forEach((l, li) => { const b = l.b; if (!b || b.ring.length < 3 || Math.abs(area2(b.ring)) < 6) return; const g = new THREE.Group(), house = /^2(0[2-9]|10|34|78|95)/.test(b.cls), shop = !/^2/.test(b.cls) && !/^3/.test(b.cls), old = b.year && b.year < 1905, big = b.st > 6, col = shop ? SHOP[li % 3] : house && (old || rnd(li) > .6) ? FRAME[li % 5] : BRICK[Math.floor(rnd(li + .3) * 6)];
    const FH = shop ? 3.7 : 3.05, h = .8 + b.st * FH, ring = area2(b.ring) < 0 ? b.ring.slice().reverse() : b.ring, wall = M(big ? "#b9c4cd" : col);
    const body = new THREE.Mesh(new THREE.ExtrudeGeometry(shape(ring), {depth:h, bevelEnabled:false}), wall); body.castShadow = body.receiveShadow = true; g.add(body);
    const o = obb(ring), fill = Math.abs(area2(ring)) / o.A;
    if (house && !l.cut && b.st <= 3 && fill > .7){ const w = o.w + .8, d = o.d + .8, long = w > d, rh = Math.min(3, Math.min(w, d) * .36), rl = Math.max(.1, Math.abs(w - d)) / 2, H = [[-w / 2, -d / 2, 0], [w / 2, -d / 2, 0], [w / 2, d / 2, 0], [-w / 2, d / 2, 0], long ? [-rl, 0, rh] : [0, -rl, rh], long ? [rl, 0, rh] : [0, rl, rh]], F = long ? [[0, 1, 5], [0, 5, 4], [1, 2, 5], [2, 3, 4], [2, 4, 5], [3, 0, 4]] : [[0, 1, 4], [1, 2, 5], [1, 5, 4], [2, 3, 5], [3, 0, 4], [3, 4, 5]], pos = []; F.forEach(f => f.forEach(i => pos.push(...H[i])));
      const bg = new THREE.BufferGeometry(); bg.setAttribute("position", new THREE.Float32BufferAttribute(pos, 3)); bg.computeVertexNormals(); const roof = new THREE.Mesh(bg, M(["#857f78", "#957a69", "#747b84"][li % 3], {side:THREE.DoubleSide})); roof.position.set(o.c[0], o.c[1], h); roof.rotation.z = Math.atan2(o.u[1], o.u[0]); roof.castShadow = true; g.add(roof); }
    else { const top = new THREE.Mesh(new THREE.ExtrudeGeometry(shape(ring), {depth:.45, bevelEnabled:true, bevelSize:.16, bevelThickness:.02, bevelSegments:1}), fm); top.position.z = h; top.castShadow = true; g.add(top); const deck = new THREE.Mesh(new THREE.ShapeGeometry(shape(ring)), M("#b3afa8")); deck.position.z = h + .5; deck.receiveShadow = true; g.add(deck); if (!big) deck.scale.set(1, 1, 1); }
    const W = [], Fm = []; for (let i = 0; i < ring.length; i++){ const a = ring[i], c = ring[(i + 1) % ring.length], L = Math.hypot(c[0] - a[0], c[1] - a[1]); if (L < 2.2) continue; const r = Math.atan2(c[1] - a[1], c[0] - a[0]), k = Math.min(24, Math.max(1, Math.floor(L / 2.7))), nx = Math.sin(r), ny = -Math.cos(r);
      const mid = [(a[0] + c[0]) / 2 + nx * 1.2, (a[1] + c[1]) / 2 + ny * 1.2]; if (S.lots.some(o2 => o2 !== l && o2.b && Math.abs(o2.pt[0] - l.pt[0]) < 40 && pin(mid, o2.b.ring))) continue;
      for (let f = 0; f < Math.min(30, b.st); f++) for (let j = 0; j < k; j++){ const t = (j + .5) / k, x = a[0] + (c[0] - a[0]) * t, y = a[1] + (c[1] - a[1]) * t, sg = shop && f === 0, ww = sg ? 1.9 : .95, hh = sg ? 2.2 : 1.55, z = .8 + f * FH + (sg ? 1.5 : 1.75), qq = new THREE.Quaternion().setFromEuler(new THREE.Euler(0, 0, r));
        W.push(new THREE.Matrix4().compose(v(x + nx * .05, y + ny * .05, z), qq, v(ww, 1, hh))); Fm.push(new THREE.Matrix4().compose(v(x + nx * .01, y + ny * .01, z), qq, v(ww + .26, 1, hh + .26))); } }
    for (const [mm, xs] of [[fm, Fm], [wm, W]]) if (xs.length){ const im = new THREE.InstancedMesh(win, mm, xs.length); xs.forEach((m, i) => im.setMatrixAt(i, m)); im.receiveShadow = true; g.add(im); }
    world.add(g); l.mesh = g; });
}
function pin(p, r){ let c = false; for (let i = 0, j = r.length - 1; i < r.length; j = i++) if ((r[i][1] > p[1]) !== (r[j][1] > p[1]) && p[0] < (r[j][0] - r[i][0]) * (p[1] - r[i][1]) / (r[j][1] - r[i][1]) + r[i][0]) c = !c; return c; }

/* ---- which lots a building needs ---- */
const free = l => !l.put || l.put.k.back;
function side(l){ return S.lots.filter(o => o !== l && Math.abs(o.n[0] - l.n[0]) + Math.abs(o.n[1] - l.n[1]) < .3 && Math.abs((o.pt[0] - l.pt[0]) * l.n[0] + (o.pt[1] - l.pt[1]) * l.n[1]) < 9); }
function site(l, k){                       // the lot, plus neighbors on the same side of the street until it's wide enough
  let ls = [l], w = l.W; if (k.back) return ls; const along = o => (o.pt[0] - l.pt[0]) * l.u[0] + (o.pt[1] - l.pt[1]) * l.u[1];
  while (w < k.w - .6){ const lo = Math.min(...ls.map(o => along(o) - o.W / 2)), hi = Math.max(...ls.map(o => along(o) + o.W / 2)); const c = side(l).filter(o => !ls.includes(o) && free(o) && (Math.abs(along(o) + o.W / 2 - lo) < 3 || Math.abs(along(o) - o.W / 2 - hi) < 3)); if (!c.length) return null; c.sort((a, b) => a.homes - b.homes); ls.push(c[0]); w += c[0].W; }
  return ls;
}
function fits(l, k){ if (k.back ? (l.put && l.put.k.w > 8) || l.coach || l.D < 30 : !free(l)) return null; return site(l, k); }

/* ---- drop, undo ---- */
const anims = [];
function tween(ms, fn, done){ if (still || ms <= 0){ fn(1); done && done(); dirty = true; return; } anims.push({t0:performance.now(), ms, fn, done}); }
const bounce = t => { const n = 7.5625, d = 2.75; return t < 1 / d ? n * t * t : t < 2 / d ? n * (t -= 1.5 / d) * t + .75 : t < 2.5 / d ? n * (t -= 2.25 / d) * t + .9375 : n * (t -= 2.625 / d) * t + .984375; };
const STAR = (() => { const s = new THREE.Shape(); for (let i = 0; i < 12; i++){ const a = Math.PI / 2 + i * Math.PI / 6, r = i % 2 ? .577 : 1; i ? s.lineTo(Math.cos(a) * r, Math.sin(a) * r) : s.moveTo(Math.cos(a) * r, Math.sin(a) * r); } return new THREE.ExtrudeGeometry(s, {depth:.3, bevelEnabled:false}); })();
function drop(l, k, quick){
  const ls = fits(l, k); if (!ls) return false; const r = check(ls, k), g = MODELS[k.id].clone(), al = o => (o.pt[0] - l.pt[0]) * l.u[0] + (o.pt[1] - l.pt[1]) * l.u[1], lo = Math.min(...ls.map(o => al(o) - o.W / 2)), hi = Math.max(...ls.map(o => al(o) + o.W / 2)), mid = (lo + hi) / 2;
  let set = 4.2; const fb = ls.find(o => o.b); if (fb){ const f = Math.min(...fb.b.ring.map(p => (p[0] - l.pt[0]) * l.n[0] + (p[1] - l.pt[1]) * l.n[1])) + l.D / 2; set = Math.max(.6, Math.min(8, f)); } if (k.shop) set = Math.min(set, 1.2); if (k.id === "garden") set = 5;
  const back = k.back ? l.D - 4.2 : set, px = l.pt[0] + l.u[0] * mid + l.n[0] * (back - l.D / 2), py = l.pt[1] + l.u[1] * mid + l.n[1] * (back - l.D / 2);
  g.position.set(px, py, .06); g.rotation.z = Math.atan2(l.n[1], l.n[0]) - Math.PI / 2 + (k.back ? 0 : 0); placed.add(g);
  const P = {k, l, ls, r, g, gone:ls.filter(o => o.mesh && o.mesh.visible && !k.back), prev:ls.map(o => o.put)};
  if (r.v === "no"){ const s = new THREE.Mesh(STAR, new THREE.MeshStandardMaterial({color:"#e4002b", roughness:.6})); s.scale.setScalar(1.5); s.rotation.x = Math.PI / 2; const h = new THREE.Box3().setFromObject(g).max.z; const so = k.back ? 0 : 6; s.position.set(px + l.n[0] * so, py + l.n[1] * so, h + 2.6); s.castShadow = true; placed.add(s); P.star = s; }
  if (k.back) l.coach = P; else ls.forEach(o => { if (o.put && o.put.k.back) o.put = null; o.put = P; }); S.put.push(P);
  tween(quick ? 0 : 260, t => P.gone.forEach(o => { o.mesh.scale.z = Math.max(.01, 1 - t); }), () => P.gone.forEach(o => o.mesh.visible = false));
  g.position.z = quick || still ? .06 : 60; tween(quick ? 0 : 620, t => { g.position.z = .06 + 46 * (1 - bounce(t)); if (P.star) P.star.visible = t > .95; }, () => { if (!quick) tag(P); });
  refresh(); return true;
}
function undo(){ const P = S.put.pop(); if (!P) return; placed.remove(P.g); if (P.star) placed.remove(P.star); if (P.k.back) P.l.coach = null; else P.ls.forEach((o, i) => o.put = P.prev[i]); P.gone.forEach(o => { o.mesh.visible = true; tween(260, t => o.mesh.scale.z = Math.max(.01, t)); }); $("tags").innerHTML = ""; TAG = null; refresh(); }
let TAG = null;
function tag(P){ const d = document.createElement("div"), v = P.r.v; d.className = "tag " + v; const b = document.createElement("b"), s = document.createElement("span"); b.textContent = v === "ok" ? "Allowed today" : v === "no" ? "Not allowed today" : "It depends"; s.textContent = P.r.why; d.append(b, s); $("tags").replaceChildren(d); const h = new THREE.Box3().setFromObject(P.g).max.z; TAG = {d, p:new THREE.Vector3(P.g.position.x + P.l.n[0] * 5, P.g.position.y + P.l.n[1] * 5, h + (P.star ? 5 : 2))}; dirty = true; }

/* ---- numbers ---- */
const homesNow = () => { let t = S.before; const seen = new Set(); for (const P of S.put){ if (P.k.back){ if (P.l.coach === P) t += 1; continue; } if (!P.ls.some(o => o.put === P)) continue; t += P.k.n; } for (const l of S.lots) if (l.put) t -= l.homes; return t; };
const GOALS = [["10 more homes, all allowed", () => homesNow() - S.before >= 10 && S.put.every(p => p.r.v === "ok")], ["Add homes, tear down nothing", () => homesNow() > S.before && S.put.every(p => !p.gone.length)], ["Double the block", () => S.before > 0 && homesNow() >= 2 * S.before]];
const done = GOALS.map(() => false);
function refresh(){
  const h = homesNow(), d = h - S.before; $("now").textContent = fmt(h); $("nowL").textContent = d ? `homes, ${d > 0 ? "+" : "−"}${fmt(Math.abs(d))}` : "homes today"; document.querySelector(".score").classList.toggle("up", d > 0);
  $("undo").disabled = !S.put.length; GOALS.forEach((g, i) => { const ok = g[1](); if (ok && !done[i] && window.scBurst) scBurst($("goals").children[i].querySelector("i")); done[i] = ok; $("goals").children[i].classList.toggle("done", ok); });
  { const i = done.indexOf(false); [...$("goals").children].forEach((g, j) => g.classList.toggle("next", j === (i < 0 ? 2 : i))); }
  counts(); paint(); save(); dirty = true;
}
function counts(){ for (const k of KIT){ const el = document.querySelector(`[data-kit=${k.id}] span`); if (!el) continue; const n = S.lots.filter(l => { const s = fits(l, k); return s && check(s, k).v === "ok"; }).length; el.textContent = n ? `${n} ${n === 1 ? "lot" : "lots"}` : "not allowed"; el.className = n ? "" : "z"; } }
const OV = {ok:new THREE.MeshBasicMaterial({color:"#2f9d5f", transparent:true, opacity:.6, clippingPlanes:PL}), no:new THREE.MeshBasicMaterial({color:"#d6304a", transparent:true, opacity:.42, clippingPlanes:PL}), maybe:new THREE.MeshBasicMaterial({color:"#e3a531", transparent:true, opacity:.6, clippingPlanes:PL})};
function paint(){ clear(overlay); said(); if (!ARM) return; for (const l of S.lots){ const s = fits(l, ARM); if (!s) continue; const v = check(s, ARM).v; overlay.add(lotMesh(l, OV[v], .16, .35)); } }
function said(){ const el = $("say"); if (!ARM){ el.textContent = "Pick a building, then tap a lot."; return; } const all = S.lots.map(l => fits(l, ARM)).filter(Boolean), n = all.filter(s => check(s, ARM).v === "ok").length;
  el.innerHTML = ""; const b = document.createElement("b"); b.textContent = `${ARM.t}: `; el.append(b, ARM.park ? "allowed on every lot." : !all.length ? "no lot here is wide enough." : n ? `allowed on ${n} of ${all.length} spots.` : "not allowed here. Try it anyway."); }
function arm(k){ ARM = ARM === k ? null : k; document.querySelectorAll(".kit").forEach(b => b.setAttribute("aria-checked", String(ARM && b.dataset.kit === ARM.id))); canvas.classList.toggle("arm", !!ARM); $("tags").innerHTML = ""; TAG = null; paint(); dirty = true; $("hint").textContent = ""; }

/* ---- camera and pointer ---- */
const V = {az:-.62, el:.62, z:1, x:0, y:0}; let dirty = true;
const box = () => { const w = canvas.clientWidth, h = canvas.clientHeight, ph = w < 860, t = ph ? $("stage").querySelector(".top").offsetHeight + 16 : 0, b = ph ? document.querySelector(".tray").offsetHeight + 40 : document.querySelector(".tray").offsetHeight + 22; return {w, h, t, b}; };
function place(){ const {w, h, t, b} = box(), ca = Math.cos(V.az), sa = Math.sin(V.az), hw = Math.abs(HX * ca) + Math.abs(HY * sa), hh = (Math.abs(HX * sa) + Math.abs(HY * ca)) * Math.sin(V.el) + 8, sc = Math.max(hw * 2 / (w * .97), hh * 2 / Math.max(120, h - t - b)) / V.z;
  cam.left = -w / 2 * sc; cam.right = w / 2 * sc; cam.top = (h / 2 - 0) * sc; cam.bottom = -h / 2 * sc; const off = (b - t) / 2 * sc; cam.top -= off; cam.bottom -= off;
  const dx = Math.sin(V.az) * Math.cos(V.el), dy = -Math.cos(V.az) * Math.cos(V.el), dz = Math.sin(V.el); cam.position.set(V.x + dx * 300, V.y + dy * 300, dz * 300); cam.lookAt(V.x, V.y, 0); cam.updateProjectionMatrix(); V.sc = sc; }
function size(){ const w = canvas.clientWidth, h = canvas.clientHeight; R3.setSize(w, h, false); document.documentElement.style.setProperty("--trayH", document.querySelector(".tray").offsetHeight + "px"); document.documentElement.style.setProperty("--topH", document.querySelector(".top").offsetHeight + "px"); dirty = true; }
new ResizeObserver(size).observe($("stage"));
function frame(now){ if (anims.length){ for (let i = anims.length - 1; i >= 0; i--){ const a = anims[i], t = Math.min(1, (now - a.t0) / a.ms); a.fn(t); if (t >= 1){ anims.splice(i, 1); a.done && a.done(); } } dirty = true; }
  if (dirty){ dirty = false; place(); R3.render(scene, cam); if (TAG){ const p = TAG.p.clone().project(cam), {w, h} = box(); TAG.d.style.left = Math.max(120, Math.min(w - 120, (p.x + 1) / 2 * w)) + "px"; TAG.d.style.top = Math.max(w < 860 || (p.x + 1) / 2 * w < 480 ? document.querySelector(".top").offsetHeight + 104 : 90, (1 - p.y) / 2 * h) + "px"; } } requestAnimationFrame(frame); }
const ray = new THREE.Raycaster(), ground = new THREE.Plane(new THREE.Vector3(0, 0, 1), 0);
function at(e){ const r = canvas.getBoundingClientRect(); ray.setFromCamera(new THREE.Vector2((e.clientX - r.left) / r.width * 2 - 1, 1 - (e.clientY - r.top) / r.height * 2), cam); return ray.ray.intersectPlane(ground, new THREE.Vector3()); }
function lotAt(e, wide){ const hit = ray && (at(e), ray.intersectObjects(world.children.filter(o => o.isGroup && o.visible), true)[0]); if (hit){ const l = S.lots.find(o => o.mesh && (o.mesh === hit.object || o.mesh.children.includes(hit.object))); if (l) return l; }
  const p = at(e); if (!p) return null; let best = null, bd = wide ? 9 : 1.5; for (const l of S.lots){ const x = Math.abs((p.x - l.pt[0]) * l.u[0] + (p.y - l.pt[1]) * l.u[1]) - l.W / 2, y = Math.abs((p.x - l.pt[0]) * l.n[0] + (p.y - l.pt[1]) * l.n[1]) - l.D / 2, d = Math.max(x, y); if (d < bd){ bd = d; best = l; } } return best; }
function tryDrop(l, k){ if (!l) return; if (!drop(l, k)) $("hint").textContent = k.back ? "No room for a coach house there." : l.put ? "That lot is taken. Undo to clear it." : `${k.t}: that spot isn't wide enough.`; else $("hint").textContent = ""; }
const pts = new Map(); let moved = 0, pinch = 0;
canvas.addEventListener("pointerdown", e => { canvas.setPointerCapture(e.pointerId); pts.set(e.pointerId, [e.clientX, e.clientY]); if (pts.size === 1) moved = 0; pinch = 0; });
canvas.addEventListener("pointermove", e => { const o = pts.get(e.pointerId); if (!o) return; const dx = e.clientX - o[0], dy = e.clientY - o[1]; moved += Math.abs(dx) + Math.abs(dy);
  if (pts.size === 1){ if (moved > 6){ if (e.shiftKey || e.buttons === 2) pan(dx, dy); else { V.az -= dx * .006; V.el = Math.max(.3, Math.min(1.45, V.el + dy * .004)); } dirty = true; } }
  pts.set(e.pointerId, [e.clientX, e.clientY]);
  if (pts.size === 2){ const [a, b] = [...pts.values()], d = Math.hypot(a[0] - b[0], a[1] - b[1]); if (pinch){ V.z = Math.max(.8, Math.min(5, V.z * d / pinch)); pan(dx / 2, dy / 2); } pinch = d; moved = 99; dirty = true; } });
const up = e => { if (pts.delete(e.pointerId) && e.type === "pointerup" && moved < 8 && !pts.size){ const l = lotAt(e, !!ARM); if (ARM) tryDrop(l, ARM); else if (l) about(l); } pinch = 0; };
canvas.addEventListener("pointerup", up); canvas.addEventListener("pointercancel", up); canvas.addEventListener("contextmenu", e => e.preventDefault());
canvas.addEventListener("wheel", e => { e.preventDefault(); V.z = Math.max(.8, Math.min(5, V.z * Math.exp(-e.deltaY * .0015))); dirty = true; }, {passive:false});
function pan(dx, dy){ const c = Math.cos(V.az), s = Math.sin(V.az), k = V.sc, y = dy / Math.sin(V.el); V.x = Math.max(-HX, Math.min(HX, V.x - (dx * c + 0) * k - (-s) * y * k * -1)); V.x = Math.max(-HX, Math.min(HX, V.x)); V.y = Math.max(-HY, Math.min(HY, V.y - dx * s * k + c * y * k)); dirty = true; }
canvas.addEventListener("keydown", e => { const k = e.key.toLowerCase(), st = 14; const f = {arrowleft:() => pan(st, 0), a:() => pan(st, 0), arrowright:() => pan(-st, 0), d:() => pan(-st, 0), arrowup:() => pan(0, st), w:() => pan(0, st), arrowdown:() => pan(0, -st), s:() => pan(0, -st), q:() => V.az -= .12, e:() => V.az += .12, r:() => V.el = Math.min(1.45, V.el + .07), f:() => V.el = Math.max(.3, V.el - .07), "+":() => V.z = Math.min(5, V.z * 1.15), "=":() => V.z = Math.min(5, V.z * 1.15), "-":() => V.z = Math.max(.8, V.z / 1.15)}[k]; if (f){ f(); dirty = true; e.preventDefault(); } });
function about(l){ const P = l.put; if (P){ tag(P); return; } const d = document.createElement("div"); d.className = "tag"; const b = document.createElement("b"), s = document.createElement("span"), t = l.addr.toLowerCase().replace(/\b[a-z]/g, x => x.toUpperCase()), max = l.zone.none || l.zone.pd ? null : Math.max(l.zone.R ? 1 : 0, Math.floor(l.area / l.zone.mla)); b.textContent = t || "Empty lot"; s.textContent = `${l.homes === 1 ? "1 home" : l.homes + " homes"}${l.year ? `, built ${l.year}` : l.b ? "" : ", empty"}. ${max === null ? l.zone.z + ": " + l.zone.name.toLowerCase() + "." : `${l.zone.z} allows ${max} today.`}`; d.append(b, s); $("tags").replaceChildren(d); TAG = {d, p:new THREE.Vector3(l.pt[0], l.pt[1], l.b ? l.b.st * 3.1 + 3 : 2)}; dirty = true; }

/* ---- tray: tap to pick, or drag a building onto a lot ---- */
function thumbs(){ const r = new THREE.WebGLRenderer({antialias:true, alpha:true, preserveDrawingBuffer:true}); r.setSize(200, 164);  const out = {}, sc = new THREE.Scene(); sc.add(new THREE.HemisphereLight("#f4f8fc", "#e6dccb", 2.55)); const l = new THREE.DirectionalLight("#fff3e2", 2.05); l.position.set(-60, -90, 110); sc.add(l);
  for (const k of KIT){ const g = MODELS[k.id].clone(); sc.add(g); const b = new THREE.Box3().setFromObject(g), c = b.getCenter(new THREE.Vector3()), z = b.getSize(new THREE.Vector3()), hw = Math.max((z.x + z.y) * .46, (z.z * .9 + (z.x + z.y) * .25) * .5 * 200 / 164) * 1.06, cc = new THREE.OrthographicCamera(-hw, hw, hw * 164 / 200, -hw * 164 / 200, -400, 800); cc.up.set(0, 0, 1); cc.position.set(c.x + 60, c.y - 80, c.z + 48); cc.lookAt(c); r.render(sc, cc); out[k.id] = r.domElement.toDataURL("image/webp", .9); sc.remove(g); } r.dispose(); r.forceContextLoss && r.forceContextLoss(); return out; }
function tray(){ const th = thumbs(); $("kits").innerHTML = KIT.map(k => `<button type="button" class="kit" role="radio" aria-checked="false" data-kit="${k.id}"><img src="${th[k.id]}" alt="" draggable="false"><b>${k.t}</b><span></span></button>`).join("");
  document.querySelectorAll(".kit").forEach(b => { const k = kitOf(b.dataset.kit); let d = null, ghost = null;
    b.addEventListener("click", () => { if (b._drag){ b._drag = false; return; } arm(k); });
    b.addEventListener("pointerdown", e => { d = [e.clientX, e.clientY, e.pointerId]; });
    b.addEventListener("pointermove", e => { if (!d || e.pointerId !== d[2]) return; if (!ghost && d[1] - e.clientY > 14 && d[1] - e.clientY > Math.abs(e.clientX - d[0])){ b.setPointerCapture(e.pointerId); b._drag = true; if (ARM !== k) arm(k); ghost = MODELS[k.id].clone(); placed.add(ghost); }
      if (ghost){ const p = at(e), l = lotAt(e, true); if (l && fits(l, k)){ ghost.position.set(l.pt[0] - l.n[0] * (l.D / 2 - 4), l.pt[1] - l.n[1] * (l.D / 2 - 4), 5); ghost.rotation.z = Math.atan2(l.n[1], l.n[0]) - Math.PI / 2; } else if (p) ghost.position.set(p.x, p.y, 5); dirty = true; e.preventDefault(); } });
    const end = e => { if (ghost){ placed.remove(ghost); ghost = null; if (e.type === "pointerup" && e.clientY < document.querySelector(".tray").getBoundingClientRect().top) tryDrop(lotAt(e, true), k); setTimeout(() => b._drag = false, 60); dirty = true; } d = null; };
    b.addEventListener("pointerup", end); b.addEventListener("pointercancel", end); }); }
const ZS = [["", "Today's rules"], ["RT-4", "Three-flats"], ["RM-5", "Apartments"], ["B2-3", "Shops + homes"]];
function zsel(){ $("zsel").innerHTML = ZS.map(([z, t]) => `<button type="button" role="radio" aria-checked="${ZONE === z}" data-z="${z}">${t}</button>`).join(""); $("zsel").querySelectorAll("button").forEach(b => b.onclick = () => { ZONE = b.dataset.z; $("zsel").querySelectorAll("button").forEach(x => x.setAttribute("aria-checked", x === b)); recheck(); }); }
function recheck(){ for (const P of S.put){ P.r = check(P.ls, P.k); const no = P.r.v === "no"; if (no && !P.star){ const s = new THREE.Mesh(STAR, new THREE.MeshStandardMaterial({color:"#e4002b", roughness:.6})); s.scale.setScalar(1.5); s.rotation.x = Math.PI / 2; s.position.set(P.g.position.x + P.l.n[0] * (P.k.back ? 0 : 6), P.g.position.y + P.l.n[1] * (P.k.back ? 0 : 6), new THREE.Box3().setFromObject(P.g).max.z + 2.6); placed.add(s); P.star = s; } if (P.star) P.star.visible = no; } $("tags").innerHTML = ""; TAG = null; label(); refresh(); }
function label(){ $("name").textContent = S.name; const c = {}; S.lots.forEach(l => c[l.zone.z] = (c[l.zone.z] || 0) + 1); const z = Object.keys(c).sort((a, b) => c[b] - c[a]); $("zone").textContent = ZONE ? `If it were zoned ${ZONE}: ${zoneOf(ZONE).name.toLowerCase()}` : z.length ? `${z.slice(0, 2).join(" and ")}: ${zoneOf(z[0]).name.toLowerCase()}` : ""; }

/* ---- load a block ---- */
const EX = [[-87.71582, 41.93989], [-87.678, 41.828], [-87.65983, 41.94138], [-87.648, 41.779], [-87.76, 41.945], [-87.678, 41.91992], [-87.6635, 41.856], [-87.669, 41.979], [-87.61965, 41.82945]];   // Avondale, McKinley Park, Lake View, Englewood, Portage Park, Bucktown, Pilsen, Andersonville, Bronzeville
let busy = false;
async function open(lon, lat, addr, puts){ if (busy) return; busy = true; $("load").classList.remove("off"); $("hint").textContent = "";
  try { await build(lon, lat, addr); drawWorld(); Object.assign(V, {az:-.62, el:.62, z:canvas.clientWidth < 860 ? 1.45 : 1.18, x:0, y:0}); label(); if (ARM) arm(ARM); done.fill(false); (puts || []).forEach(([i, id]) => { const l = S.lots[i], k = kitOf(id); if (l && k) drop(l, k, true); }); refresh(); size(); if (!S.lots.length) $("hint").textContent = "No lots here. Try another address."; }
  catch (e){ console.error(e); $("hint").textContent = "Couldn't build that block. Try another address."; }
  busy = false; $("load").classList.add("off"); dirty = true; }
function save(){ const c = `#${S.lon.toFixed(5)},${S.lat.toFixed(5)}~${S.name.replace(/[^\w ]/g, "").replace(/ /g, "_")}~${ZONE}~${S.put.map(p => p.l.i + "." + p.k.id).join(",")}`; try { history.replaceState(null, "", c); } catch (e){} }
function fromHash(){ const m = decodeURIComponent(location.hash).match(/^#(-8[78]\.\d+),(4[12]\.\d+)~([\w]*)~([\w.-]*)~([\w.,]*)$/); if (!m) return null; ZONE = ZS.some(z => z[0] === m[4]) ? m[4] : ""; return [+m[1], +m[2], "", m[5].split(",").filter(Boolean).map(x => { const [a, b] = x.split("."); return [+a, b]; })]; }
let exi = 0; const real = () => { ZONE = ""; zsel(); };
$("dice").onclick = () => { real(); exi = (exi + 1) % EX.length; open(EX[exi][0], EX[exi][1], EX[exi][2] || ""); };
$("undo").onclick = undo; $("find").onsubmit = e => e.preventDefault();
let onAddr = null; const FIND = window.SCAddr && SCAddr.attach($("q"), $("sug"), P => { if (onAddr) return onAddr(P); $("q").blur(); $("q").value = ""; real(); open(P.lon, P.lat, P.label); if (window.scSetAddr) scSetAddr(P.label); }, t => $("hint").textContent = t || "");
const dlg = $("dlg"), shut = `<button type="button" class="sc-btn sc-x" onclick="this.closest('dialog').close()">Close</button>`;
$("how").onclick = () => { dlg.innerHTML = `<div class="sc-ibody">${shut}<h2>How this works</h2><p>Pick a building. Lots turn green where today's zoning allows it, red where it doesn't. Tap a lot, or drag the building onto it.</p><p>The buildings standing there now use real outlines, heights and years. Homes and lot sizes come from the Cook County Assessor.</p><details class="srcf"><summary>Rules and limits</summary><p>We check the lot area each home needs, floor space, height, and whether shops are required or banned. We don't check setbacks, parking or special exceptions, so this is a guide, not legal advice.</p><p>The county's data gives each lot's area and center, not its shape. We draw it as a rectangle facing its street. Building colors, trees and cars are made up.</p><p>Tower: 28 homes on about three lots. Shops + 10 homes: five stories. Homes average 1,026 square feet, the size in Chicago's downtown office conversions.</p></details><p class="src">Sources: <a href="https://codelibrary.amlegal.com/codes/chicago/latest/chicagozoning_il/0-0-0-49197" target="_blank" rel="noopener">Chicago Zoning Ordinance</a>, <a href="https://data.cityofchicago.org/" target="_blank" rel="noopener">City zoning map and building footprints</a>, <a href="https://datacatalog.cookcountyil.gov/" target="_blank" rel="noopener">Cook County Assessor</a>.</p></div>`; dlg.showModal(); };
/* the picture: the model itself on a poster */
async function poster(){ const W = 1080, H = 1350, c = document.createElement("canvas"); c.width = W; c.height = H; const x = c.getContext("2d"), g = x.createLinearGradient(0, 0, 0, H); g.addColorStop(0, "#c6dbe9"); g.addColorStop(1, "#eef3f5"); x.fillStyle = g; x.fillRect(0, 0, W, H);
  const ov = overlay.visible; overlay.visible = false; const pr = R3.getPixelRatio(), cw = canvas.clientWidth, ch = canvas.clientHeight; R3.setPixelRatio(1); R3.setSize(1080, 940, false); const keep = {...V}; const ca = Math.cos(V.az), sa = Math.sin(V.az), hw = Math.abs(HX * ca) + Math.abs(HY * sa) + 2, sc = hw * 2 / 1060; cam.left = -540 * sc; cam.right = 540 * sc; cam.top = 520 * sc; cam.bottom = -420 * sc; V.x = V.y = 0; const dx = Math.sin(V.az) * Math.cos(V.el), dy = -Math.cos(V.az) * Math.cos(V.el); cam.position.set(dx * 300, dy * 300, Math.sin(V.el) * 300); cam.lookAt(0, 0, 0); cam.updateProjectionMatrix(); R3.render(scene, cam); x.drawImage(canvas, 0, 300, 1080, 940);
  overlay.visible = ov; Object.assign(V, keep); R3.setPixelRatio(pr); R3.setSize(cw, ch, false); dirty = true;
  const h = homesNow(), d = h - S.before, bad = S.put.filter(p => p.r.v === "no" && (p.k.back || p.ls.some(o => o.put === p))).length, F = (w, z) => `${w} ${z}px "Instrument Sans", system-ui, sans-serif`; x.fillStyle = "#1a1d21";
  const wrap = (t, X, Y, mw, lh) => { let l = "", y = Y; for (const w of t.split(" ")){ if (x.measureText(l + w).width > mw && l){ x.fillText(l.trim(), X, y); l = ""; y += lh; } l += w + " "; } x.fillText(l.trim(), X, y); return y; };
  x.font = F(700, 76); const y = wrap(d > 0 ? tx(`Room for ${fmt(d)} more ${d === 1 ? "home" : "homes"}`) : tx(`${fmt(h)} homes on one block`), 64, 122, 950, 82); x.font = F(500, 34); x.fillStyle = "#4a5058"; wrap(tx(`${S.name}: ${fmt(S.before)} homes today, ${fmt(h)} here.`) + (bad ? " " + tx(`Zoning blocks ${bad} of these buildings.`) : ""), 64, y + 56, 950, 44);
  x.fillStyle = "#e4002b"; x.beginPath(); for (let i = 0; i < 12; i++){ const a = -Math.PI / 2 + i * Math.PI / 6, r = i % 2 ? 9.8 : 17; x[i ? "lineTo" : "moveTo"](80 + Math.cos(a) * r, 1296 + Math.sin(a) * r); } x.fill(); x.fillStyle = "#1a1d21"; x.font = F(600, 30); x.fillText("shapechicago.city/block", 110, 1306); return c; }
$("share").onclick = async () => { await document.fonts.load('700 76px "Instrument Sans"').catch(() => {}); const c = await poster(), url = c.toDataURL("image/png"), ph = matchMedia("(pointer:coarse)").matches; dlg.innerHTML = `<div class="sc-ibody">${shut}<h2>Your block</h2><img class="shp" src="${url}" width="1080" height="1350" alt=""><div style="display:flex;gap:8px"><button type="button" class="sc-btn sc-primary" id="sImg">${ph ? "Share picture" : "Save picture"}</button><button type="button" class="sc-btn" id="sLink">Copy link</button></div></div>`; dlg.showModal();
  $("sImg").onclick = () => c.toBlob(async b => { const f = new File([b], "my-chicago-block.png", {type:"image/png"}); if (ph && navigator.canShare && navigator.canShare({files:[f]})) try { await navigator.share({files:[f]}); return; } catch (e){ return; } const a = document.createElement("a"); a.href = URL.createObjectURL(b); a.download = f.name; a.click(); });
  $("sLink").onclick = async () => { try { await navigator.clipboard.writeText(location.href); $("sLink").textContent = "Copied"; } catch (e){ $("sLink").textContent = "Copy failed"; } }; };
$("goals").innerHTML = GOALS.map(g => `<div class="goal"><i></i><span>${g[0]}</span></div>`).join("");
zsel(); requestAnimationFrame(frame);
(async () => { try { await models(); } catch (e){ $("load").innerHTML = "<span>The 3D models didn't load. Refresh to try again.</span>"; return; } tray(); const h = fromHash(), q = new URLSearchParams(location.search).get("q") || (() => { try { return localStorage.getItem("sc-addr") || ""; } catch (e){ return ""; } })();
  if (h){ zsel(); await open(...h); } else if (q && FIND){ $("q").value = q; let got = false; await new Promise(res => { onAddr = async P => { got = true; await open(P.lon, P.lat, P.label); res(); }; FIND.pickText().then(() => setTimeout(() => got || res(), 50), res); }); onAddr = null; if (!got) await open(EX[0][0], EX[0][1], ""); $("q").value = ""; } else await open(EX[0][0], EX[0][1], EX[0][2] || ""); arm(kitOf("flats3")); })();
window.__block = {S, V, KIT, check, drop, open, arm, kitOf, fits, homesNow, undo, touch:() => dirty = true};
