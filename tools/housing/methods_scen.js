(() => {
  const R = {};
  const areasOfType = ty => META.areas.filter(m => m.type === ty).map(m => m.num);
  const stats = () => {
    let lots = 0, proj = 0, tower = 0;
    for (const k in AREAS){ const A = AREAS[k], seen = new Set(); tower += A.tower || 0;
      for (const v of A.claimed) if (v >= 0){ lots++; seen.add(v); } proj += seen.size; }
    return {lots, proj, tower};
  };
  const computeAll = () => {
    towerScale = 1; for (const k in AREAS) compute(AREAS[k], true);
    if (plan.tod >= 5 || Object.values(plan.areas).some(v => v >= 5)) for (let pass = 0; pass < 3; pass++){
      let tw = 0; for (const k in AREAS) tw += AREAS[k].tower || 0;
      let next = towerScale; if (tw > TOWER_CAP * 1.01) next = towerScale * TOWER_CAP / tw; if (next === towerScale) break;
      towerScale = next; for (const k in AREAS) compute(AREAS[k], true);
    }
  };
  const run = (mod) => {
    plan = blankPlan(); plan.g = 3; if (mod) mod(plan);
    computeAll(); const t = totals(false), s = stats();
    const r = {total: Math.round(t.total), zone: Math.round(t.parts.zone), parts: Object.fromEntries(Object.entries(t.parts).map(([k, v]) => [k, Math.round(v)])),
      aff: Math.round(t.aff), affReq: Math.round(t.affReq), replaced: Math.round(t.replaced), walk: Math.round(t.walk), touchedPct: +t.touchedPct.toFixed(2),
      sides: t.sides.map(Math.round), projects: s.proj, lots: s.lots, tower: Math.round(s.tower), towerScale: +towerScale.toFixed(3)};
    return r;
  };
  R.meta = {areas: META.areas.length, buildings: Object.values(AREAS).reduce((s, A) => s + A.n, 0), gone: Object.values(AREAS).reduce((s, A) => s + (A.goneN || 0), 0),
    vacantParcels: Object.values(AREAS).reduce((s, A) => s + (A.vk || 0), 0), demandMin: Math.min(...META.areas.map(m => m.demand)), demandMax: Math.max(...META.areas.map(m => m.demand)),
    types: [0, 1, 2].map(t => areasOfType(t).length), aduLots: aduScoped(), vacantPriv: vacantPriv(), needed: needed(), target: target(), growth: gapGrowth(),
    rate: [0.3, 0.38, 0.5, 0.66, 0.8, 1.0, 1.2, 1.4, 2.0, 2.4, 2.5].map(d => [d, +(rebuildRate(d) * 100).toFixed(3)]),
    homes: META.areas.reduce((s, m) => s + (m.homes || 0), 0)};
  R.blank = run();
  R.tod = [1, 2, 3, 4, 5, 6].map(t => run(p => p.tod = t));
  R.metra = [1, 2, 3, 4].map(t => run(p => p.metra = t));
  R.corr = [1, 2, 3, 4].map(t => run(p => p.corr = t));
  R.type = {};
  [[0, [1, 2, 3, 4, 5, 6]], [1, [1, 2, 3, 4]], [2, [1, 2, 3, 4]]].forEach(([ty, lv]) => R.type[ty] = lv.map(t => run(p => areasOfType(ty).forEach(n => p.areas[n] = t))));
  R.rules = {};
  ['build', 'mpls', 'camb', 'comm'].forEach(k => R.rules[k] = run(p => p.p[k] = 1));
  // reference plan: mid-rise near the L, 6-flats on corridors, BUILD Act
  const REF = p => { p.tod = 3; p.corr = 2; p.p.build = 1; };
  R.ref = run(REF);
  R.boost = {};
  ['stair', 'pre', 'permits', 'park', 'small', 'vland', 'mpls', 'camb', 'comm'].forEach(k => R.boost[k] = run(p => { REF(p); p.p[k] = 1; }));
  R.aro = [0, 1, 2, 3].map(a => run(p => { REF(p); p.p.aro = a; }));
  const HR = p => { p.tod = 4; };
  R.hr = run(HR);
  R.aroHR = [0, 1, 2, 3].map(a => run(p => { HR(p); p.p.aro = a; }));
  R.boostHR = {};
  ['stair', 'pre', 'permits', 'park'].forEach(k => R.boostHR[k] = run(p => { HR(p); p.p[k] = 1; }));
  // policies that add homes without changing the map
  R.only = {};
  [['adu', 1], ['lots', 1], ['vac', 1], ['social', 1], ['mega', 1], ['vland', 1]].forEach(([k, v]) => R.only[k] = run(p => p.p[k] = v));
  R.only.str1 = run(p => p.p.str = 1); R.only.str2 = run(p => p.p.str = 2);
  R.only.office = [1, 2, 3].map(v => run(p => p.office = v));
  // supply cuts
  R.cut = {};
  ['down', 'pmin', 'mora', 'rentc', 'xfer'].forEach(k => { R.cut[k] = {alone: run(p => p.p[k] = 1), ref: run(p => { REF(p); p.p[k] = 1; })}; });
  R.cut.all = run(p => ['down', 'pmin', 'mora', 'rentc', 'xfer'].forEach(k => p.p[k] = 1));
  // everything
  R.max = run(p => { p.tod = 6; p.metra = 4; p.corr = 4; p.office = 3; META.areas.forEach(m => p.areas[m.num] = m.type === 0 ? 6 : 4);
    ['build','stair','adu','lots','pre','permits','mpls','camb','small','park','vac','social','comm','mega','vland'].forEach(k => p.p[k] = 1); p.p.str = 2; p.p.aro = 3; });
  // sensitivity on HR and REF
  const sens = (name, set, undo) => { set(); R.sens[name] = {hr: run(HR), ref: run(REF)}; undo(); };
  R.sens = {};
  sens('lift1', () => UPZONE_LIFT = 1.0, () => UPZONE_LIFT = 1.5);
  sens('lift2', () => UPZONE_LIFT = 2.0, () => UPZONE_LIFT = 1.5);
  const lot0 = lotOf; const clearTK = () => { for (const k in AREAS){ AREAS[k].tk = null; AREAS[k].rowC = null; AREAS[k].boxC = null; } };
  sens('lot15', () => { lotOf = fp => Math.min(40000, Math.max(2000, fp * 1.5)); clearTK(); }, () => { lotOf = lot0; clearTK(); });
  const LEGS = {}; sens('nolegal', () => { for (const k in AREAS){ LEGS[k] = AREAS[k].leg; AREAS[k].leg = null; } }, () => { for (const k in AREAS) AREAS[k].leg = LEGS[k]; });
  sens('ease1', () => VAC_EASE = 1.0, () => VAC_EASE = 1.5);
  const SM = SITE_MIN.slice(), SW = SITE_WIDTH.slice();
  sens('noassembly', () => { SITE_MIN.fill(0); SITE_WIDTH.fill(0); }, () => { SM.forEach((v, i) => SITE_MIN[i] = v); SW.forEach((v, i) => SITE_WIDTH[i] = v); });
  const OBS = REBUILD_OBS.map(x => x.slice()); const avgRate = rebuildRate(1.0) / UPZONE_LIFT;
  sens('flatdemand', () => REBUILD_OBS.forEach(x => x[1] = avgRate), () => OBS.forEach((x, i) => REBUILD_OBS[i][1] = x[1]));
  sens('nolift_low', () => REBUILD_OBS.forEach((x, i) => x[1] = OBS[i][1] * 0.75), () => OBS.forEach((x, i) => REBUILD_OBS[i][1] = x[1]));
  // rent
  const g = needed(); R.rent = {base: rentNoChange(15), at: [10000, 50000, g, 200000].map(h => [h, Math.round(rentWithPlan(15, h)), Math.round(rentStrong(15, h))])};
  plan = blankPlan(); plan.g = 3; computeAll();
  return R;
})()
