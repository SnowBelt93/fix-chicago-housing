/* Walk your block (Dec. 2026): the housing tool's city at street level, today and with your plan built.
   openWalk(D, opt) gets plain data from walkData() in housing/index.html (real footprints, heights, streets and years built;
   the plan's own new buildings and the year each goes up) and draws it with three.js. What isn't in the data is illustrative and
   says so on screen: brick colors, windows, doors, trees, parked cars, street lamps.
   Frame: x = east, z = -north, y = up, in metres from the starting point. */
import * as THREE from "three";
const $h = (t, c, h) => { const e = document.createElement(t); if (c) e.className = c; if (h != null) e.innerHTML = h; return e; };
const rnd = (a, b = 0) => { let x = (Math.imul(a | 0, 2654435761 | 0) + b * 40503) >>> 0; x = (x ^ (x >>> 16)) >>> 0; x = Math.imul(x, 0x45d9f3b) >>> 0; return ((x ^ (x >>> 16)) >>> 0) / 4294967296; };
const C = h => new THREE.Color(h);
const reduce = matchMedia("(prefers-reduced-motion: reduce)").matches;
const ROAD = [0, 14, 8.6, 7, 4.7];         // half the roadway, curb to curb, by street class (expressway, arterial, collector, local); ROW below is to the property line
const ROW = [10, 20, 13, 11, 10];

/* ---------- walls: one shader draws brick, windows, doors, shopfronts and cornices from measurements along each wall ---------- */
const U = {uNight:{value:0}, uSnow:{value:0}, uSky:{value:C("#bcd3ea")}};
function wallMat(){
  const m = new THREE.MeshLambertMaterial({vertexColors:true});
  m.onBeforeCompile = s => {
    Object.assign(s.uniforms, U);
    s.vertexShader = s.vertexShader.replace("#include <common>", "#include <common>\nattribute vec4 aw; attribute vec4 as; varying vec4 vw; flat varying vec4 vs; flat varying vec2 vd2; varying vec3 vP; varying vec3 vN;")
      .replace("#include <begin_vertex>", "#include <begin_vertex>\nvw = aw; vs = as; vd2 = aw.zw; vP = (modelMatrix * vec4(position, 1.)).xyz; vN = normal;");
    s.fragmentShader = s.fragmentShader.replace("#include <common>", `#include <common>
varying vec4 vw; flat varying vec4 vs; flat varying vec2 vd2; varying vec3 vP; varying vec3 vN; uniform float uNight; uniform float uSnow; uniform vec3 uSky; vec3 glow = vec3(0.);
float h1(float a, float b){ return fract(sin(a * 12.9898 + b * 78.233) * 43758.5453); }
float box(float x, float a, float b, float w){ return smoothstep(a - w, a + w, x) * (1. - smoothstep(b - w, b + w, x)); }`)
      .replace("#include <color_fragment>", `#include <color_fragment>
{ float st = vs.x, seed = vs.y, front = vs.z, fl = vs.w, u = vw.x, v = vw.y, W = vd2.x, H = vd2.y;   // st: 0 brick, 1 siding, 2 glass and panel, 3 shed or garage, 4 greystone; fl 0 = roof
  float far = clamp(distance(vP, cameraPosition) / 90., 0., 1.); vec3 base = diffuseColor.rgb;
  if (fl < .5){ base *= .94 + .06 * h1(floor(vP.x * .6), floor(vP.z * .6)); base = mix(base, vec3(.93, .95, .985), uSnow * smoothstep(.35, .7, vN.y)); }
  else {
    float bv = v < 0. ? 0. : v, du = fwidth(u) + .001, dv = fwidth(v) + .001;
    if (st < .5){ float r = floor(v / .075), a = step(.92, fract(v / .075)) + step(.965, fract(u / .21 + .5 * mod(r, 2.))); base *= 1. - .16 * min(a, 1.) * clamp(1. - dv * 18., 0., 1.); base *= .93 + .14 * h1(floor(u / .21 + .5 * mod(r, 2.)), r) * (1. - far) + .07 * far; }
    else if (st > .5 && st < 1.5) base *= 1. - .13 * step(.88, fract(v / .13)) * clamp(1. - dv * 9., 0., 1.);
    else if (st > 3.5){ float r = floor(v / .42), a = step(.96, fract(v / .42)) + step(.985, fract(u / .8 + .5 * mod(r, 2.))); base *= (1. - .2 * min(a, 1.) * clamp(1. - dv * 4., 0., 1.)) * (.95 + .09 * h1(floor(u / .8 + .5 * mod(r, 2.)), r)); }
    float shop = step(9.5, front), fr = front > .5 ? 1. : 0., fh = H / fl, g0 = 0.;
    float by = step(.55, front) * step(front, .65), mg = mix(.35, .1, by), bay = st > 1.5 && st < 2.5 ? 2.5 : (fr > .5 ? 2.15 : 3.9), n = max(1., floor((W - 2. * mg) / bay)), bw = (W - 2. * mg) / n, iu = floor((u - mg) / bw), fu = (fract((u - mg) / bw)) * bw, iv = floor(v / fh), fv = v - iv * fh;
    float inW = step(mg, u) * step(u, W - mg), glass = 0., frame = 0., lit = 0.;
    if (st > 2.5 && st < 3.5){                                          // garages and sheds: one door on the front
      if (fr > .5 && W > 3.){ float d = box(u, W * .5 - min(2.3, W * .36), W * .5 + min(2.3, W * .36), du) * box(v, 0., min(2.3, H * .8), dv); base = mix(base, vec3(.86, .85, .82) * (1. - .12 * step(.93, fract(v / .52))), d); } }
    else {
      float modern = st > 1.5 && st < 2.5 ? 1. : 0., ww = modern > .5 ? bw * .72 : min(1.15, bw * mix(.52, .74, by)), y0 = modern > .5 ? .45 : .85, y1 = min(fh - .35, modern > .5 ? 2.75 : 2.45);
      float skip = fr < .5 ? step(.55, h1(iu + 3., seed + iv * .0)) : 0., x0 = (bw - ww) * .5;
      if (shop > .5 && iv < .5){                                        // shop windows with a sign band over them
        float sg = box(v, fh - .95, fh - .25, dv); vec3 sc = .42 + .3 * cos(6.283 * (vec3(0., .33, .62) + h1(seed, 7.))); sc = mix(vec3(dot(sc, vec3(.33))), sc, .62); base = mix(base, sc * .62, sg); 
        glass = box(fu, .12, bw - .12, du) * box(v, .55, fh - 1.05, dv) * inW; frame = box(v, .45, fh - .95, dv) * inW - glass; lit = 1.; 
        base = mix(base, vec3(.16, .17, .19), clamp(frame, 0., 1.) * .85);
      } else if (iv < fl && v > 0.){
        float a = box(fu, x0, x0 + ww, du) * box(fv, y0, y1, dv) * inW * (1. - skip);
        float fw = .07; glass = box(fu, x0 + fw, x0 + ww - fw, du) * box(fv, y0 + fw, y1 - fw, dv) * inW * (1. - skip);
        float mid = modern > .5 ? box(fu, bw * .5 - .03, bw * .5 + .03, du) : box(fv, (y0 + y1) * .5 - .035, (y0 + y1) * .5 + .035, dv); glass *= 1. - mid;
        vec3 fc = modern > .5 ? vec3(.18, .19, .21) : vec3(.9, .89, .86); base = mix(base, fc, a);
        float sill = box(fu, x0 - .12, x0 + ww + .12, du) * (box(fv, y0 - .16, y0, dv) + box(fv, y1, y1 + .2, dv)) * inW * (1. - skip) * (1. - modern); base = mix(base, vec3(.78, .75, .69), sill * .85);
        lit = step(h1(iu * 3.1 + iv * 17.7, seed), .52);
        if (fr > .5 && by < .5 && iv < .5 && front < 9.5 && iu == floor(h1(seed, 2.) * n) ){   // the front door
          float d = box(fu, bw * .5 - .52, bw * .5 + .52, du) * box(v, 0., 2.25, dv), dg = box(fu, bw * .5 - .3, bw * .5 + .3, du) * box(v, 1.1, 1.95, dv);
          float dk = h1(seed, 9.); vec3 dc = dk < .25 ? vec3(.23, .05, .04) : dk < .45 ? vec3(.05, .11, .08) : dk < .65 ? vec3(.05, .08, .15) : dk < .85 ? vec3(.17, .09, .05) : vec3(.04, .04, .045); base = mix(base, dc, d); glass = mix(glass, dg, d); lit = mix(lit, 1., d); } }
      if (fr > .5 && modern < .5){ float co = box(v, H - .55, H + 2., dv); base = mix(base, base * .55 + vec3(.33, .31, .28), co * .8); base *= 1. - .3 * box(v, H - .62, H - .5, dv); float bs = 1. - smoothstep(.55, .6, v); base = mix(base, vec3(.62, .6, .56), bs * .75 * (1. - glass)); }
      if (modern > .5) base *= 1. - .16 * box(fv, 0., .28, dv);
      vec3 vd = normalize(vP - cameraPosition), rf = reflect(vd, normalize(vec3(vN.x, 0., vN.z) + .0001)); vec3 gc = mix(vec3(.1, .13, .17), uSky, clamp(.18 + .55 * rf.y + .22 * h1(iu, iv + seed), .06, .75));
      base = mix(base, gc, clamp(glass, 0., 1.));
      glow = glass * lit * uNight * mix(vec3(1., .5, .16), vec3(1., .7, .38), h1(iu + seed, iv)) * (.34 + .4 * h1(iv, iu + seed));
      base = mix(base, vec3(.93, .95, .985), uSnow * box(fv, y0 - .02, y0 + .07, dv) * box(fu, x0, x0 + ww, du) * inW * (1. - skip) * (1. - shop) * .8);
    } }
  diffuseColor.rgb = base; }`)
      .replace("#include <opaque_fragment>", "outgoingLight += glow;\n#include <opaque_fragment>");
  };
  return m;
}
/* ground and roofs that take snow */
function snowMat(color, amt, o = {}){
  const m = new THREE.MeshLambertMaterial({color, ...o}); const a = {value:amt};
  m.onBeforeCompile = s => { s.uniforms.uSnow = U.uSnow; s.uniforms.uA = a;
    s.vertexShader = s.vertexShader.replace("#include <common>", "#include <common>\nvarying vec3 vP;").replace("#include <begin_vertex>", "#include <begin_vertex>\nvP = (modelMatrix * vec4(position, 1.)).xyz;");
    s.fragmentShader = s.fragmentShader.replace("#include <common>", "#include <common>\nvarying vec3 vP; uniform float uSnow; uniform float uA; float hs(vec2 p){ return fract(sin(dot(p, vec2(12.9898, 78.233))) * 43758.5453); } float ns(vec2 p){ vec2 i = floor(p), f = fract(p); f = f * f * (3. - 2. * f); return mix(mix(hs(i), hs(i + vec2(1., 0.)), f.x), mix(hs(i + vec2(0., 1.)), hs(i + 1.), f.x), f.y); }")
      .replace("#include <color_fragment>", "#include <color_fragment>\n{ float n = ns(vP.xz * .35) * .6 + ns(vP.xz * 1.7) * .4; diffuseColor.rgb *= .93 + .12 * n; diffuseColor.rgb = mix(diffuseColor.rgb, vec3(.92, .945, .985), uSnow * smoothstep(1. - uA, 1.15 - uA * .6, n + .25)); }"); };
  return m;
}

/* ---------- geometry ---------- */
class Mesh {   // grows typed arrays for one merged mesh
  constructor(){ this.p = []; this.n = []; this.c = []; this.w = []; this.s = []; }
  tri(a, b, c, n, col, w, s){ for (const [i, q] of [a, b, c].entries()){ this.p.push(...q); this.n.push(...n); this.c.push(col.r, col.g, col.b); this.w.push(...(w ? w[i] : [0, 0, 1, 1])); this.s.push(...s); } }
  quad(a, b, c, d, n, col, w, s){ this.tri(a, b, c, n, col, w && [w[0], w[1], w[2]], s); this.tri(a, c, d, n, col, w && [w[0], w[2], w[3]], s); }
  geo(){ const g = new THREE.BufferGeometry(), f = (k, a, n) => g.setAttribute(k, new THREE.BufferAttribute(new Float32Array(a), n)); f("position", this.p, 3); f("normal", this.n, 3); f("color", this.c, 3); f("aw", this.w, 4); f("as", this.s, 4); return g; }
}
const area2 = P => { let a = 0; for (let i = 0; i < P.length; i++){ const q = P[(i + 1) % P.length]; a += P[i][0] * q[1] - q[0] * P[i][1]; } return a; };
const inside = (x, y, P) => { let c = false; for (let i = 0, j = P.length - 1; i < P.length; j = i++){ const [xi, yi] = P[i], [xj, yj] = P[j]; if ((yi > y) !== (yj > y) && x < (xj - xi) * (y - yi) / (yj - yi) + xi) c = !c; } return c; };
function obb(P){   // the rectangle around a footprint, square to its longest wall
  let L = 0, ux = 1, uy = 0; for (let i = 0; i < P.length; i++){ const q = P[(i + 1) % P.length], dx = q[0] - P[i][0], dy = q[1] - P[i][1], l = Math.hypot(dx, dy); if (l > L){ L = l; ux = dx / l; uy = dy / l; } }
  let a = 1e9, b = -1e9, c = 1e9, d = -1e9; for (const [x, y] of P){ const u = x * ux + y * uy, v = -x * uy + y * ux; a = Math.min(a, u); b = Math.max(b, u); c = Math.min(c, v); d = Math.max(d, v); }
  return {ux, uy, a, b, c, d, at:(u, v) => [u * ux - v * uy, u * uy + v * ux]};
}
const BRICK = ["#9a4f3c", "#8a4536", "#a65f45", "#7d4a3a", "#b07a55", "#c2a079", "#6d4336", "#a8573f"].map(C), STONE = ["#b9b3a5", "#a9a597", "#c4bdac"].map(C), SIDE = ["#dfe3e2", "#c9d3d8", "#e6dfcf", "#b8c4b6", "#d9c7b8", "#a9b7c4"].map(C),
  COMMON = ["#c39a7c", "#b98e70", "#cba98b"].map(C), PANEL = ["#8b9096", "#5c6268", "#b7b2a8", "#a4553f", "#d5d3cd", "#73604f"].map(C), ROOF = C("#8d8f92"), SHINGLE = ["#6b625c", "#5b5f66", "#7a6a5c"].map(C);
/* what a building looks like: from its real height, homes, year and Assessor class; the rest is a fixed draw per building */
function styleOf(b){
  const r = rnd(b.id, 11), fl = Math.max(1, Math.round(b.h / 3.5)), y = b.y || (b.fresh ? 2030 : 1925);
  if (b.fresh) return {st: fl > 5 ? 2 : (r < .55 ? 0 : 2), col: fl > 5 ? PANEL[Math.floor(r * 6)] : r < .55 ? BRICK[Math.floor(rnd(b.id, 5) * 8)] : PANEL[Math.floor(r * 6)], fl};
  if (b.shed) return {st:3, col: r < .5 ? COMMON[0] : SIDE[Math.floor(rnd(b.id, 3) * 6)], fl:1};
  if (fl >= 9 || (y >= 1960 && fl >= 5)) return {st:2, col:PANEL[Math.floor(r * 6)], fl};
  if (y >= 2000) return {st: r < .6 ? 0 : 2, col: r < .6 ? BRICK[Math.floor(rnd(b.id, 5) * 8)] : PANEL[Math.floor(r * 6)], fl};
  if (b.u >= 1 && b.u <= 2 && fl <= 2 && y < 1912 && r < .6) return {st:1, col:SIDE[Math.floor(rnd(b.id, 3) * 6)], fl};
  if (b.u >= 2 && fl >= 2 && fl <= 4 && y < 1925 && r < .32) return {st:4, col:STONE[Math.floor(rnd(b.id, 3) * 3)], fl};
  return {st:0, col:BRICK[Math.floor(rnd(b.id, 5) * 8)], fl};
}
function addBuilding(M, b, front){   // walls + roof into M; front(x0, y0, x1, y1, nx, ny) -> 0 side, 1 faces a street, 10 shopfront
  let P = b.p; if (area2(P) < 0) P = P.slice().reverse(); const S = styleOf(b), H = b.h, box = obb(P), rect = Math.abs(area2(P)) / 2 / ((box.b - box.a) * (box.d - box.c));
  const small = !b.fresh && b.u >= 1 && b.u <= 2 && S.fl <= 2 && rect > .72 && Math.min(box.b - box.a, box.d - box.c) < 13 && Math.min(box.b - box.a, box.d - box.c) > 4;
  const pitched = small && (S.st === 1 || (b.y || 1925) > 1908), par = pitched || b.shed ? 0 : S.fl > 5 ? 1 : .55, top = H + par;
  for (let i = 0; i < P.length; i++){ const p = P[i], q = P[(i + 1) % P.length], dx = q[0] - p[0], dy = q[1] - p[1], L = Math.hypot(dx, dy); if (L < .12) continue;
    const nx = dy / L, ny = -dx / L, f = front ? front(p[0], p[1], q[0], q[1], nx, ny, b) : 1, side = !f && S.st !== 1 && S.st !== 2 && S.st !== 3, col = side ? COMMON[Math.floor(rnd(b.id, 21) * 3)] : S.col, st = side ? 0 : S.st;
    const v = (x, y, h) => [x, h, -y], s = [st, b.id % 997, f, S.fl], k = L; 
    M.quad(v(p[0], p[1], 0), v(q[0], q[1], 0), v(q[0], q[1], top), v(p[0], p[1], top), [nx, 0, -ny], col, [[0, 0, k, H], [k, 0, k, H], [k, top, k, H], [0, top, k, H]], s); }
  if (pitched){   // bungalows and cottages: a hip or gable roof over the rectangle around the footprint
    const lu = box.b - box.a, lv = box.d - box.c, along = lu >= lv, w = along ? lv : lu, l = along ? lu : lv, e = .45, rh = w * (S.st === 1 ? .42 : .3), hip = S.st === 1 ? 0 : w * .5, sc = SHINGLE[b.id % 3], A = (u, v, h) => { const [x, y] = along ? box.at(box.a + u, box.c + v) : box.at(box.a + v, box.c + u); return [x, h, -y]; };
    const a = A(-e, -e, H), c = A(l + e, -e, H), d = A(l + e, w + e, H), g = A(-e, w + e, H), r0 = A(hip ? hip : -e, w / 2, H + rh), r1 = A(hip ? l - hip : l + e, w / 2, H + rh);
    const N = (p, q, r) => { const n = new THREE.Vector3(q[0] - p[0], q[1] - p[1], q[2] - p[2]).cross(new THREE.Vector3(r[0] - p[0], r[1] - p[1], r[2] - p[2])).normalize(); return n.y < 0 ? [[-n.x, -n.y, -n.z], 1] : [[n.x, n.y, n.z], 0]; };
    const T = (p, q, r) => { const [n, fl] = N(p, q, r); fl ? M.tri(p, r, q, n, sc, null, [0, 0, 0, 0]) : M.tri(p, q, r, n, sc, null, [0, 0, 0, 0]); };
    T(a, c, r1); T(a, r1, r0); T(d, g, r0); T(d, r0, r1);
    if (hip){ T(c, d, r1); T(g, a, r0); } else { const w1 = [S.st, b.id % 997, 0, 1]; for (const [p, q, r] of [[c, d, r1], [g, a, r0]]){ const n = new THREE.Vector3(q[0] - p[0], 0, q[2] - p[2]).cross(new THREE.Vector3(0, 1, 0)).normalize(), nn = [n.x, 0, n.z]; M.tri(p, q, r, nn, S.col, [[0, 0, .5, 9], [.5, 0, .5, 9], [.2, 1, .5, 9]], w1); M.tri(p, r, q, [-n.x, 0, -n.z], S.col, [[0, 0, .5, 9], [.2, 1, .5, 9], [.5, 0, .5, 9]], w1); } }
  } else { const V = P.map(q => new THREE.Vector2(q[0], q[1])), F = THREE.ShapeUtils.triangulateShape(V, []);
    for (const [i, j, k] of F) M.tri([P[i][0], H, -P[i][1]], [P[j][0], H, -P[j][1]], [P[k][0], H, -P[k][1]], [0, 1, 0], S.st === 2 && S.fl > 8 ? C("#a7abb0") : ROOF, null, [0, 0, 0, 0]);
    if (par) for (let i = 0; i < P.length; i++){ const p = P[i], q = P[(i + 1) % P.length], L = Math.hypot(q[0] - p[0], q[1] - p[1]); if (L < .4) continue; const nx = -(q[1] - p[1]) / L, ny = (q[0] - p[0]) / L;   // the parapet's inner face
      M.quad([q[0], H, -q[1]], [p[0], H, -p[1]], [p[0], top, -p[1]], [q[0], top, -q[1]], [nx, 0, -ny], COMMON[0], [[0, 0, L, 9], [L, 0, L, 9], [L, .01, L, 9], [0, .01, L, 9]], [3, 0, 0, 1]); } }
  return {S, box, pitched};
}
/* steps up to the front door, and the classic angled bay on older flats */
function addTrim(M, b, walls, S){
  const f = walls.filter(w => w.f === 1).sort((a, c) => c.L - a.L)[0]; if (!f || f.L < 4.5 || S.st === 3 || S.fl > 4) return;
  const ux = (f.q[0] - f.p[0]) / f.L, uy = (f.q[1] - f.p[1]) / f.L, at = (u, o) => [f.p[0] + ux * u + f.nx * o, f.p[1] + uy * u + f.ny * o], gray = C("#b4b0a8"), sd = b.id % 997;
  const bx = (u0, u1, o0, o1, h0, h1, col, st) => { const q = [at(u0, o0), at(u0, o1), at(u1, o1), at(u1, o0)], up = [[0, 1], [1, 2], [2, 3]]; for (const [i, j] of up){ const L = Math.hypot(q[j][0] - q[i][0], q[j][1] - q[i][1]), n = [(q[j][1] - q[i][1]) / L, 0, (q[j][0] - q[i][0]) / L]; if (n[0] * (q[i][0] - at((u0 + u1) / 2, (o0 + o1) / 2)[0]) - n[2] * (q[i][1] - at((u0 + u1) / 2, (o0 + o1) / 2)[1]) < 0){ n[0] *= -1; n[2] *= -1; }
      const v = (k, h) => [q[k][0], h, -q[k][1]]; M.quad(v(i, h0), v(j, h0), v(j, h1), v(i, h1), n, col, [[0, 0, .5, 9], [.5, 0, .5, 9], [.5, 1, .5, 9], [0, 1, .5, 9]], [st || 3, 0, 0, 1]); M.quad(v(j, h0), v(i, h0), v(i, h1), v(j, h1), n, col, null, [3, 0, 0, 1]); }
    const t = q.map(r => [r[0], h1, -r[1]]); M.quad(t[0], t[1], t[2], t[3], [0, 1, 0], col, null, [0, 0, 0, 0]); M.quad(t[3], t[2], t[1], t[0], [0, 1, 0], col, null, [0, 0, 0, 0]); };
  const n = Math.max(1, Math.floor((f.L - .7) / 2.15)), bw = (f.L - .7) / n, h1 = (a, c) => { const s = Math.sin(a * 12.9898 + c * 78.233) * 43758.5453; return s - Math.floor(s); };
  const du = .35 + (Math.floor(h1(sd, 2) * n) + .5) * bw;                          // the shader's own door position
  for (let k = 0; k < 3; k++) bx(du - .85, du + .85, 0, 1.5 - k * .4, k * .13, .13 + k * .13, gray);
  if (S.st !== 1 && S.fl >= 2 && f.L > 6 && (b.y || 1920) < 1932 && !b.fresh && rnd(b.id, 31) < .62){   // a three-sided bay, up to the cornice
    const c = du < f.L / 2 ? f.L - 2.3 : 2.3, w0 = 1.75, w1 = 1, d = .85, q = [at(c - w0, 0), at(c - w1, d), at(c + w1, d), at(c + w0, 0)], top = b.h + .2;
    for (let i = 0; i < 3; i++){ const p = q[i], r = q[i + 1], L = Math.hypot(r[0] - p[0], r[1] - p[1]), nx = (r[1] - p[1]) / L, ny = -(r[0] - p[0]) / L, s = nx * f.nx + ny * f.ny > 0 ? 1 : -1, A = s > 0 ? p : r, B = s > 0 ? r : p;
      M.quad([A[0], 0, -A[1]], [B[0], 0, -B[1]], [B[0], top, -B[1]], [A[0], top, -A[1]], [nx * s, 0, -ny * s], S.col, [[0, 0, L, b.h], [L, 0, L, b.h], [L, top, L, b.h], [0, top, L, b.h]], [S.st, (sd * 7 + i) % 997, .6, S.fl]); 
      M.quad([B[0], 0, -B[1]], [A[0], 0, -A[1]], [A[0], top, -A[1]], [B[0], top, -B[1]], [nx * s, 0, -ny * s], S.col, [[L, 0, L, b.h], [0, 0, L, b.h], [0, top, L, b.h], [L, top, L, b.h]], [S.st, (sd * 7 + i) % 997, .6, S.fl]); }
    const t = q.map(r => [r[0], top, -r[1]]); M.tri(t[0], t[1], t[2], [0, 1, 0], ROOF, null, [0, 0, 0, 0]); M.tri(t[0], t[2], t[3], [0, 1, 0], ROOF, null, [0, 0, 0, 0]); M.tri(t[2], t[1], t[0], [0, 1, 0], ROOF, null, [0, 0, 0, 0]); M.tri(t[3], t[2], t[0], [0, 1, 0], ROOF, null, [0, 0, 0, 0]); }
}
function strips(G, half, y){   // street surfaces: a strip per segment, a disk at each vertex so corners join
  const p = []; for (const s of G){ const w = half(s); if (!w) continue; const P = s.p;
    for (let i = 0; i < P.length; i++){ const [x, z] = [P[i][0], -P[i][1]]; for (let k = 0; k < 10; k++){ const a = k / 10 * 6.2832, b = (k + 1) / 10 * 6.2832; p.push(x, y, z, x + Math.cos(b) * w, y, z + Math.sin(b) * w, x + Math.cos(a) * w, y, z + Math.sin(a) * w); }
      if (i){ const x0 = P[i - 1][0], z0 = -P[i - 1][1], L = Math.hypot(x - x0, z - z0) || 1, nx = -(z - z0) / L * w, nz = (x - x0) / L * w; p.push(x0 - nx, y, z0 - nz, x0 + nx, y, z0 + nz, x + nx, y, z + nz, x0 - nx, y, z0 - nz, x + nx, y, z + nz, x - nx, y, z - nz); } } }
  const g = new THREE.BufferGeometry(); g.setAttribute("position", new THREE.BufferAttribute(new Float32Array(p), 3)); const n = new Float32Array(p.length); for (let i = 1; i < n.length; i += 3) n[i] = 1; g.setAttribute("normal", new THREE.BufferAttribute(n, 3)); return g;
}
const merge = parts => { let n = 0; parts = parts.map(([g, col]) => { g = g.index ? g.toNonIndexed() : g; n += g.attributes.position.count; return [g, C(col)]; }); const p = new Float32Array(n * 3), q = new Float32Array(n * 3), c = new Float32Array(n * 3); let o = 0;
  for (const [g, col] of parts){ p.set(g.attributes.position.array, o * 3); q.set(g.attributes.normal.array, o * 3); for (let i = 0; i < g.attributes.position.count; i++) c.set([col.r, col.g, col.b], (o + i) * 3); o += g.attributes.position.count; }
  const g = new THREE.BufferGeometry(); g.setAttribute("position", new THREE.BufferAttribute(p, 3)); g.setAttribute("normal", new THREE.BufferAttribute(q, 3)); g.setAttribute("color", new THREE.BufferAttribute(c, 3)); return g; };
const bx = (w, h, d, x, y, z) => new THREE.BoxGeometry(w, h, d).translate(x, y, z);

export function openWalk(D, opt){
  const host = $h("div", "walk"); host.setAttribute("role", "dialog"); host.setAttribute("aria-modal", "true"); host.setAttribute("aria-label", "Walk your block");
  host.innerHTML = `<canvas tabindex="0" aria-label="Street view of your block. Arrow keys or W, A, S, D walk; Q and E turn; R and F go up and down."></canvas><div class="wtags" aria-hidden="true"></div>
  <div class="wtop"><button type="button" class="sc-btn wback">‹ <span>Back to the map</span></button><div class="wwhere"><b></b><span></span></div><button type="button" class="sc-btn wmove">Another spot</button></div>
  <div class="wside" role="group" aria-label="Scene"><div class="sc-seg wtime" role="group" aria-label="Time of day"><button type="button" data-t="day">Day</button><button type="button" data-t="eve">Evening</button><button type="button" data-t="night">Night</button></div>
    <button type="button" class="chip wsnow" aria-pressed="false">Snow</button><button type="button" class="chip wsound" aria-pressed="false">Sound</button></div>
  <div class="wbar"><div class="wfact" aria-live="polite"></div><div class="wyears"><button type="button" data-y="0">2026</button><input type="range" min="0" max="15" step="1" aria-label="Year"><button type="button" data-y="15">2041</button></div>
    <p class="wnote">Real buildings, heights and streets, plus your plan's new buildings. Which lots build is a random draw, not a prediction. Colors, windows, trees and cars are illustrative. Not affiliated with the City of Chicago.</p></div>
  <div class="wpad" role="group" aria-label="Walk"><button type="button" data-k="up" aria-label="Walk forward"><svg viewBox="0 0 20 20" aria-hidden="true"><path d="M4 13l6-6 6 6"/></svg></button><button type="button" data-k="down" aria-label="Walk back"><svg viewBox="0 0 20 20" aria-hidden="true"><path d="M4 7l6 6 6-6"/></svg></button></div>
  <div class="whint"></div>`;
  const q = s => host.querySelector(s), cv = q("canvas"), tags = q(".wtags"), phone = matchMedia("(max-width:859px)").matches, touch = matchMedia("(pointer:coarse)").matches;
  document.body.appendChild(host); document.body.classList.add("walking"); const back = document.activeElement;
  let R; try { R = new THREE.WebGLRenderer({canvas:cv, antialias:true, powerPreference:"high-performance"}); } catch (e){ host.remove(); document.body.classList.remove("walking"); opt.fail && opt.fail(); return null; }
  R.setPixelRatio(Math.min(devicePixelRatio || 1, phone ? 1.6 : 2)); R.shadowMap.enabled = true; R.shadowMap.type = THREE.PCFSoftShadowMap; R.shadowMap.autoUpdate = false; R.toneMapping = THREE.ACESFilmicToneMapping; R.toneMappingExposure = 1.12;
  const scene = new THREE.Scene(), cam = new THREE.PerspectiveCamera(phone ? 68 : 60, 1, .15, 9000); scene.fog = new THREE.Fog("#cfdbe8", 160, 2600); cam.rotation.order = "YXZ";
  const hemi = new THREE.HemisphereLight("#dbe8f7", "#8b857b", 1.5), sun = new THREE.DirectionalLight("#fff2dc", 2.6); sun.castShadow = true; sun.shadow.mapSize.set(phone ? 2048 : 4096, phone ? 2048 : 4096);
  Object.assign(sun.shadow.camera, {left:-170, right:170, top:170, bottom:-170, near:10, far:900}); sun.shadow.bias = -.0006; sun.shadow.normalBias = .12; scene.add(hemi, sun, sun.target);
  // sky
  const skyU = {a:{value:C("#5f93cf")}, b:{value:C("#dbe7f2")}, sd:{value:new THREE.Vector3(0, 1, 0)}, sc:{value:C("#fff4dd")}, stars:{value:0}};
  const sky = new THREE.Mesh(new THREE.SphereGeometry(8000, 32, 16), new THREE.ShaderMaterial({side:THREE.BackSide, depthWrite:false, fog:false, uniforms:skyU, vertexShader:"varying vec3 d; void main(){ d = normalize(position); gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.); }",
    fragmentShader:`varying vec3 d; uniform vec3 a, b, sd, sc; uniform float stars; float h(vec3 p){ return fract(sin(dot(p, vec3(12.9, 78.2, 37.7))) * 43758.5); }
      float n2(vec2 p){ vec2 i = floor(p), f = fract(p); f = f * f * (3. - 2. * f); return mix(mix(h(vec3(i, 0.)), h(vec3(i + vec2(1., 0.), 0.)), f.x), mix(h(vec3(i + vec2(0., 1.), 0.)), h(vec3(i + 1., 0.)), f.x), f.y); }
      void main(){ vec3 v = normalize(d); float y = max(v.y, 0.); vec3 c = mix(b, a, pow(y, .55)); float s = max(dot(v, sd), 0.); c += sc * (pow(s, 900.) * 1.2 + pow(s, 14.) * .16);
      vec2 p = v.xz / (y + .16) * 1.6; float cl = smoothstep(.52, .86, n2(p) * .5 + n2(p * 2.3) * .3 + n2(p * 5.1) * .2) * smoothstep(.02, .25, y); c = mix(c, mix(b, vec3(1.), .55) , cl * .5 * (1. - stars * .75));
      c += stars * step(.9985, h(floor(v * 210.))) * smoothstep(.1, .4, y) * .8; gl_FragColor = vec4(c, 1.);
#include <tonemapping_fragment>
#include <colorspace_fragment>
}`})); scene.add(sky);
  // ground, streets
  const add = (g, m, rec = true) => { const o = new THREE.Mesh(g, m); o.receiveShadow = rec; scene.add(o); return o; };
  const urban = D.b.length && D.b.reduce((t, b) => t + b.h, 0) / D.b.length > 22, lawn = snowMat(urban ? "#aeaba3" : "#8f9a72", .95), walkM = snowMat("#b9b6ae", .62), roadM = snowMat("#5d6064", .3), park = snowMat(urban ? "#b9b6ae" : "#7f9560", .95);
  add(new THREE.PlaneGeometry(9000, 9000).rotateX(-Math.PI / 2).translate(0, -.12, 0), snowMat("#98a083", .9), false); add(new THREE.CircleGeometry(D.R * 2.6, 64).rotateX(-Math.PI / 2).translate(0, -.06, 0), lawn);
  add(strips(D.streets, s => ROW[s.c] - .6, 0), walkM); add(strips(D.streets, s => s.c === 4 ? ROAD[4] + 2.9 : 0, .012), park); add(strips(D.streets, s => ROAD[s.c] + .16, .03), new THREE.MeshLambertMaterial({color:"#c9c6be"})); add(strips(D.streets, s => ROAD[s.c], .045), roadM);
  { const p = []; for (const s of D.streets) if (s.c !== 4) for (let i = 1; i < s.p.length; i++){ const [x0, y0] = s.p[i - 1], [x1, y1] = s.p[i], L = Math.hypot(x1 - x0, y1 - y0); for (let t = 2; t < L - 3; t += 7){ const ux = (x1 - x0) / L, uy = (y1 - y0) / L, a = [x0 + ux * t, y0 + uy * t], b = [a[0] + ux * 3, a[1] + uy * 3], nx = -uy * .07, ny = ux * .07; for (const [m, n, o] of [[a, 1, 0], [a, -1, 0], [b, -1, 0], [a, 1, 0], [b, -1, 0], [b, 1, 0]]) p.push(m[0] + nx * n, .055, -(m[1] + ny * n)); } }
    const g = new THREE.BufferGeometry(); g.setAttribute("position", new THREE.BufferAttribute(new Float32Array(p), 3)); add(g, new THREE.MeshBasicMaterial({color:"#d8b64a", side:THREE.DoubleSide}), false); }
  // which walls face a street: the wall's outward side has a centerline within its reach
  const segs = []; for (const s of D.streets) for (let i = 1; i < s.p.length; i++) segs.push([...s.p[i - 1], ...s.p[i], s.c]);
  const segDist = (x, y) => { let b = 1e9, g = null; for (const s of segs){ const dx = s[2] - s[0], dy = s[3] - s[1], L = dx * dx + dy * dy || 1, t = Math.max(0, Math.min(1, ((x - s[0]) * dx + (y - s[1]) * dy) / L)), d = Math.hypot(s[0] + dx * t - x, s[1] + dy * t - y); if (d < b){ b = d; g = s; } } return [b, g]; };
  const face = (x0, y0, x1, y1, nx, ny, b) => { const mx = (x0 + x1) / 2, my = (y0 + y1) / 2, [d0, s] = segDist(mx, my); if (!s || d0 > ROW[s[4]] + 13) return 0; const [d1] = segDist(mx + nx * 3, my + ny * 3); return d1 < d0 - 1.6 ? (b.shop && s[4] !== 4 || b.shop && b.u === 0 ? 10 : 1) : 0; };
  const mat = wallMat(), blocks = [], live = [];   // blocks: footprints you can't walk through
  const put = (M, b) => { const walls = []; const f = (...a) => { const r = b.shed ? (a[4] ? 1 : 0) : face(...a); walls.push({p:[a[0], a[1]], q:[a[2], a[3]], L:Math.hypot(a[2] - a[0], a[3] - a[1]), nx:a[4], ny:a[5], f:r}); return r; }; const o = addBuilding(M, b, f); addTrim(M, b, walls, o.S); return o; };
  const still = new Mesh();
  for (const b of D.b){ if (b.off) { const M = new Mesh(); put(M, b); const m = new THREE.Mesh(M.geo(), mat); m.castShadow = m.receiveShadow = true; scene.add(m); live.push({m, b, on:y => y < b.off, k:1}); } else put(still, b); }
  { const m = new THREE.Mesh(still.geo(), mat); m.castShadow = m.receiveShadow = true; scene.add(m); }
  for (const b of D.nw){ const M = new Mesh(); put(M, b); const m = new THREE.Mesh(M.geo(), mat); m.castShadow = m.receiveShadow = true; scene.add(m); 
    const o = obb(b.p), [cx, cy] = [b.p.reduce((s, r) => s + r[0], 0) / b.p.length, b.p.reduce((s, r) => s + r[1], 0) / b.p.length];
    const rimP = b.p.flatMap((r, i) => { const e = b.p[(i + 1) % b.p.length]; return [r[0], b.h + .62, -r[1], e[0], b.h + .62, -e[1]]; }), rim = new THREE.LineSegments(new THREE.BufferGeometry().setAttribute("position", new THREE.BufferAttribute(new Float32Array(rimP), 3)), new THREE.LineBasicMaterial({color:b.c})); m.add(rim);
    const t = b.pod ? null : $h("div", "wtag", `<i style="background:${b.c}"></i><b>${b.name}</b><span>${b.homes ? b.homes + (b.homes > 1 ? " homes" : " home") + ", " : ""}${2026 + b.on}</span>`); if (t) tags.appendChild(t);
    live.push({m, b, on:y => y >= b.on, k:0, t, cx, cy, fresh:1}); }
  // the rest of the city's tall buildings, as shapes on the horizon
  if (D.far.length){ const M = new Mesh(); for (const b of D.far) if (b.p.length > 2) addBuilding(M, b.h > 30 ? {...b, u:0, y:1970} : b, (x0, y0, x1, y1) => Math.hypot(x1 - x0, y1 - y0) < 11 ? 1 : 0); scene.add(new THREE.Mesh(M.geo(), mat)); }
  // trees, lamps, cars
  const ends = []; for (const s of D.streets) ends.push(s.p[0], s.p[s.p.length - 1]); const nearEnd = (x, y, r) => ends.some(e => Math.hypot(e[0] - x, e[1] - y) < r);
  const all = D.b.concat(D.nw), hit = (x, y, pad = 0, yr = -1) => { for (const b of all){ if (yr >= 0 && (b.fresh ? b.on > yr : b.off && b.off <= yr)) continue; const B = b.bb || (b.bb = [Math.min(...b.p.map(r => r[0])), Math.min(...b.p.map(r => r[1])), Math.max(...b.p.map(r => r[0])), Math.max(...b.p.map(r => r[1]))]); if (x < B[0] - pad || x > B[2] + pad || y < B[1] - pad || y > B[3] + pad) continue; if (inside(x, y, b.p)) return b;
    if (pad) for (let i = 0; i < b.p.length; i++){ const a = b.p[i], c = b.p[(i + 1) % b.p.length], dx = c[0] - a[0], dy = c[1] - a[1], t = Math.max(0, Math.min(1, ((x - a[0]) * dx + (y - a[1]) * dy) / (dx * dx + dy * dy || 1))); if (Math.hypot(a[0] + dx * t - x, a[1] + dy * t - y) < pad) return b; } } return null; };
  const T = [], LP = [], CR = []; let id = 0;
  for (const s of D.streets){ if (s.c === 1) continue; const off = s.c === 4 ? ROAD[4] + 1.5 : ROAD[s.c] + 1.1; let run = 0;
    for (let i = 1; i < s.p.length; i++){ const [x0, y0] = s.p[i - 1], [x1, y1] = s.p[i], L = Math.hypot(x1 - x0, y1 - y0); if (L < 1) continue; const ux = (x1 - x0) / L, uy = (y1 - y0) / L;
      for (let t = 3; t < L; t += 3){ run += 3; id++; const x = x0 + ux * t, y = y0 + uy * t; if (Math.hypot(x, y) > D.R) continue;
        for (const sd of [1, -1]){ const px = x - uy * off * sd, py = y + ux * off * sd, k = Math.round(run / 3);
          if (k % 4 === (sd > 0 ? 0 : 2) && !nearEnd(x, y, 13) && rnd(id, sd + 5) < (s.c === 4 ? .74 : .3) && !hit(px, py, 1.4)) T.push([px, py, .75 + rnd(id, 8 + sd) * .55, rnd(id, 14 + sd)]);
          if (k % 12 === (sd > 0 ? 3 : 9) && !nearEnd(x, y, 6)) LP.push([px, py, ux * sd, uy * sd]);
          if (k % 2 === 0 && !nearEnd(x, y, 14) && rnd(id, 40 + sd) < (s.c === 4 ? .7 : .55)){ const o = ROAD[s.c] - 1.15; CR.push([x - uy * o * sd, y + ux * o * sd, Math.atan2(uy, ux) + (sd > 0 ? Math.PI : 0), rnd(id, 60 + sd)]); } } } } }
  let carTopI = null;
  const inst = (g, m, L, set, sh = true) => { const o = new THREE.InstancedMesh(g, m, L.length), M4 = new THREE.Matrix4(), Q = new THREE.Quaternion(), V = new THREE.Vector3(), S = new THREE.Vector3(), Y = new THREE.Vector3(0, 1, 0); L.forEach((l, i) => { const r = set(l, i); V.set(r.x, r.y || 0, r.z); Q.setFromAxisAngle(Y, r.a || 0); S.setScalar(r.s || 1); o.setMatrixAt(i, M4.compose(V, Q, S)); if (r.c) o.setColorAt(i, r.c); }); o.castShadow = sh; o.receiveShadow = true; o.frustumCulled = false; scene.add(o); return o; };
  const VC = new THREE.MeshLambertMaterial({vertexColors:true}), br = [[new THREE.CylinderGeometry(.09, .17, 3.4, 6).translate(0, 1.7, 0), "#5f5247"]];
  for (let i = 0; i < 9; i++){ const a = i * 2.4, l = 2.1 + (i % 3) * .5, g = new THREE.CylinderGeometry(.018, .065, l, 4).translate(0, l / 2, 0).rotateZ(.55 + (i % 4) * .13).rotateY(a).translate(0, 2.5 + (i % 5) * .32, 0); br.push([g, "#5f5247"]); }
  const blob = (R0, sd) => { const g = new THREE.IcosahedronGeometry(R0, phone ? 1 : 2), a = g.attributes.position; for (let i = 0; i < a.count; i++){ const x = a.getX(i), y = a.getY(i), z = a.getZ(i), k = 1 + .13 * Math.sin(x * 4.1 + sd) * Math.sin(y * 3.7 + sd * 2) + .1 * Math.sin(z * 5.3 + sd * 3); a.setXYZ(i, x * k, y * k * .92, z * k); } g.computeVertexNormals(); return g; };
  const leafG = merge([[blob(1.75, 1).translate(0, 5.1, 0), "#86a552"], [blob(1.35, 2).translate(1, 4.4, .5), "#7a9b49"], [blob(1.3, 3).translate(-.9, 4.5, -.6), "#93b060"], [blob(1.1, 4).translate(-.2, 4.2, 1), "#82a04f"]]);
  const place = t => ({x:t[0], z:-t[1], a:t[3] * 6.28, s:t[2]}); let leaves = null; if (T.length){ inst(merge(br), VC, T, place); leaves = inst(leafG, VC, T, place); }
  const lampG = merge([[new THREE.CylinderGeometry(.06, .1, 7.2, 8).translate(0, 3.6, 0), "#4a4f55"], [bx(1.7, .07, .07, .85, 7.15, 0), "#4a4f55"], [bx(.55, .1, .22, 1.75, 7.1, 0), "#5a5f66"]]);
  if (LP.length) inst(lampG, VC, LP, l => ({x:l[0], z:-l[1], a:Math.atan2(l[1 + 2], l[2]) - Math.PI / 2}));
  const glowT = (() => { const c = document.createElement("canvas"); c.width = c.height = 64; const x = c.getContext("2d"), g = x.createRadialGradient(32, 32, 0, 32, 32, 32); g.addColorStop(0, "rgba(255,226,170,1)"); g.addColorStop(.35, "rgba(255,205,130,.42)"); g.addColorStop(1, "rgba(255,190,110,0)"); x.fillStyle = g; x.fillRect(0, 0, 64, 64); return new THREE.CanvasTexture(c); })();
  const flakeT = (() => { const c = document.createElement("canvas"); c.width = c.height = 32; const x = c.getContext("2d"), g = x.createRadialGradient(16, 16, 0, 16, 16, 16); g.addColorStop(0, "rgba(255,255,255,1)"); g.addColorStop(.5, "rgba(255,255,255,.75)"); g.addColorStop(1, "rgba(255,255,255,0)"); x.fillStyle = g; x.fillRect(0, 0, 32, 32); return new THREE.CanvasTexture(c); })();
  const poolM = new THREE.MeshBasicMaterial({map:glowT, color:"#ffb45e", transparent:true, depthWrite:false, blending:THREE.AdditiveBlending, opacity:0, fog:false}), bulbM = new THREE.PointsMaterial({map:glowT, color:"#ffc67a", size:2.6, transparent:true, depthWrite:false, blending:THREE.AdditiveBlending, opacity:0, fog:false});
  let pools = null, bulbs = null; if (LP.length){ const tip = l => { const a = Math.atan2(l[3], l[2]) - Math.PI / 2; return [l[0] + Math.cos(a) * 1.75, l[1] + Math.sin(a) * 1.75]; }; pools = inst(new THREE.PlaneGeometry(17, 17).rotateX(-Math.PI / 2), poolM, LP, l => { const [x, y] = tip(l); return {x, z:-y, y:.09}; }, false); pools.receiveShadow = false;
    const g = new THREE.BufferGeometry(); g.setAttribute("position", new THREE.BufferAttribute(new Float32Array(LP.flatMap(l => { const [x, y] = tip(l); return [x, 7, -y]; })), 3)); bulbs = new THREE.Points(g, bulbM); bulbs.frustumCulled = false; scene.add(bulbs); }
  const prof = (P, w, z = 0) => { const h = new THREE.Shape(); P.forEach(([x, y], i) => i ? h.lineTo(x, y) : h.moveTo(x, y)); return new THREE.ExtrudeGeometry(h, {depth:w, bevelEnabled:true, bevelThickness:.05, bevelSize:.05, bevelSegments:2, steps:1}).translate(0, 0, -w / 2 + z); };
  const wheel = [[-1.32, .8], [1.36, .8], [-1.32, -.8], [1.36, -.8]].flatMap(([x, z]) => [[new THREE.CylinderGeometry(.32, .32, .2, 14).rotateX(Math.PI / 2).translate(x, .32, z), "#1a1c1f"], [new THREE.CylinderGeometry(.17, .17, .215, 8).rotateX(Math.PI / 2).translate(x, .32, z), "#a9aeb3"]]);
  const carBody = merge([[prof([[-2.12, .34], [2.1, .34], [2.16, .62], [2.02, .8], [1.05, .9], [-1.62, .94], [-2.08, .86], [-2.18, .6]], 1.62), "#ffffff"], [prof([[-1.02, 1.36], [.28, 1.36], [.22, 1.4], [-.95, 1.4]], 1.24), "#ffffff"]]);
  const carDark = merge([[prof([[-1.58, .92], [1.02, .9], [.3, 1.35], [-1.05, 1.35]], 1.34), "#222a33"], ...wheel, [bx(.06, .12, .34, 2.17, .66, .56), "#f3efe2"], [bx(.06, .12, .34, 2.17, .66, -.56), "#f3efe2"], [bx(.06, .12, .36, -2.19, .7, .54), "#a3221f"], [bx(.06, .12, .36, -2.19, .7, -.54), "#a3221f"]]), carTop = merge([[bx(1.32, .03, 1.3, -.36, 1.46, 0), "#ffffff"], [bx(.9, .03, 1.5, 1.5, .925, 0).rotateZ(-.06), "#ffffff"]]);
  if (CR.length){ const cols = ["#d9dcdf", "#3a4149", "#8d959c", "#2b5da0", "#9c3b34", "#f1f1ee", "#565c63", "#6f7f6b"].map(C), pc = c => ({x:c[0], z:-c[1], a:c[2], c:cols[Math.floor(c[3] * 8)]}); inst(carBody, VC, CR, pc); inst(carDark, VC, CR, c => ({...pc(c), c:null})); carTopI = inst(carTop, snowMat("#ffffff", 1.4), CR, c => ({...pc(c), c:null})); carTopI.visible = false; }
  // the L: a steel structure over the street, and a train every so often
  const tracks = D.el || []; let train = null;
  if (tracks.length){ const parts = []; for (const r of tracks){ let run = 0; for (let i = 1; i < r.length; i++){ const [x0, y0] = r[i - 1], [x1, y1] = r[i], L = Math.hypot(x1 - x0, y1 - y0); if (L < .3) continue; const a = Math.atan2(y1 - y0, x1 - x0), mx = (x0 + x1) / 2, my = (y0 + y1) / 2, on = (g, ox, oy, oz) => g.translate(ox, oy, oz).rotateY(a).translate(mx, 0, -my);
      parts.push([on(new THREE.BoxGeometry(L + .2, .85, .22), 0, 6, 1.35), "#5d5a50"], [on(new THREE.BoxGeometry(L + .2, .85, .22), 0, 6, -1.35), "#5d5a50"], [on(new THREE.BoxGeometry(L + .2, .16, 3.5), 0, 6.55, 0), "#6a5a49"], [on(new THREE.BoxGeometry(L + .2, .12, .08), 0, 6.72, .72), "#9a9ea3"], [on(new THREE.BoxGeometry(L + .2, .12, .08), 0, 6.72, -.72), "#9a9ea3"]);
      for (let t = (14 - run % 14) % 14; t < L; t += 14) parts.push([on(new THREE.BoxGeometry(.36, 5.6, .36), t - L / 2, 2.8, 1.9), "#5d5a50"], [on(new THREE.BoxGeometry(.36, 5.6, .36), t - L / 2, 2.8, -1.9), "#5d5a50"], [on(new THREE.BoxGeometry(.4, .5, 4.4), t - L / 2, 5.45, 0), "#5d5a50"]); run += L; } }
    const m = new THREE.Mesh(merge(parts), VC); m.castShadow = m.receiveShadow = true; scene.add(m);
    const long = tracks.slice().sort((a, b) => len(b) - len(a))[0]; train = {path:long, L:len(long), s:-1, t0:performance.now() + 3500, cars:[]};
    import("three/addons/loaders/GLTFLoader.js").then(({GLTFLoader}) => new GLTFLoader().loadAsync(opt.train || "../transit/data/lcar.glb")).then(g => { const b = new THREE.Box3().setFromObject(g.scene), s = b.getSize(new THREE.Vector3()), c = b.getCenter(new THREE.Vector3()), long = s.x >= s.z; for (let i = 0; i < 4; i++){ const o = new THREE.Group(), k = g.scene.clone(true); k.position.set(-c.x, -b.min.y, -c.z); const w = new THREE.Group(); w.add(k); w.rotation.y = (long ? 0 : Math.PI / 2) + (i % 2 ? Math.PI : 0); o.add(w); o.visible = false; scene.add(o); train.cars.push(o); } }).catch(() => {}); }
  function len(r){ let L = 0; for (let i = 1; i < r.length; i++) L += Math.hypot(r[i][0] - r[i - 1][0], r[i][1] - r[i - 1][1]); return L; }
  function along(r, s){ for (let i = 1; i < r.length; i++){ const L = Math.hypot(r[i][0] - r[i - 1][0], r[i][1] - r[i - 1][1]); if (s <= L || i === r.length - 1){ const t = s / L; return [r[i - 1][0] + (r[i][0] - r[i - 1][0]) * t, r[i - 1][1] + (r[i][1] - r[i - 1][1]) * t, Math.atan2(r[i][1] - r[i - 1][1], r[i][0] - r[i - 1][0])]; } s -= L; } }
  // snow in the air
  const SN = phone ? 1400 : 2600, sp = new Float32Array(SN * 3); for (let i = 0; i < SN; i++) sp.set([(rnd(i, 1) - .5) * 70, rnd(i, 2) * 26, (rnd(i, 3) - .5) * 70], i * 3);
  const fl = new THREE.Points(new THREE.BufferGeometry().setAttribute("position", new THREE.BufferAttribute(sp, 3)), new THREE.PointsMaterial({map:flakeT, color:"#ffffff", size:.11, transparent:true, opacity:.95, depthWrite:false})); fl.frustumCulled = false; fl.visible = false; scene.add(fl);

  /* ---------- scene settings ---------- */
  const TIMES = {day:{az:205, el:40, s:3.1, sc:"#fff1d8", h:2.15, hs:"#e4eefb", hg:"#a59d8a", a:"#3b7fd0", b:"#d9e8f6", fog:"#d3dfea", n:0, ex:1.08}, eve:{az:248, el:13, s:3.1, sc:"#ffb068", h:1.45, hs:"#cdd3ea", hg:"#8d7a6c", a:"#6884b8", b:"#ffd2a4", fog:"#e8c6ab", n:.42, ex:1.06}, night:{az:150, el:42, s:.6, sc:"#a9bdea", h:.95, hs:"#8593b8", hg:"#3a3936", a:"#0d1730", b:"#33456b", fog:"#2a385a", n:1, ex:1.2}};
  let tm = opt.time || "day", snow = !!opt.snow, sound = false;
  function light(){ const t = TIMES[tm], a = t.az * Math.PI / 180, e = t.el * Math.PI / 180, d = new THREE.Vector3(Math.sin(a) * Math.cos(e), Math.sin(e), -Math.cos(a) * Math.cos(e)); sun.userData.d = d; sun.color.set(t.sc); sun.intensity = t.s * (snow ? .82 : 1); hemi.color.set(t.hs); hemi.groundColor.set(snow ? "#b9c3d2" : t.hg); hemi.intensity = t.h * (snow ? 1.35 : 1);
    skyU.a.value.set(t.a); skyU.b.value.set(t.b); if (snow && tm !== "night"){ skyU.a.value.lerp(C("#aab6c5"), .72); skyU.b.value.lerp(C("#dde3ea"), .6); } skyU.sd.value.copy(d); skyU.sc.value.set(t.sc).multiplyScalar(tm === "night" ? .25 : snow ? .3 : 1); skyU.stars.value = tm === "night" && !snow ? 1 : 0;
    scene.fog.color.set(t.fog); if (snow && tm !== "night") scene.fog.color.lerp(C("#d9e0e8"), .6); scene.fog.near = snow ? 60 : 170; scene.fog.far = snow ? 900 : 3600; R.toneMappingExposure = t.ex; U.uNight.value = t.n; U.uSnow.value = snow ? 1 : 0; U.uSky.value.set(t.b).lerp(C(t.a), .35); 
    poolM.opacity = tm === "night" ? .5 : tm === "eve" ? .14 : 0; bulbM.opacity = tm === "night" ? .95 : tm === "eve" ? .5 : 0; if (leaves) leaves.visible = !snow && !D.winter; if (carTopI) carTopI.visible = snow; fl.visible = snow && !reduce; shade();
    host.querySelectorAll(".wtime button").forEach(b => { b.classList.toggle("on", b.dataset.t === tm); b.setAttribute("aria-pressed", b.dataset.t === tm); }); const s = q(".wsnow"); s.classList.toggle("on", snow); s.setAttribute("aria-pressed", snow); }
  let shX = 1e9, shY = 1e9; function shade(){ const d = sun.userData.d; shX = pos.x; shY = pos.y; sun.target.position.set(pos.x, 0, -pos.y); sun.position.copy(sun.target.position).addScaledVector(d, 420); sun.target.updateMatrixWorld(); R.shadowMap.needsUpdate = true; dirty = true; }

  /* ---------- you ---------- */
  const pos = {x:0, y:0, h:1.68}; let yaw = 0, pit = .06, year = D.year, dirty = true, dead = false, moving = {}, goTo = null, anim = 0;
  (() => {   // start on the sidewalk, looking at the most changed thing nearby, else down the street
    let [d, s] = segDist(0, 0); if (s){ const dx = s[2] - s[0], dy = s[3] - s[1], L = Math.hypot(dx, dy) || 1, t = Math.max(0, Math.min(1, (-(s[0]) * dx - s[1] * dy) / (L * L))), cx = s[0] + dx * t, cy = s[1] + dy * t, sd = Math.sign(dx * (0 - cy) - dy * (0 - cx)) || 1, o = ROW[s[4]] - 1.7; 
      const spots = []; for (const side of [-sd, sd]) for (const w of [0, 8, -8, 16, -16, 26, -26, 40, -40, 58, -58, 80, -80]) spots.push([cx + dx / L * w - dy / L * o * side, cy + dy / L * w + dx / L * o * side]);
      const clear = (p, r) => T.concat(LP, CR).every(t => Math.hypot(t[0] - p[0], t[1] - p[1]) > r), open = p => { for (const m of [1, -1]){ let f = 0; while (f < 30 && !hit(p[0] + dx / L * m * f, p[1] + dy / L * m * f, .3)) f += 1.5; if (f >= 30) return true; } return false; }, ok = spots.filter(p => !hit(p[0], p[1], .7)), p = ok.find(p => clear(p, 5) && open(p)) || ok.find(open) || ok[0] || [cx, cy]; pos.x = p[0]; pos.y = p[1]; 
      const nb = D.nw.filter(b => !b.pod).map(b => { const x = b.p.reduce((a, r) => a + r[0], 0) / b.p.length, y = b.p.reduce((a, r) => a + r[1], 0) / b.p.length; return [Math.hypot(x - pos.x, y - pos.y), x, y]; }).sort((a, b) => a[0] - b[0])[0];
      // face along the street, leaning toward the nearest new building; whichever such view is the most open
      const tx = nb && nb[0] < 90 ? nb[1] - pos.x : 0, ty = nb && nb[0] < 90 ? nb[2] - pos.y : 0, tl = Math.hypot(tx, ty) || 1; let top = -1e9;
      for (let k = 0; k < 36; k++){ const a = Math.atan2(dy, dx) + k * .17453, vx = Math.cos(a), vy = Math.sin(a), tilt = 1 - Math.abs(vx * dx + vy * dy) / L; let free = 0; while (free < 60 && !hit(pos.x + vx * free, pos.y + vy * free, free < 6 ? .4 : 0)) free += 2;
        const sc = free - (free < 16 ? 60 : 0) + (tx || ty ? 16 * (vx * tx + vy * ty) / tl : 0) - 30 * tilt + (vx * (cx - pos.x) + vy * (cy - pos.y)) * 1.2; if (sc > top){ top = sc; yaw = Math.atan2(-vx, vy); } } } })();
  const okAt = (x, y) => Math.hypot(x, y) < D.R - 40 && (pos.h > 12 || !hit(x, y, .45, year));
  function step(dt){ let f = (moving.up ? 1 : 0) - (moving.down ? 1 : 0), s = (moving.right ? 1 : 0) - (moving.left ? 1 : 0), v = (moving.fast ? 9 : 4.2) * (1 + pos.h / 30);
    if (moving.spinL) yaw += 1.6 * dt; if (moving.spinR) yaw -= 1.6 * dt; if (moving.rise) pos.h = Math.min(90, pos.h + (3 + pos.h * .6) * dt); if (moving.sink) pos.h = Math.max(1.68, pos.h - (3 + pos.h * .6) * dt);
    if (f || s) goTo = null; let dx = 0, dy = 0; if (goTo){ dx = goTo[0] - pos.x; dy = goTo[1] - pos.y; const d = Math.hypot(dx, dy); if (d < .4) goTo = null; else { dx /= d; dy /= d; v = Math.min(9, 3 + d * .7); } } else if (f || s){ dx = -Math.sin(yaw) * f + Math.cos(yaw) * s; dy = Math.cos(yaw) * f + Math.sin(yaw) * s; const d = Math.hypot(dx, dy) || 1; dx /= d; dy /= d; }
    if (dx || dy){ const nx = pos.x + dx * v * dt, ny = pos.y + dy * v * dt; if (okAt(nx, ny)){ pos.x = nx; pos.y = ny; } else if (okAt(nx, pos.y)) pos.x = nx; else if (okAt(pos.x, ny)) pos.y = ny; else goTo = null; dirty = true; hideHint(); }
    if (moving.spinL || moving.spinR || moving.rise || moving.sink) dirty = true; if (Math.hypot(pos.x - shX, pos.y - shY) > 45) shade(); }
  function setYear(y, quick){ year = y; const r = q(".wyears input"); r.value = y; r.setAttribute("aria-valuetext", 2026 + y); host.querySelectorAll(".wyears button").forEach(b => { b.classList.toggle("on", +b.dataset.y === y); b.setAttribute("aria-pressed", +b.dataset.y === y); });
    for (const o of live){ o.to = o.on(y) ? 1 : 0; if (quick || reduce){ o.k = o.to; o.m.scale.y = Math.max(.001, o.k); o.m.visible = o.k > .002; } } anim = quick || reduce ? 0 : 1; if (!anim) R.shadowMap.needsUpdate = true; if (!okAt(pos.x, pos.y)) for (let r = 2; r < 40; r += 2){ let f = 0; for (let a = 0; a < 12; a++){ const x = pos.x + Math.cos(a * .5236) * r, y2 = pos.y + Math.sin(a * .5236) * r; if (okAt(x, y2)){ pos.x = x; pos.y = y2; f = 1; break; } } if (f) break; }
    fact(); dirty = true; }
  function fact(){ const near = live.filter(o => o.fresh && !o.b.pod && Math.hypot(o.cx, o.cy) < 240), up = near.filter(o => o.b.on <= year), hm = up.reduce((s, o) => s + (o.b.homes || 0), 0), was = up.reduce((s, o) => s + (o.b.was || 0), 0), n = up.length, F = q(".wfact");
    F.innerHTML = !near.length ? `<b>Your plan doesn't change this block.</b> <button type="button" class="linkbtn wjump">Take me to one it does</button>` : year === 0 ? `<b>Today.</b> Slide to 2041 to see what your plan builds here.` : `<b>${n} new ${n === 1 ? "building" : "buildings"} within a 3-minute walk by ${2026 + year}</b><span>${hm} homes${was ? `, where there were ${was}` : ""}</span>`;
    const j = q(".wjump"); if (j) j.onclick = () => { close(true); opt.jump(); }; }
  const hint = q(".whint"); hint.textContent = touch ? "Drag to look around. Tap the ground to walk there." : "Drag to look around. Walk with W A S D or the arrow keys, or click the ground."; let ht = setTimeout(hideHint, 9000); function hideHint(){ clearTimeout(ht); hint.classList.add("gone"); }

  /* ---------- loop ---------- */
  let last = performance.now(), slow = 0, frames = 0; const V3 = new THREE.Vector3();
  function size(){ const w = host.clientWidth, h = host.clientHeight; R.setSize(w, h, false); cam.aspect = w / h; cam.updateProjectionMatrix(); dirty = true; }
  function frame(now){ if (dead) return; requestAnimationFrame(frame); const dt = Math.min(.05, (now - last) / 1000), raw = now - last; last = now; step(dt);
    if (anim){ let on = 0; for (const o of live){ const d = o.to - o.k; if (Math.abs(d) > .001){ on = 1; const w = Math.min(1, dt * (o.fresh ? 1.5 : 2.6)); o.k = d > 0 ? Math.min(1, o.k + w * (.35 + rnd(o.b.id, 77) * .9)) : Math.max(0, o.k - w); const e = o.k * o.k * (3 - 2 * o.k); o.m.scale.y = Math.max(.001, e); o.m.visible = o.k > .002; } } dirty = true; R.shadowMap.needsUpdate = true; anim = on; }
    if (train && train.cars.length === 4 && !reduce){ const v = 11, T = 58.4; if (train.s < 0 && now > train.t0){ train.s = 0; opt.sound && sound && opt.sound.train(Math.min(9, train.L / v)); } if (train.s >= 0){ train.s += v * dt; for (let i = 0; i < 4; i++){ const s = train.s - i * 14.9, c = train.cars[i]; c.visible = s > 0 && s < train.L; if (c.visible){ const [x, y, a] = along(train.path, s); c.position.set(x, 6.78, -y); c.rotation.y = a; } } if (train.s > train.L + T){ train.s = -1; train.t0 = now + 21000; } dirty = true; } }
    if (fl.visible){ const a = fl.geometry.attributes.position.array; for (let i = 0; i < SN; i++){ a[i * 3 + 1] -= (1 + rnd(i, 4)) * dt; a[i * 3] += Math.sin(now / 1400 + i) * .25 * dt + .35 * dt; if (a[i * 3 + 1] < 0) a[i * 3 + 1] += 26; if (a[i * 3] > 35) a[i * 3] -= 70; } fl.geometry.attributes.position.needsUpdate = true; fl.position.set(pos.x, Math.max(0, pos.h - 13), -pos.y); dirty = true; }
    if (!dirty) return; dirty = false; cam.position.set(pos.x, pos.h, -pos.y); cam.rotation.set(pit, yaw, 0); sky.position.copy(cam.position); R.render(scene, cam);
    if (++frames > 20){ slow = slow * .95 + raw * .05; if (slow > 40 && R.getPixelRatio() > 1){ R.setPixelRatio(Math.max(1, R.getPixelRatio() - .3)); slow = 16; size(); } }   // a slow phone gets fewer pixels, not fewer frames
    label(); }
  function label(){ const w = host.clientWidth, h = host.clientHeight, L = []; for (const o of live){ if (!o.t) continue; const d = Math.hypot(o.cx - pos.x, o.cy - pos.y); if (o.k < .6 || d > 150){ o.t.hidden = true; continue; } V3.set(o.cx, Math.min(o.b.h + 1.6, 26), -o.cy).project(cam); if (V3.z > 1 || Math.abs(V3.x) > 1.05 || V3.y > 1.4){ o.t.hidden = true; continue; } L.push([d, o, (V3.x + 1) / 2 * w, (1 - V3.y) / 2 * h]); }
    L.sort((a, b) => a[0] - b[0]); const used = []; L.forEach(([d, o, x, y], i) => { y = Math.max(phone ? 168 : 96, Math.min(h - (phone ? 330 : 210), y)); if (i > 5 || used.some(u => Math.abs(u[0] - x) < 150 && Math.abs(u[1] - y) < 50)){ o.t.hidden = true; return; } used.push([x, y]); o.t.hidden = false; o.t.style.transform = `translate(-50%,-100%) translate(${Math.max(80, Math.min(w - 80, x)).toFixed(0)}px,${y.toFixed(0)}px)`; }); }

  /* ---------- controls ---------- */
  const KEYS = {w:"up", arrowup:"up", s:"down", arrowdown:"down", a:"left", arrowleft:"spinL", d:"right", arrowright:"spinR", q:"spinL", e:"spinR", r:"rise", f:"sink", shift:"fast"};
  const kd = e => { if (/^(INPUT|SELECT|TEXTAREA)$/.test(e.target.tagName) && e.key !== "Escape") return; if (e.key === "Escape"){ e.preventDefault(); e.stopPropagation(); return close(); } if (e.metaKey || e.ctrlKey || e.altKey) return; const k = KEYS[e.key.toLowerCase()]; if (k){ moving[k] = true; e.preventDefault(); } e.stopPropagation(); }, ku = e => { const k = KEYS[e.key.toLowerCase()]; if (k) moving[k] = false; e.stopPropagation(); };
  addEventListener("keydown", kd, true); addEventListener("keyup", ku, true); const blur = () => moving = {}; addEventListener("blur", blur);
  let drag = null; cv.addEventListener("pointerdown", e => { drag = {x:e.clientX, y:e.clientY, m:0, id:e.pointerId}; cv.setPointerCapture(e.pointerId); });
  cv.addEventListener("pointermove", e => { if (!drag || e.pointerId !== drag.id) return; const dx = e.clientX - drag.x, dy = e.clientY - drag.y; drag.m += Math.abs(dx) + Math.abs(dy); drag.x = e.clientX; drag.y = e.clientY; const k = cam.fov * Math.PI / 180 / host.clientHeight * 1.25; yaw += dx * k; pit = Math.max(-1.2, Math.min(1.35, pit + dy * k)); dirty = true; });
  cv.addEventListener("pointerup", e => { if (drag && drag.m < 8){ const r = cv.getBoundingClientRect(), v = new THREE.Vector3((e.clientX - r.left) / r.width * 2 - 1, 1 - (e.clientY - r.top) / r.height * 2, .5).unproject(cam).sub(cam.position).normalize(); if (v.y < -.02){ const t = Math.min(60, pos.h / -v.y); goTo = [pos.x + v.x * t, pos.y - v.z * t]; } } drag = null; });
  cv.addEventListener("pointercancel", () => drag = null); cv.addEventListener("wheel", e => { e.preventDefault(); const f = -Math.sign(e.deltaY) * 1.6, x = pos.x - Math.sin(yaw) * f, y = pos.y + Math.cos(yaw) * f; if (okAt(x, y)){ pos.x = x; pos.y = y; dirty = true; } }, {passive:false});
  host.querySelectorAll(".wpad button").forEach(b => { const k = b.dataset.k, on = e => { e.preventDefault(); moving[k] = true; }, off = () => moving[k] = false; b.addEventListener("pointerdown", on); for (const n of ["pointerup", "pointerleave", "pointercancel"]) b.addEventListener(n, off); b.addEventListener("contextmenu", e => e.preventDefault()); });
  q(".wyears input").oninput = e => setYear(+e.target.value); host.querySelectorAll(".wyears button").forEach(b => b.onclick = () => setYear(+b.dataset.y)); host.querySelectorAll(".wtime button").forEach(b => b.onclick = () => { tm = b.dataset.t; light(); });
  q(".wsnow").onclick = () => { snow = !snow; light(); }; q(".wsound").onclick = async e => { sound = !sound; e.currentTarget.classList.toggle("on", sound); e.currentTarget.setAttribute("aria-pressed", sound); if (opt.sound) sound ? opt.sound.start("street") : opt.sound.stop(); };
  q(".wback").onclick = () => close(); q(".wmove").onclick = () => { close(true); opt.move(); };
  q(".wwhere b").textContent = D.label || "Your block"; q(".wwhere span").textContent = D.area || "";
  function close(quiet){ if (dead) return; dead = true; opt.sound && opt.sound.stop(); removeEventListener("keydown", kd, true); removeEventListener("keyup", ku, true); removeEventListener("blur", blur); ro.disconnect(); scene.traverse(o => { o.geometry && o.geometry.dispose(); }); R.dispose(); R.forceContextLoss && R.forceContextLoss(); host.remove(); document.body.classList.remove("walking"); if (!quiet && back && back.focus) back.focus(); opt.closed && opt.closed(quiet); }
  const ro = new ResizeObserver(size); ro.observe(host); size(); light(); setYear(year, true); requestAnimationFrame(frame); cv.focus({preventScroll:true, focusVisible:false});
  if (!reduce && opt.reveal && D.nw.length){ setYear(0, true); setTimeout(() => !dead && setYear(15), 1500); }
  return {close, setYear, get yaw(){ return yaw; }, setTime:t => { tm = t; light(); }, setSnow:s => { snow = s; light(); }, pos, look:(y, p) => { yaw = y; pit = p; dirty = true; }, info:() => ({draws:R.info.render.calls, tris:R.info.render.triangles, trees:T.length, cars:CR.length, lamps:LP.length, live:live.length, slow}), go:(x, y, h) => { pos.x = x; pos.y = y; if (h) pos.h = h; shade(); }};
}
