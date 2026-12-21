// Extra checks for the math page: a different random draw, smaller eligibility, the measured rate counted only when homes were added,
// and how big the buildings are. Evaluated inside the simulator like methods_scen.js (methods_run.cjs CHECKS=1).
(() => {
  const R = {}, SALT = {v: 0}, h0 = hash01;
  const computeAll = () => { towerScale = 1; for (const k in AREAS) compute(AREAS[k], true); };
  const reset = () => { for (const k in AREAS){ const A = AREAS[k]; A.tk = null; A.rowC = null; A.boxC = null; } };
  const run = mod => { plan = blankPlan(); plan.g = 3; mod(plan); computeAll(); return Math.round(totals(false).total); };
  const REF = p => { p.tod = 3; p.corr = 2; p.p.build = 1; }, HR = p => { p.tod = 4; }, L6 = p => { p.tod = 2; };
  R.base = {hr: run(HR), ref: run(REF), six: run(L6)};
  // 1. other random draws
  R.draws = [];
  for (let s = 1; s <= 10; s++){ hash01 = (i, salt) => h0(i, salt + 1009 * s); reset(); R.draws.push([run(HR), run(REF)]); }
  hash01 = h0; reset();
  // 2. who gets rebuilt, and how big the new buildings are
  const sizes = mod => { plan = blankPlan(); plan.g = 3; mod(plan); towerScale = 1; for (const k in AREAS){ AREAS[k].sig = null; compute(AREAS[k], false); } const o = {n: 0, big10: 0, homes10: 0, big20: 0, gross: 0, members: 0, from5: 0, fromShop: 0, empty: 0, cr5: 0, crShop: 0, crEmpty: 0, cr: 0};
    for (const k in AREAS){ const A = AREAS[k]; for (const pr of A.projects || []){ o.n++; o.gross += pr.gross; if (pr.gross >= 10){ o.big10++; o.homes10 += pr.gross; } if (pr.gross >= 20) o.big20++;
      const m = pr.members[0], u = m < A.n ? A.un[m] : 0, em = m >= A.n || (A.ext && (A.ext[m] & 64)); o.cr += pr.gross; if (em){ o.empty++; o.crEmpty += pr.gross; } else if (u >= 5){ o.from5++; o.cr5 += pr.gross; } else if (!u){ o.fromShop++; o.crShop += pr.gross; } } }
    return o; };
  R.sizes = {hr: sizes(HR), ref: sizes(REF)};
  // 3. only 1-4 home buildings (what the measured rate covers), shops and empty land
  const ps0 = prepStatic;
  prepStatic = A => { ps0(A); if (A.only4) return; for (let i = 0; i < A.n; i++) if (A.el[i] === 1 && A.un[i] >= 5) A.el[i] = 0; A.only4 = 1; };
  reset(); for (const k in AREAS) AREAS[k].only4 = 0; R.only4 = {hr: run(HR), ref: run(REF)};
  prepStatic = ps0; reset();
  // 4. rebuild rates counted only when homes were added (tools/calibrate_rebuild.py, net-gain column)
  const NET = [0.0024, 0.0040, 0.0197, 0.0381, 0.0425];   // calibrate_rebuild.py, Dec. 21, 2026
  if (NET){ const O = REBUILD_OBS.map(x => x[1]); NET.forEach((v, i) => REBUILD_OBS[i][1] = v); R.net = {hr: run(HR), ref: run(REF)}; O.forEach((v, i) => REBUILD_OBS[i][1] = v); }
  return R;
})()
