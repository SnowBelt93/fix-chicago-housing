/* Walk your block (Dec. 2026): the housing tool's city at street level, today and with your plan built.
   openWalk(D, opt) gets plain data from walkData() in housing/index.html (real footprints, heights, streets and years built;
   the plan's own new buildings and the year each goes up) and draws it with three.js. Small homes carry their real wall material,
   house type and roof from the County Assessor (b/walls.wasm). What isn't in the data is illustrative and says so on screen: exact
   colors, windows, doors, trees, parked cars, street lamps.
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
    if (st > 4.5 && st < 5.5){ if (v < H / fl + .1) st = 0.; else { st = 1.; base = mix(vec3(dot(base, vec3(.33))), vec3(.62, .6, .55), .8); } }   // brick below, siding above
    float bv = v < 0. ? 0. : v, du = fwidth(u) + .001, dv = fwidth(v) + .001;
    if (st < .5){ float r = floor(v / .075), a = step(.92, fract(v / .075)) + step(.965, fract(u / .21 + .5 * mod(r, 2.))); base *= 1. - .16 * min(a, 1.) * clamp(1. - dv * 18., 0., 1.); base *= .86 + .28 * h1(floor(u / .21 + .5 * mod(r, 2.)), r) * (1. - far) + .14 * far; }
    else if (st > .5 && st < 1.5) base *= 1. - .13 * step(.88, fract(v / .13)) * clamp(1. - dv * 9., 0., 1.);
    else if (st > 3.5){ float r = floor(v / .42), a = step(.96, fract(v / .42)) + step(.985, fract(u / .8 + .5 * mod(r, 2.))); base *= (1. - .2 * min(a, 1.) * clamp(1. - dv * 4., 0., 1.)) * (.95 + .09 * h1(floor(u / .8 + .5 * mod(r, 2.)), r)); }
    base *= .9 + .13 * h1(floor(u * .45), floor(v * .35) + seed) * .5 + .06 * smoothstep(0., 1.4, v);                    // weathering, darker near the ground
    float shop = step(9.5, front), fr = front > .5 ? 1. : 0., fh = H / fl, g0 = 0.;
    float by = step(.55, front) * step(front, .65), mg = mix(.35, .1, by), bay = st > 1.5 && st < 2.5 ? 2.5 : (fr > .5 ? 2.15 : 3.9), n = max(1., floor((W - 2. * mg) / bay)), bw = (W - 2. * mg) / n, iu = floor((u - mg) / bw), fu = (fract((u - mg) / bw)) * bw, iv = floor(v / fh), fv = v - iv * fh;
    float inW = step(mg, u) * step(u, W - mg), glass = 0., frame = 0., lit = 0.;
    if (st > 2.5 && st < 3.5){                                          // garages and sheds: one door on the front
      if (fr > .5 && W > 3.){ float d = box(u, W * .5 - min(2.3, W * .36), W * .5 + min(2.3, W * .36), du) * box(v, 0., min(2.3, H * .8), dv); base = mix(base, vec3(.86, .85, .82) * (1. - .12 * step(.93, fract(v / .52))), d); } }
    else {
      float modern = st > 1.5 && st < 2.5 ? 1. : 0., ww = modern > .5 ? bw * .72 : min(1.02, bw * mix(.48, .74, by)), y0 = modern > .5 ? .45 : .78, y1 = min(fh - .35, modern > .5 ? 2.75 : 2.52);
      float skip = fr < .5 ? step(.55, h1(iu + 3., seed + iv * .0)) : 0., x0 = (bw - ww) * .5;
      if (shop > .5 && iv < .5){                                        // shop windows with a sign band over them
        float sg = box(v, fh - .95, fh - .25, dv); float sk = h1(seed, 7.); vec3 sc = sk < .3 ? vec3(.028) : sk < .45 ? vec3(.02, .055, .035) : sk < .58 ? vec3(.14, .022, .02) : sk < .7 ? vec3(.018, .035, .085) : sk < .85 ? vec3(.5, .48, .43) : vec3(.12, .1, .085); base = mix(base, sc, sg); 
        glass = box(fu, .12, bw - .12, du) * box(v, .55, fh - 1.05, dv) * inW; frame = box(v, .45, fh - .95, dv) * inW - glass; lit = 1.; 
        base = mix(base, vec3(.16, .17, .19), clamp(frame, 0., 1.) * .85);
      } else if (iv < fl && v > 0.){
        float a = box(fu, x0, x0 + ww, du) * box(fv, y0, y1, dv) * inW * (1. - skip);
        float fw = .05; glass = box(fu, x0 + fw, x0 + ww - fw, du) * box(fv, y0 + fw, y1 - fw, dv) * inW * (1. - skip);
        float mid = modern > .5 ? box(fu, bw * .5 - .03, bw * .5 + .03, du) : box(fv, (y0 + y1) * .5 - .035, (y0 + y1) * .5 + .035, dv); glass *= 1. - mid;
        float wk = h1(seed, 4.); vec3 fc = modern > .5 ? vec3(.045, .048, .055) : wk < .5 ? vec3(.72, .71, .68) : wk < .8 ? vec3(.055, .045, .04) : vec3(.4, .37, .3); base = mix(base, fc, a);
        float open_ = inW * (1. - skip) * (1. - modern) * (st > .5 && st < 1.5 ? 0. : 1.), sill = box(fu, x0 - .08, x0 + ww + .08, du) * box(fv, y0 - .11, y0, dv) * open_, lin = box(fu, x0 - .06, x0 + ww + .06, du) * box(fv, y1, y1 + .19, dv) * open_; base = mix(base, vec3(.5, .47, .41), sill * .9); base = h1(seed, 5.) < .45 ? mix(base, vec3(.5, .47, .41), lin * .85) : base * (1. - .22 * lin);   // stone sill, stone or brick lintel
        float trim = st > .5 && st < 1.5 ? box(fu, x0 - .1, x0 + ww + .1, du) * box(fv, y0 - .1, y1 + .12, dv) * inW * (1. - skip) * (1. - a) : 0.; base = mix(base, vec3(.78, .77, .74), trim);
        lit = step(h1(iu * 3.1 + iv * 17.7, seed), .52);
        if (fr > .5 && by < .5 && iv < .5 && front < 9.5 && iu == floor(h1(seed, 2.) * n) ){   // the front door
          float d = box(fu, bw * .5 - .52, bw * .5 + .52, du) * box(v, 0., 2.25, dv), dg = box(fu, bw * .5 - .3, bw * .5 + .3, du) * box(v, 1.1, 1.95, dv);
          float dk = h1(seed, 9.); vec3 dc = dk < .25 ? vec3(.23, .05, .04) : dk < .45 ? vec3(.05, .11, .08) : dk < .65 ? vec3(.05, .08, .15) : dk < .85 ? vec3(.17, .09, .05) : vec3(.04, .04, .045); base = mix(base, dc, d); glass = mix(glass, dg, d); lit = mix(lit, 1., d); } }
      if (fr > .5 && modern < .5){ float ck = h1(seed, 6.), c0 = ck < .5 ? H - .12 : H - .34; if (st < .5 || st > 3.5){ float co = box(v, c0, H + 2., dv); base = mix(base, ck < .5 ? vec3(.44, .42, .37) : ck < .75 ? vec3(.12, .1, .085) : vec3(.36, .33, .27), step(H + .44, v + .0) > .5 || ck >= .5 ? co * .85 : 0.); base *= 1. - .35 * box(v, c0 - .16, c0, dv) * step(.5, ck); float bs = (1. - smoothstep(.62, .66, v)) * step(.35, h1(seed, 8.)); base = mix(base, vec3(.42, .4, .36), bs * .8 * (1. - glass)); } }
      if (modern > .5) base *= 1. - .16 * box(fv, 0., .28, dv);
      vec3 vd = normalize(vP - cameraPosition), rf = reflect(vd, normalize(vec3(vN.x, 0., vN.z) + .0001)); vec3 gc = mix(vec3(.018, .022, .028), uSky * .8, clamp(.06 + .5 * rf.y + .1 * h1(iu, iv + seed), .03, .55));
      float bl = h1(iu * 1.7 + seed, iv * 3.1), bh = mix(y1, y0, bl < .25 ? 0. : bl < .6 ? .5 * h1(iv, iu + seed) + .12 : .9 * h1(iv, iu + seed)); if (shop < .5 || iv > .5) gc = mix(gc, vec3(.4, .38, .33) * (.7 + .3 * h1(iu, seed)), step(bh, fv) * step(.25, bl) * .55);   // blinds and curtains
      gc *= shop > .5 && iv < .5 ? .75 : 1. - .5 * smoothstep(y1 - .32, y1 - .06, fv) * (1. - modern) - .28 * (1. - smoothstep(x0, x0 + .16, fu)) * (1. - modern);   // the wall's own shadow on the glass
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
function snowMat(color, amt, o = {}, kind = 0){   // kind 1 asphalt, 2 sidewalk, 3 grass
  const m = new THREE.MeshLambertMaterial({color, ...o}); const a = {value:amt}; m.customProgramCacheKey = () => "snow" + kind;
  m.onBeforeCompile = s => { s.uniforms.uSnow = U.uSnow; s.uniforms.uA = a;
    s.vertexShader = s.vertexShader.replace("#include <common>", "#include <common>\nvarying vec3 vP;").replace("#include <begin_vertex>", "#include <begin_vertex>\nvP = (modelMatrix * vec4(position, 1.)).xyz;");
    s.fragmentShader = s.fragmentShader.replace("#include <common>", "#include <common>\nvarying vec3 vP; uniform float uSnow; uniform float uA; float hs(vec2 p){ return fract(sin(dot(p, vec2(12.9898, 78.233))) * 43758.5453); } float ns(vec2 p){ vec2 i = floor(p), f = fract(p); f = f * f * (3. - 2. * f); return mix(mix(hs(i), hs(i + vec2(1., 0.)), f.x), mix(hs(i + vec2(0., 1.)), hs(i + 1.), f.x), f.y); }")
      .replace("#include <color_fragment>", `#include <color_fragment>\n{ float n = ns(vP.xz * .35) * .6 + ns(vP.xz * 1.7) * .4; diffuseColor.rgb *= .88 + .2 * n; float nr = clamp(1. - distance(vP, cameraPosition) / 45., 0., 1.); ${["", "{ vec2 c = floor(vP.xz / vec2(5.5, 3.2)); float pt = step(.86, hs(c)); diffuseColor.rgb *= 1. - .2 * pt * (.5 + hs(c + 3.)); diffuseColor.rgb *= 1. + (hs(floor(vP.xz * 55.)) - .5) * .35 * nr; float ck = abs(ns(vP.xz * .55) - .5) + abs(ns(vP.xz * 2.1) - .5) * .25; diffuseColor.rgb *= 1. - .5 * (1. - smoothstep(.0, .012, ck)) * nr; }", "{ vec2 j = abs(fract(vP.xz / 1.52) - .5); float jl = smoothstep(.487, .496, max(j.x, j.y)); diffuseColor.rgb *= 1. - .3 * jl * nr; diffuseColor.rgb *= .94 + .12 * hs(floor(vP.xz / 1.52)); diffuseColor.rgb *= 1. + (hs(floor(vP.xz * 70.)) - .5) * .12 * nr; }", "diffuseColor.rgb *= .8 + .4 * hs(floor(vP.xz * 26.)) * nr + .2 * (1. - nr);"][kind]} diffuseColor.rgb = mix(diffuseColor.rgb, vec3(.92, .945, .985), uSnow * smoothstep(1. - uA, 1.15 - uA * .6, n + .25)); }`); };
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
const BR = {old:["#7c4a3d", "#6f4338", "#855749", "#8d6152", "#6a453b", "#94705b"], bung:["#7d5a48", "#8f6f55", "#a08463", "#6b4a3e", "#84604c", "#9a7a5c"], mid:["#b29a7c", "#a78c70", "#bba88c", "#a57f6b", "#9d8a75", "#8c6656"], late:["#84594a", "#7a5144", "#9b7c66", "#8a6a5a", "#a08c78", "#6e5247"]};
for (const k in BR) BR[k] = BR[k].map(C);
const brick = b => { const y = b.y || (b.fresh ? 2030 : 1915), L = y < 1916 ? BR.old : y < 1942 ? BR.bung : y < 1980 ? BR.mid : BR.late; return L[Math.floor(rnd(b.id, 5) * L.length)]; };   // brick by era: pressed red, bungalow tans and browns, postwar blond
const STONE = ["#a8a296", "#9a968a", "#b3ac9d"].map(C), SIDE = ["#d3d5d2", "#bcc3c4", "#d6cfbe", "#a9b2a4", "#c6b8a7", "#98a3ab", "#8d8a80", "#c9c7bd"].map(C), STUC = ["#cfc6b4", "#c4b8a2", "#d5d0c4"].map(C),
  COMMON = ["#a98a74", "#9f7f6a", "#b09683"].map(C), PANEL = ["#7d8186", "#4d5257", "#a29e95", "#84594a", "#bdbbb5", "#6a5a4c"].map(C), ROOF = C("#8d8f92"), SHINGLE = ["#554e4a", "#4b4e53", "#64574d"].map(C);
/* what a building looks like: from its real height, homes, year and Assessor class; the rest is a fixed draw per building */
function styleOf(b){
  const r = rnd(b.id, 11), fl = Math.max(1, Math.round(b.h / 3.5)), y = b.y || (b.fresh ? 2030 : 1925);
  if (b.fresh) return {st: fl > 5 ? 2 : (r < .55 ? 0 : 2), col: fl > 5 ? PANEL[Math.floor(r * 6)] : r < .55 ? brick(b) : PANEL[Math.floor(r * 6)], fl};
  if (b.shed) return {st:3, col: r < .5 ? COMMON[0] : SIDE[Math.floor(rnd(b.id, 3) * SIDE.length)], fl:1};
  const sd = SIDE[Math.floor(rnd(b.id, 3) * SIDE.length)];
  if (b.w && fl < 6){   // the Assessor's record: 1 masonry, 2 frame, 3 brick below and frame above, 4 stucco
    if (b.w === 2) return {st:1, col:sd, fl}; if (b.w === 3) return {st: fl > 1 ? 5 : 0, col:brick(b), fl}; if (b.w === 4) return {st:6, col:STUC[b.id % 3], fl};
    return b.u >= 2 && fl >= 2 && fl <= 4 && y < 1918 && r < .3 ? {st:4, col:STONE[Math.floor(rnd(b.id, 3) * 3)], fl} : {st:0, col:brick(b), fl}; }
  if (fl >= 9 || (y >= 1960 && fl >= 5)) return {st:2, col:PANEL[Math.floor(r * 6)], fl};
  if (y >= 2000) return {st: r < .6 ? 0 : 2, col: r < .6 ? brick(b) : PANEL[Math.floor(r * 6)], fl};
  if (b.u >= 1 && b.u <= 2 && fl <= 2 && y < 1912 && r < .6) return {st:1, col:SIDE[Math.floor(rnd(b.id, 3) * SIDE.length)], fl};
  if (b.u >= 2 && fl >= 2 && fl <= 4 && y < 1925 && r < .32) return {st:4, col:STONE[Math.floor(rnd(b.id, 3) * 3)], fl};
  return {st:0, col:brick(b), fl};
}
function addBuilding(M, b, front){   // walls + roof into M; front(x0, y0, x1, y1, nx, ny) -> 0 side, 1 faces a street, 10 shopfront
  let P = b.p; if (area2(P) < 0) P = P.slice().reverse(); const S = styleOf(b), H = b.h, box = obb(P), rect = Math.abs(area2(P)) / 2 / ((box.b - box.a) * (box.d - box.c));
  const small = !b.fresh && b.u >= 1 && b.u <= 2 && S.fl <= 2 && rect > .72 && Math.min(box.b - box.a, box.d - box.c) < 13 && Math.min(box.b - box.a, box.d - box.c) > 4;
  const pitched = b.rf ? b.rf === 1 && rect > .6 && S.fl <= 3 && Math.min(box.b - box.a, box.d - box.c) < 16 : small && (S.st === 1 || (b.y || 1925) > 1908), par = pitched || b.shed ? 0 : S.fl > 5 ? 1 : .5, top = H + par;
  for (let i = 0; i < P.length; i++){ const p = P[i], q = P[(i + 1) % P.length], dx = q[0] - p[0], dy = q[1] - p[1], L = Math.hypot(dx, dy); if (L < .12) continue;
    const nx = dy / L, ny = -dx / L, f = front ? front(p[0], p[1], q[0], q[1], nx, ny, b) : 1, side = !f && (S.st === 0 || S.st === 4), col = side ? COMMON[Math.floor(rnd(b.id, 21) * 3)] : S.col, st = side ? 0 : S.st;
    const v = (x, y, h) => [x, h, -y], s = [st, b.id % 997, f, S.fl], k = L; 
    M.quad(v(p[0], p[1], 0), v(q[0], q[1], 0), v(q[0], q[1], top), v(p[0], p[1], top), [nx, 0, -ny], col, [[0, 0, k, H], [k, 0, k, H], [k, top, k, H], [0, top, k, H]], s); }
  if (pitched){   // bungalows and cottages: a hip or gable roof over the rectangle around the footprint
    const lu = box.b - box.a, lv = box.d - box.c, along = lu >= lv, w = along ? lv : lu, l = along ? lu : lv, e = .45, rh = w * (S.st === 1 || b.ty === 2 ? .46 : .3), hip = S.st === 1 ? 0 : w * .5, sc = SHINGLE[b.id % 3], A = (u, v, h) => { const [x, y] = along ? box.at(box.a + u, box.c + v) : box.at(box.a + v, box.c + u); return [x, h, -y]; };
    const a = A(-e, -e, H), c = A(l + e, -e, H), d = A(l + e, w + e, H), g = A(-e, w + e, H), r0 = A(hip ? hip : -e, w / 2, H + rh), r1 = A(hip ? l - hip : l + e, w / 2, H + rh);
    const N = (p, q, r) => { const n = new THREE.Vector3(q[0] - p[0], q[1] - p[1], q[2] - p[2]).cross(new THREE.Vector3(r[0] - p[0], r[1] - p[1], r[2] - p[2])).normalize(); return n.y < 0 ? [[-n.x, -n.y, -n.z], 1] : [[n.x, n.y, n.z], 0]; };
    const T = (p, q, r) => { const [n, fl] = N(p, q, r); fl ? M.tri(p, r, q, n, sc, null, [0, 0, 0, 0]) : M.tri(p, q, r, n, sc, null, [0, 0, 0, 0]); };
    T(a, c, r1); T(a, r1, r0); T(d, g, r0); T(d, r0, r1); { const so = C("#8f8a80"), y = [0, -1, 0]; M.tri(a, d, c, y, so, null, [3, 0, 0, 1]); M.tri(a, c, d, y, so, null, [3, 0, 0, 1]); M.tri(a, g, d, y, so, null, [3, 0, 0, 1]); M.tri(a, d, g, y, so, null, [3, 0, 0, 1]); }   // the underside of the eaves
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
    <div class="wfoot"><a class="wreal" target="_blank" rel="noopener" href="https://www.google.com/maps">See this block in Google Street View ›</a><details class="wabout"><summary>What's real here</summary><p>Real buildings, heights and streets, plus your plan's new buildings. Which lots build is a random draw, not a prediction. Small homes have their real wall material and roof type (Cook County Assessor). Colors, windows, trees and cars are illustrative.</p></details><span class="wfan">Not affiliated with the City of Chicago.</span></div></div>
  <div class="wpad" role="group" aria-label="Walk"><button type="button" data-k="up" aria-label="Walk forward"><svg viewBox="0 0 20 20" aria-hidden="true"><path d="M4 13l6-6 6 6"/></svg></button><button type="button" data-k="down" aria-label="Walk back"><svg viewBox="0 0 20 20" aria-hidden="true"><path d="M4 7l6 6 6-6"/></svg></button></div>
  <div class="whint"></div>`;
  const q = s => host.querySelector(s), cv = q("canvas"), tags = q(".wtags"), phone = matchMedia("(max-width:859px)").matches, touch = matchMedia("(pointer:coarse)").matches;
  document.body.appendChild(host); document.body.classList.add("walking"); const back = document.activeElement;
  let R; try { R = new THREE.WebGLRenderer({canvas:cv, antialias:true, powerPreference:"high-performance"}); } catch (e){ host.remove(); document.body.classList.remove("walking"); opt.fail && opt.fail(); return null; }
  R.setPixelRatio(Math.min(devicePixelRatio || 1, phone ? 1.6 : 2)); R.shadowMap.enabled = true; R.shadowMap.type = THREE.PCFSoftShadowMap; R.shadowMap.autoUpdate = false; R.toneMapping = THREE.AgXToneMapping; R.toneMappingExposure = 1.12;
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
  const urban = D.b.length && D.b.reduce((t, b) => t + b.h, 0) / D.b.length > 22, lawn = snowMat(urban ? "#a19e96" : "#7d8460", .95, {}, urban ? 2 : 3), walkM = snowMat("#a9a69d", .62, {}, 2), roadM = snowMat("#55575a", .3, {}, 1), park = snowMat(urban ? "#a9a69d" : "#6f7d52", .95, {}, urban ? 2 : 3);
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
  const leafT = (() => { const c = document.createElement("canvas"); c.width = c.height = 256; const x = c.getContext("2d"); for (let i = 0; i < 230; i++){ const a = rnd(i, 1) * 6.283, d = Math.sqrt(rnd(i, 2)) * 108, g = .55 + rnd(i, 3) * .45; x.save(); x.translate(128 + Math.cos(a) * d, 128 + Math.sin(a) * d); x.rotate(rnd(i, 4) * 6.283); x.fillStyle = `rgb(${Math.round(255 * g)},${Math.round(255 * g)},${Math.round(255 * g)})`; x.beginPath(); x.ellipse(0, 0, 11, 5.5, 0, 0, 6.283); x.fill(); x.restore(); } const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 4; return t; })();
  const leafG = (() => { const p = [], n = [], uv = [], N = phone ? 46 : 78; for (let i = 0; i < N; i++){ const a = rnd(i, 21) * 6.283, h = rnd(i, 22) * 2 - 1, k = Math.cbrt(.25 + .75 * rnd(i, 23)), q = Math.sqrt(1 - h * h), o = new THREE.Vector3(Math.cos(a) * q * 2.05 * k, h * 1.75 * k, Math.sin(a) * q * 2.05 * k), nn = o.clone().multiplyScalar(1).add(new THREE.Vector3(0, .9, 0)).normalize(), e = new THREE.Euler(rnd(i, 24) * 6.28, rnd(i, 25) * 6.28, rnd(i, 26) * 6.28), s = .85 + rnd(i, 27) * .5;
      const V = [[-1, -1], [1, -1], [1, 1], [-1, 1]].map(([x, y]) => new THREE.Vector3(x * s, y * s, 0).applyEuler(e).add(o).add(new THREE.Vector3(0, 5.35, 0))), T2 = [[0, 0], [1, 0], [1, 1], [0, 1]]; for (const j of [0, 1, 2, 0, 2, 3]){ p.push(V[j].x, V[j].y, V[j].z); n.push(nn.x, nn.y, nn.z); uv.push(...T2[j]); } }
    const g = new THREE.BufferGeometry(); g.setAttribute("position", new THREE.BufferAttribute(new Float32Array(p), 3)); g.setAttribute("normal", new THREE.BufferAttribute(new Float32Array(n), 3)); g.setAttribute("uv", new THREE.BufferAttribute(new Float32Array(uv), 2)); return g; })();
  const leafM = new THREE.MeshLambertMaterial({map:leafT, alphaTest:.42, side:THREE.DoubleSide}); leafM.onBeforeCompile = s => { s.fragmentShader = s.fragmentShader.replace("#include <normal_fragment_begin>", "vec3 normal = normalize(vNormal); vec3 nonPerturbedNormal = normal;"); };   // both faces of a leaf take the crown's own light
  const LC = ["#5c7a38", "#6b8740", "#4f6d33", "#76904a"].map(C);
  const place = t => ({x:t[0], z:-t[1], a:t[3] * 6.28, s:t[2]}); let leaves = null; if (T.length){ inst(merge(br), VC, T, place); leaves = inst(leafG, leafM, T, t => ({...place(t), c:LC[Math.floor(t[3] * 97) % 4]})); }
  const lampG = merge([[new THREE.CylinderGeometry(.06, .1, 7.2, 8).translate(0, 3.6, 0), "#4a4f55"], [bx(1.7, .07, .07, .85, 7.15, 0), "#4a4f55"], [bx(.55, .1, .22, 1.75, 7.1, 0), "#5a5f66"]]);
  if (LP.length) inst(lampG, VC, LP, l => ({x:l[0], z:-l[1], a:Math.atan2(l[1 + 2], l[2]) - Math.PI / 2}));
  const glowT = (() => { const c = document.createElement("canvas"); c.width = c.height = 64; const x = c.getContext("2d"), g = x.createRadialGradient(32, 32, 0, 32, 32, 32); g.addColorStop(0, "rgba(255,226,170,1)"); g.addColorStop(.35, "rgba(255,205,130,.42)"); g.addColorStop(1, "rgba(255,190,110,0)"); x.fillStyle = g; x.fillRect(0, 0, 64, 64); return new THREE.CanvasTexture(c); })();
  const flakeT = (() => { const c = document.createElement("canvas"); c.width = c.height = 32; const x = c.getContext("2d"), g = x.createRadialGradient(16, 16, 0, 16, 16, 16); g.addColorStop(0, "rgba(255,255,255,1)"); g.addColorStop(.5, "rgba(255,255,255,.75)"); g.addColorStop(1, "rgba(255,255,255,0)"); x.fillStyle = g; x.fillRect(0, 0, 32, 32); return new THREE.CanvasTexture(c); })();
  const poolM = new THREE.MeshBasicMaterial({map:glowT, color:"#ffb45e", transparent:true, depthWrite:false, blending:THREE.AdditiveBlending, opacity:0, fog:false}), bulbM = new THREE.PointsMaterial({map:glowT, color:"#ffc67a", size:2.6, transparent:true, depthWrite:false, blending:THREE.AdditiveBlending, opacity:0, fog:false});
  let pools = null, bulbs = null; if (LP.length){ const tip = l => { const a = Math.atan2(l[3], l[2]) - Math.PI / 2; return [l[0] + Math.cos(a) * 1.75, l[1] + Math.sin(a) * 1.75]; }; pools = inst(new THREE.PlaneGeometry(17, 17).rotateX(-Math.PI / 2), poolM, LP, l => { const [x, y] = tip(l); return {x, z:-y, y:.09}; }, false); pools.receiveShadow = false;
    const g = new THREE.BufferGeometry(); g.setAttribute("position", new THREE.BufferAttribute(new Float32Array(LP.flatMap(l => { const [x, y] = tip(l); return [x, 7, -y]; })), 3)); bulbs = new THREE.Points(g, bulbM); bulbs.frustumCulled = false; scene.add(bulbs); }
  const prof = (P, w, z = 0) => { const h = new THREE.Shape(); P.forEach(([x, y], i) => i ? h.lineTo(x, y) : h.moveTo(x, y)); return new THREE.ExtrudeGeometry(h, {depth:w, bevelEnabled:true, bevelThickness:.05, bevelSize:.05, bevelSegments:2, steps:1}).translate(0, 0, -w / 2 + z); };
  const wheel = [[-1.32, .8], [1.36, .8], [-1.32, -.8], [1.36, -.8]].flatMap(([x, z]) => [[new THREE.CylinderGeometry(.32, .32, .2, 14).rotateX(Math.PI / 2).translate(x, .32, z), "#1a1c1f"], [new THREE.CylinderGeometry(.17, .17, .215, 8).rotateX(Math.PI / 2).translate(x, .32, z), "#a9aeb3"]]);
  const curve = (P, w, bv) => { const h = new THREE.Shape(new THREE.SplineCurve(P.map(q => new THREE.Vector2(...q))).getPoints(P.length * (phone ? 2 : 4))); return new THREE.ExtrudeGeometry(h, {depth:w - 2 * bv, bevelEnabled:true, bevelThickness:bv, bevelSize:bv, bevelSegments:phone ? 1 : 3, steps:1}).translate(0, 0, -w / 2 + bv); }, smooth = g => {   // round the bodywork: share normals between faces that meet at a shallow angle
    const p = g.attributes.position, n = g.attributes.normal, H = new Map(), k = i => Math.round(p.getX(i) * 200) + "," + Math.round(p.getY(i) * 200) + "," + Math.round(p.getZ(i) * 200), N = n.array.slice(); for (let i = 0; i < p.count; i++){ const q = k(i); (H.get(q) || H.set(q, []).get(q)).push(i); }
    for (const L of H.values()) for (const i of L){ let x = 0, y = 0, z = 0; for (const j of L){ const d = N[3 * i] * N[3 * j] + N[3 * i + 1] * N[3 * j + 1] + N[3 * i + 2] * N[3 * j + 2]; if (d > .55){ x += N[3 * j]; y += N[3 * j + 1]; z += N[3 * j + 2]; } } const l = Math.hypot(x, y, z) || 1; n.setXYZ(i, x / l, y / l, z / l); } return g; };
  const lowG = smooth(curve([[-2.05, .34], [0, .27], [2.02, .34], [2.14, .55], [2.02, .74], [1.1, .87], [0, .9], [-1.5, .93], [-2.06, .86], [-2.16, .6], [-2.05, .34]], 1.76, .09)), cabG = smooth(curve([[-1.72, .86], [.98, .84], [.2, 1.36], [-.35, 1.43], [-1.05, 1.36], [-1.72, .86]], 1.5, .1)), roofG = smooth(curve([[-1.02, 1.36], [-.35, 1.4], [.16, 1.36], [-.35, 1.5], [-1.02, 1.36]], 1.3, .05).translate(0, .06, 0));
  const carBody = merge([[lowG, "#ffffff"], [roofG, "#ffffff"], ...[-.62, .62].map(z => [bx(.07, .5, .05, -.42, 1.12, z * 1.14), "#ffffff"])]);
  const carDark = merge([[cabG, "#11151a"], [bx(4.05, .1, 1.7, 0, .27, 0), "#141517"], ...wheel, ...[.6, -.6].flatMap(z => [[bx(.05, .11, .36, 2.17, .63, z), "#dfe3e6"], [bx(.05, .13, .3, -2.17, .73, z), "#7a1512"]]), [bx(.04, .14, .32, -2.25, .55, 0), "#c9ccd0"]]), carTop = merge([[bx(1.32, .03, 1.3, -.36, 1.49, 0), "#ffffff"], [bx(.9, .03, 1.5, 1.5, .9, 0).rotateZ(-.06), "#ffffff"]]);
  if (CR.length){ const cs = inst(new THREE.PlaneGeometry(5, 2.5).rotateX(-Math.PI / 2), new THREE.MeshBasicMaterial({map:(() => { const c = document.createElement("canvas"); c.width = 64; c.height = 32; const x = c.getContext("2d"), g = x.createRadialGradient(32, 16, 4, 32, 16, 30); g.addColorStop(0, "rgba(0,0,0,.75)"); g.addColorStop(.55, "rgba(0,0,0,.5)"); g.addColorStop(1, "rgba(0,0,0,0)"); x.fillStyle = g; x.fillRect(0, 0, 64, 32); return new THREE.CanvasTexture(c); })(), transparent:true, depthWrite:false}), CR, c => ({x:c[0], y:.062, z:-c[1], a:c[2]}), false); cs.renderOrder = 1; }
  if (CR.length){ const cols = ["#c9ccce", "#1c1f23", "#84898e", "#26384f", "#6b211d", "#dcdcd8", "#3f4449", "#15171a"].map(C), pc = c => ({x:c[0], z:-c[1], a:c[2], c:cols[Math.floor(c[3] * 8)]}); inst(carBody, VC, CR, pc); inst(carDark, VC, CR, c => ({...pc(c), c:null})); carTopI = inst(carTop, snowMat("#ffffff", 1.4), CR, c => ({...pc(c), c:null})); carTopI.visible = false; }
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
  const TIMES = {day:{az:205, el:40, s:4.6, sc:"#fff0d6", h:1.7, hs:"#e4eefb", hg:"#a59d8a", a:"#3b7fd0", b:"#d9e8f6", fog:"#d3dfea", n:0, ex:1.32}, eve:{az:248, el:13, s:4.4, sc:"#ffb068", h:1.45, hs:"#cdd3ea", hg:"#8d7a6c", a:"#6884b8", b:"#ffd2a4", fog:"#e8c6ab", n:.42, ex:1.3}, night:{az:150, el:42, s:.6, sc:"#a9bdea", h:.95, hs:"#8593b8", hg:"#3a3936", a:"#0d1730", b:"#33456b", fog:"#2a385a", n:1, ex:1.45}};
  let tm = opt.time || "day", snow = !!opt.snow, sound = false;
  function light(){ const t = TIMES[tm], a = t.az * Math.PI / 180, e = t.el * Math.PI / 180, d = new THREE.Vector3(Math.sin(a) * Math.cos(e), Math.sin(e), -Math.cos(a) * Math.cos(e)); sun.userData.d = d; sun.color.set(t.sc); sun.intensity = t.s * (snow ? .82 : 1); hemi.color.set(t.hs); hemi.groundColor.set(snow ? "#b9c3d2" : t.hg); hemi.intensity = t.h * (snow ? 1.35 : 1);
    skyU.a.value.set(t.a); skyU.b.value.set(t.b); if (snow && tm !== "night"){ skyU.a.value.lerp(C("#aab6c5"), .72); skyU.b.value.lerp(C("#dde3ea"), .6); } skyU.sd.value.copy(d); skyU.sc.value.set(t.sc).multiplyScalar(tm === "night" ? .25 : snow ? .3 : 1); skyU.stars.value = tm === "night" && !snow ? 1 : 0;
    scene.fog.color.set(t.fog); if (snow && tm !== "night") scene.fog.color.lerp(C("#d9e0e8"), .6); scene.fog.near = snow ? 60 : 170; scene.fog.far = snow ? 900 : 3600; R.toneMappingExposure = t.ex; U.uNight.value = t.n; U.uSnow.value = snow ? 1 : 0; U.uSky.value.set(t.b).lerp(C(t.a), .35); 
    poolM.opacity = tm === "night" ? .5 : tm === "eve" ? .14 : 0; bulbM.opacity = tm === "night" ? .95 : tm === "eve" ? .5 : 0; if (leaves) leaves.visible = !snow && !D.winter; if (carTopI) carTopI.visible = snow; fl.visible = snow && !reduce; shade();
    host.querySelectorAll(".wtime button").forEach(b => { b.classList.toggle("on", b.dataset.t === tm); b.setAttribute("aria-pressed", b.dataset.t === tm); }); const s = q(".wsnow"); s.classList.toggle("on", snow); s.setAttribute("aria-pressed", snow); }
  let shX = 1e9, shY = 1e9; function shade(){ const d = sun.userData.d; shX = pos.x; shY = pos.y; sun.target.position.set(pos.x, 0, -pos.y); sun.position.copy(sun.target.position).addScaledVector(d, 420); sun.target.updateMatrixWorld(); R.shadowMap.needsUpdate = true; dirty = true; }

  /* ---------- you ---------- */
  const pos = {x:0, y:0, h:1.68}; let yaw = 0, pit = .06, year = D.year, dirty = true, dead = false, moving = {}, goTo = null, anim = 0;
  (() => {   // start in the middle of the street, where both sides show, looking at the most changed thing nearby, else down the street
    let [d, s] = segDist(0, 0); if (s){ const dx = s[2] - s[0], dy = s[3] - s[1], L = Math.hypot(dx, dy) || 1, t = Math.max(0, Math.min(1, (-(s[0]) * dx - s[1] * dy) / (L * L))), cx = s[0] + dx * t, cy = s[1] + dy * t, sd = Math.sign(dx * (0 - cy) - dy * (0 - cx)) || 1, o = Math.max(0, ROAD[s[4]] - 4.4); 
      const spots = []; for (const side of [-sd, sd]) for (const w of [0, 8, -8, 16, -16, 26, -26, 40, -40, 58, -58, 80, -80]) spots.push([cx + dx / L * w - dy / L * o * side, cy + dy / L * w + dx / L * o * side]);
      const clear = (p, r) => T.concat(LP, CR).every(t => Math.hypot(t[0] - p[0], t[1] - p[1]) > r), open = p => { for (const m of [1, -1]){ let f = 0; while (f < 30 && !hit(p[0] + dx / L * m * f, p[1] + dy / L * m * f, .3)) f += 1.5; if (f >= 30) return true; } return false; }, ok = spots.filter(p => !hit(p[0], p[1], .7)), p = ok.find(p => clear(p, 3.1) && open(p)) || ok.find(open) || ok[0] || [cx, cy]; pos.x = p[0]; pos.y = p[1]; 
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
  { const o = new ResizeObserver(() => host.style.setProperty("--wb", q(".wbar").offsetHeight + "px")); o.observe(q(".wbar")); }   // the buttons sit just above the card, whatever its height
  { const a = q(".wreal"), set = () => { const la = D.lat + pos.y / 111319.49, lo = D.lon + pos.x / (111319.49 * Math.cos(D.lat * Math.PI / 180)); a.href = `https://www.google.com/maps/@?api=1&map_action=pano&viewpoint=${la.toFixed(6)},${lo.toFixed(6)}&heading=${Math.round(((-yaw * 180 / Math.PI) % 360 + 360) % 360)}`; }; a.addEventListener("pointerdown", set); a.addEventListener("focus", set); set(); }   // the same spot and direction, as photographed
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
