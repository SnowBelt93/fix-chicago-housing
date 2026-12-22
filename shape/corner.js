/* A corner of the city across the top of a page: the same downtown as the home page, in today's season, with its traffic moving.
   Art: tools/art/real -> shape/art/city/<view>-<look>.webp and <view>.json. Still for people who turn motion off. */
(function(){
  if (window.SCWhen) document.querySelectorAll(".sc-corner").forEach(box => {
  const RM = matchMedia("(prefers-reduced-motion: reduce)").matches, DIR = "/shape/art/city/", v = box.dataset.v, [s, h] = SCWhen.look.split("-"), night = h === "night" || h === "dusk";
  let look = window.SCLook || (night ? (s === "holiday" || s === "winter" ? s : "summer") + "-night" : (s === "green" ? "spring" : s) + "-day"); window.SCLook = look; const im = box.querySelector("img"), cv = box.querySelector("canvas");
  im.src = DIR + v + "-" + look + ".webp"; addEventListener("sc-look", () => { look = window.SCLook; im.src = DIR + v + "-" + look + ".webp"; wake(); if (RM) step(performance.now()); }); let live = null, W = 1, H = 1, w = 1, hh = 1, seen = true, f = 0;
  function lay(){ W = box.clientWidth; H = box.clientHeight; w = Math.max(W * 1.05, H * 2.5); hh = w / 2.5; if (live) live.size(W, H, Math.min(2, devicePixelRatio || 1)); step(performance.now()); }
  function step(now){ f = 0; const x = -(w - W) * (.5 + (RM ? 0 : .5 * Math.sin(now / 26000))), y = -(hh - H) * (+box.dataset.y || .5); im.style.cssText = `width:${w}px;height:${hh}px;transform:translate(${x}px,${y}px)`; if (live) live.draw(now, {x, y, k: w / 4000}, RM); if (!RM && seen && !document.hidden) f = requestAnimationFrame(step); }
  const wake = () => { if (!f && !RM) f = requestAnimationFrame(step); };
  new ResizeObserver(lay).observe(box); new IntersectionObserver(e => { seen = e[e.length - 1].isIntersecting; wake(); }).observe(box); document.addEventListener("visibilitychange", wake);
  fetch(DIR + v + ".json").then(r => r.json()).then(D => { live = SCLive(cv, D, {base: DIR + v, ready: () => RM && lay(), look: () => look, get fountain(){ return look.startsWith("summer"); }}); lay(); }).catch(() => {});
  });
})();
