/* News on a page's own subject (Dec. 29, 2026). <section class="h-card" data-news="budget" hidden></section> fills with the newest stories on that topic from news/data/news.json, which updates through the day;
   the card stays hidden when there are none. data-n = how many (4); data-ward = a ward's stories.
   The same rule for every topic: newest first, at most two from one outlet, and one headline when several tell the same story. The headlines are the outlets' own words. */
(function(){
  const RACE = /\b(mayoral|mayor[’']?s race|race for mayor|giannoulias|mendoza|quigley|pappas|holberg|cardenas|quinlan|carter[- ]walters|willie wilson|matt(hew)? brewer|john kelly|lisa nee|zoe ma)\b/i;
  const has = (...k) => i => k.some(x => (i.g || []).includes(x)), not = (i, ...k) => !k.some(x => (i.g || []).includes(x));
  const T = {
    budget: ["Budget news", "All budget news", "/news/#budget", has("budget")],
    housing: ["Housing news", "All housing news", "/news/#housing", i => has("housing", "development", "zoning")(i) && not(i, "bears", "budget")],
    transit: ["Transit and street news", "All transit news", "/news/#transit", i => has("transit")(i) && not(i, "bears")],
    money: ["City money news", "All budget news", "/news/#budget", i => has("budget")(i) && /pension|bond|tax|rating|debt|\btif|borrow|settlement|refund/i.test(i.t) && /chicago|city|cook co|council|mayor|johnson|\bcps\b|\bcta\b|property tax/i.test(i.t)],
    bears: ["Bears stadium news", "All Bears stadium news", "/news/#q=bears", has("bears")],
    race: ["News on the race", "All news on the race", "/news/#q=mayoral", i => RACE.test(i.t)]};
  const STOP = new Set("the a an of in on for to and as is at with chicago chicagos city new by from after its it over amid could be will what who how has have".split(" "));
  const words = t => new Set(t.toLowerCase().replace(/[’']/g, "").split(/[^a-z0-9$]+/).filter(w => w.length > 2 && !STOP.has(w)));
  const esc = s => String(s).replace(/[&<>"]/g, c => ({"&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;"}[c]));
  const day = d => window.scFmt ? scFmt.date(d, {year: false}) : d.slice(0, 10);
  function pick(L, f, n){
    const out = []; for (const i of [...L].sort((a, b) => b.d.localeCompare(a.d))){ if (!f(i)) continue; const w = words(i.t);
      if (out.some(o => [...w].filter(x => o.w.has(x)).length >= 3) || out.filter(o => o.i.s === i.s).length >= 2) continue; out.push({i, w}); if (out.length === n) break; }
    return out.map(o => o.i);
  }
  let D = null; const load = () => D || (D = fetch("/news/data/news.json").then(r => r.ok ? r.json() : {items: []}).then(d => d.items || []).catch(() => []));
  async function fill(el){
    const w = +el.dataset.ward, k = el.dataset.news, t = T[k] || T.budget;
    const [h, all, url, f] = w ? ["News in Ward " + w, "", "", i => (i.w || []).includes(w) && i.w.length <= 6] : t;
    const L = pick(await load(), f, +el.dataset.n || 4); el.hidden = !L.length; if (!L.length) return;
    const y = (L.find(i => i.y && !["gap", "b-all", "lot"].includes(i.y.k)) || {}).y;   // one number a card, and only when a story is about something our tools can test
    el.innerHTML = `<h2>${esc(el.dataset.h || h)}</h2><ul class="h-nw">${L.map(i => `<li><a href="${esc(i.u)}" target="_blank" rel="noopener" translate="no" lang="en">${esc(i.t.replace(/\s*\|\s*(LIVE|Opinion|Video)$/i, ""))}</a><span><span translate="no">${esc(i.s)}</span>, ${esc(day(i.d))}</span>${y && i.y === y ? scTry(y) : ""}</li>`).join("")}</ul>${url ? `<div class="h-go"><a class="sc-btn" href="${url}">${all}</a></div>` : ""}`;
  }
  window.scNews = r => (r || document).querySelectorAll("[data-news]").forEach(fill);
  document.readyState === "loading" ? document.addEventListener("DOMContentLoaded", () => scNews()) : scNews();
})();
