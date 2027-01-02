/* Shape Chicago shared behavior: smooth open/close for every <details> section (incl. ones added later).
   Skipped under prefers-reduced-motion. */
(function(){
  const reduce = matchMedia("(prefers-reduced-motion: reduce)");
  const EASE = "cubic-bezier(.2,.8,.2,1)", DUR = 260;
  function toggle(d){
    const sum = d.querySelector(":scope > summary");
    if (d._scAnim){ const old = d._scAnim; d._scAnim = null; old.cancel(); d.style.overflow = ""; }
    const start = d.getBoundingClientRect().height;
    d.style.overflow = "hidden";
    const opening = !d.open;
    if (opening) d.open = true;
    const end = opening ? d.getBoundingClientRect().height : sum.getBoundingClientRect().height;
    const a = d.animate({height:[start + "px", end + "px"]}, {duration:DUR, easing:EASE});
    d._scAnim = a;
    if (opening){ const kids = [...d.children].filter(k => k !== sum); kids.forEach(k => k.animate({opacity:[0, 1], transform:["translateY(-4px)", "none"]}, {duration:DUR, easing:EASE})); }
    // finish on a timer as well as onfinish: a busy page (the 3D map) can hold animation frames back
    clearTimeout(d._scT);
    const finish = () => { if (d._scAnim !== a) return; clearTimeout(d._scT); if (!opening) d.open = false; d.style.overflow = ""; d._scAnim = null; a.cancel(); };
    a.onfinish = finish; d._scT = setTimeout(finish, DUR + 60);
  }
  function wire(d){
    if (d._scWired) return; d._scWired = true;
    const sum = d.querySelector(":scope > summary"); if (!sum) return;
    sum.addEventListener("click", e => {
      if (reduce.matches || !d.animate) return;
      if (e.target !== sum && e.target.closest("a, input, select, button")) return;   // controls inside the summary keep their own click
      e.preventDefault(); toggle(d);
    });
  }
  const scan = () => document.querySelectorAll("details").forEach(wire);
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", scan); else scan();
  new MutationObserver(scan).observe(document.documentElement, {childList:true, subtree:true});
})();

/* Closing animates too: every <dialog> fades and drops slightly before it closes (Close buttons, backdrop taps, Escape),
   and scOut(el, then) does the same for floating cards that close by setting `hidden`. */
(function(){
  const reduce = matchMedia("(prefers-reduced-motion: reduce)");
  const OUT = [{opacity:1, transform:"none"}, {opacity:0, transform:"translateY(10px) scale(.97)"}];
  const close0 = HTMLDialogElement.prototype.close;
  HTMLDialogElement.prototype.close = function(rv){
    if (!this.open || reduce.matches || !this.animate || this._scClosing) return close0.apply(this, arguments);
    this._scClosing = true;
    const a = this.animate(OUT, {duration:170, easing:"cubic-bezier(.4,0,1,1)", fill:"forwards"});
    const done = () => { if (!this._scClosing) return; this._scClosing = false; close0.call(this, rv); a.cancel(); };
    a.finished.then(done, done); setTimeout(done, 400);
  };
  document.addEventListener("cancel", e => {
    const d = e.target; if (!(d instanceof HTMLDialogElement) || reduce.matches) return;
    e.preventDefault(); d.close();
  }, true);
  window.scOut = function(el, then){
    const fin = () => { if (then) then(); };
    if (!el || el.hidden || reduce.matches || !el.animate) return fin();
    const a = el.animate(OUT, {duration:170, easing:"cubic-bezier(.4,0,1,1)", fill:"forwards"});
    let ran = false; const done = () => { if (ran) return; ran = true; fin(); requestAnimationFrame(() => a.cancel()); };
    a.finished.then(done, done); setTimeout(done, 400);
  };
})();

/* Keep the big map data on the device so return visits open fast (see /sw.js). */
if ("serviceWorker" in navigator && location.protocol === "https:" && !/claude|anthropic|usercontent/.test(location.hostname)){
  addEventListener("load", () => { navigator.serviceWorker.register("/sw.js").catch(() => {}); });
}
/* The left rail on long pages: <nav class="toc"></nav> left empty is filled from the headings of the cards in .sc-body,
   follows the section being read, and becomes a "On this page" menu on phones (styles in shape.css, "ONE CARD, ONE TEXT SCALE, ONE RAIL") */
addEventListener("DOMContentLoaded", () => {
  const nav = document.querySelector("main.sc-rail > nav.toc"); if (!nav || nav.children.length) return;
  const secs = [...document.querySelectorAll("main.sc-rail .sc-body > section[id]")].filter(s => s.querySelector("h2")); if (secs.length < 3){ nav.remove(); return; }
  const ul = document.createElement("ul"), wrap = document.createElement("div"), sel = document.createElement("select"), lab = document.createElement("label");
  wrap.className = "tocsel"; sel.id = "tocSel"; lab.htmlFor = "tocSel"; lab.textContent = "On this page"; wrap.append(lab, sel);
  const by = {};
  for (const s of secs){ const t = s.querySelector("h2").textContent.trim(), li = document.createElement("li"), a = document.createElement("a"), o = document.createElement("option");
    a.href = "#" + s.id; a.textContent = t; o.value = s.id; o.textContent = t; li.append(a); ul.append(li); sel.append(o); by[s.id] = a; }
  nav.append(ul); nav.after(wrap);
  const mark = id => { for (const k in by){ by[k].classList.toggle("on", k === id); if (k === id) by[k].setAttribute("aria-current", "true"); else by[k].removeAttribute("aria-current"); } sel.value = id; };
  sel.onchange = () => { document.getElementById(sel.value).scrollIntoView({behavior: matchMedia("(prefers-reduced-motion: reduce)").matches ? "auto" : "smooth"}); history.replaceState(null, "", "#" + sel.value); };
  mark(secs[0].id);
  const io = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) mark(scrollY < 60 ? secs[0].id : e.target.id); }), {rootMargin: "-25% 0px -65% 0px"}); secs.forEach(s => io.observe(s));
  addEventListener("scroll", () => { if (scrollY < 60) mark(secs[0].id); }, {passive: true});
});

/* The block on the footer (Dec. 26, 2026, tools/art/skyline/): a Chicago street in clay with downtown behind it, whose road is the footer's top edge. The L stops at the station, a bus and a car drive by, and
   everything holds still while it's off screen or motion is off. Decoration only: no words, hidden from screen readers. */
addEventListener("DOMContentLoaded", () => {
  const f = document.querySelector("footer.sc-foot"); if (!f) return; const pic = (n, w, h, c) => `<img${c ? ` class="${c}"` : ""} src="/shape/art/block/${n}.webp" alt="" width="${w}" height="${h}" loading="lazy">`;
  const r = document.createElement("div"); r.className = "sc-row"; r.setAttribute("aria-hidden", "true");
  r.innerHTML = `<div>${pic("west", 2400, 251, "sb-we")}${pic("back", 3400, 580, "sb-bk")}<span class="sb-tr">${pic("train", 1422, 94)}</span>${pic("front", 3400, 580, "sb-fr")}<i></i><span class="sb-cr">${pic("car", 125, 45)}</span><span class="sb-bu">${pic("bus", 290, 87)}</span></div>`; f.before(r);
  if ("IntersectionObserver" in window) new IntersectionObserver(es => r.classList.toggle("on", es[es.length - 1].isIntersecting)).observe(r);
});

/* Sticky top bar: on every page that scrolls (not the map tools, whose header sits over a full-screen map) */
(function(){
  const MAPS = /^\/(housing|transit|bears|lot|history)\//;
  if (MAPS.test(location.pathname)) return;
  const fix = () => { const h = document.querySelector(".sc-head");
    if (!h) return; const pos = getComputedStyle(h).position;   // sticky or fixed headers already stay put
    if (pos === "absolute") document.documentElement.classList.add("sc-fixhead");
    else if (pos === "relative" || pos === "static") document.documentElement.classList.add("sc-fixhead", "sc-stickhead"); };
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", fix); else fix();
  const on = () => document.documentElement.classList.toggle("sc-scrolled", scrollY > 4);
  addEventListener("scroll", on, {passive:true}); on();
})();

/* Race for mayor leaves the header after the runoff (the footer and the home page keep it). */
(function(){
  function f(){ const a = document.querySelector(".sc-nav > a.sc-race"); if (!a) return; const now = new Intl.DateTimeFormat("en-CA", {timeZone: "America/Chicago"}).format(new Date()); if (now > a.dataset.off) a.remove(); }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", f); else f(); })();
/* Phones: one Menu button instead of the tab bar. The sheet is built from the same nav markup (tools/site/nav.py). */
(function(){
  function f(){
    const nav = document.querySelector(".sc-head .sc-nav"), head = document.querySelector(".sc-head"); if (!nav || !head || head.querySelector(".sc-menubtn")) return;
    const btn = document.createElement("button"); btn.type = "button"; btn.className = "sc-menubtn"; btn.setAttribute("aria-haspopup", "dialog");
    btn.innerHTML = '<svg viewBox="0 0 20 14" aria-hidden="true"><path d="M1 1h18M1 7h18M1 13h18"/></svg><span>Menu</span>';
    (head.querySelector(".sc-r") || head).appendChild(btn);
    const dlg = document.createElement("dialog"); dlg.className = "sc-menu"; dlg.setAttribute("aria-label", "Pages");
    let html = '<div class="sc-menu-top"><b>Shape Chicago</b><button type="button" class="sc-btn" data-close>Close</button></div>';
    html += '<div class="sc-menu-g">'; nav.querySelectorAll(":scope > a").forEach(a => { html += '<a href="' + a.getAttribute("href") + '"' + (a.getAttribute("aria-current") ? ' aria-current="page"' : "") + '><b>' + (a.querySelector(".sc-nl") || a).textContent + '</b><small>' + (a.dataset.s || "") + '</small></a>'; }); html += '</div>';
    // language and feedback live here on phones, so the header keeps the name and one Menu button
    const LN = [["en", "English"], ["es", "Español"], ["zh", "中文"], ["pl", "Polski"]], cur = window.scLang || "en";
    html += '<div class="sc-menu-foot"><div class="sc-menu-lang" role="group" aria-label="Language">' + LN.map(([k, n]) => '<button type="button" translate="no" data-lang="' + k + '"' + (k === cur ? ' aria-pressed="true"' : ' aria-pressed="false"') + '>' + n + '</button>').join("") + '</div><button type="button" class="sc-btn sc-menu-fb">Send feedback</button></div>';
    dlg.innerHTML = html; document.body.appendChild(dlg);
    btn.addEventListener("click", () => { dlg.showModal(); const c = dlg.querySelector('[aria-current="page"]'); c && c.scrollIntoView({block:"center"}); });
    dlg.addEventListener("click", e => { if (e.target === dlg || e.target.closest("[data-close]")) dlg.close();
      const l = e.target.closest("[data-lang]"); if (l && l.dataset.lang !== (window.scLang || "en") && window.scSetLang) window.scSetLang(l.dataset.lang);
      if (e.target.closest(".sc-menu-fb") && window.scFeedback){ dlg.close(); window.scFeedback(); } });
  }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", f); else f(); })();
/* keep the current page's tab visible when the tab bar scrolls (phones) */
(function(){
  function edges(){ const n = document.querySelector(".sc-nav"); if (!n) return; const T = [...n.querySelectorAll(":scope > a")].filter(x => x.offsetWidth), end = T.length ? T[T.length - 1].getBoundingClientRect().right - n.getBoundingClientRect().left + n.scrollLeft : 0;   // where the last tab ends: the sliding pill can stick out for a moment and doesn’t count
    const over = end > n.clientWidth + 2; n.classList.toggle("more-r", over && n.scrollLeft + n.clientWidth < end - 4); n.classList.toggle("more-l", over && n.scrollLeft > 4); }
  function f(){ const n = document.querySelector(".sc-nav"), a = n && n.querySelector('[aria-current="page"]'); if (!n) return;
    n.addEventListener("scroll", edges, {passive:true}); addEventListener("resize", edges); if (window.ResizeObserver){ const o = new ResizeObserver(edges); o.observe(n); n.querySelectorAll(":scope > a").forEach(x => o.observe(x)); }
    // only scroll when the current tab would be cut off, and then just enough to show it (so "Simulators" stays in view when it can)
    if (a && n.scrollWidth > n.clientWidth){ const L = a.offsetLeft - n.offsetLeft, R = L + a.offsetWidth; if (R > n.clientWidth - 8) n.scrollLeft = R - n.clientWidth + 16; } edges(); }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", f); else f(); })();

/* Support and local sponsors. Settings live in /shape/site.json (no code change needed to switch them on):
   - [data-support] elements become a "Chip in" button once support.url is set (until then they are removed). The button opens /support/,
     which embeds Ko-fi's panel; on /support/ itself it opens the Ko-fi page.
   - [data-ad="<slot>"] elements show one local sponsor for that slot (rotating by day), or a small
     "Your Chicago business here" card when ads.showHouse is true. No ad scripts, no tracking, no cookies:
     a sponsor is a plain link with rel="sponsored". */
(function(){
  let site = null, loading = null;
  const load = () => loading || (loading = fetch("/shape/site.json", {cache:"no-cache"}).then(r => r.ok ? r.json() : {}).catch(() => ({})).then(s => site = s || {}));
  const esc = s => String(s || "").replace(/[&<>"]/g, c => ({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c]));
  function adFor(slot){
    const ads = (site && site.ads) || {}, today = new Date().toISOString().slice(0, 10);
    const list = (ads.sponsors || []).filter(a => a.on !== false && (a.slots || []).includes(slot) && (!a.until || a.until >= today));
    if (list.length){ const day = Math.floor(Date.now() / 864e5); return list[day % list.length]; }
    return ads.showHouse ? "house" : null;
  }
  function render(){
    document.querySelectorAll("[data-ad]:not([data-ad-done])").forEach(el => {
      el.dataset.adDone = 1;
      const a = adFor(el.dataset.ad); if (!a){ el.remove(); return; }
      el.classList.add("sc-ad");
      if (a === "house"){
        el.innerHTML = `<span class="sc-ad-l">Local sponsor</span><a class="sc-ad-b" href="/advertise/"><img src="/shape/art/ad-house.webp" alt="" width="96" height="40" loading="lazy" onerror="this.remove()"><span><b>Your Chicago business here</b><span>One small card, seen by people who care where this city is headed. Chicago businesses only.</span></span></a>`;
      } else {
        el.innerHTML = `<span class="sc-ad-l">Local sponsor</span><a class="sc-ad-b" href="${esc(a.url)}" target="_blank" rel="sponsored noopener">${a.logo ? `<img src="${esc(a.logo)}" alt="" width="96" height="64" loading="lazy">` : ""}<span><b>${esc(a.name)}</b><span>${esc(a.line)}</span></span></a>`;
      }
    });
    document.querySelectorAll("[data-support]:not([data-support-done])").forEach(el => {
      el.dataset.supportDone = 1;
      const s = (site && site.support) || {}, ext = !!s.url;
      if (!ext){ el.remove(); return; }
      const here = location.pathname.startsWith("/support");
      el.innerHTML = `<a class="sc-btn sc-support" href="${here ? esc(s.url) : "/support/"}"${here ? ' target="_blank" rel="noopener"' : ""}><svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M12 21s-7.5-4.6-9.6-9.2C.9 8.4 3 4.5 6.7 4.5c2.1 0 3.6 1.1 5.3 3 1.7-1.9 3.2-3 5.3-3 3.7 0 5.8 3.9 4.3 7.3C19.5 16.4 12 21 12 21z"/></svg>${esc(s.label || "Chip in")}</a>`;
    });
  }
  window.scShowAds = () => load().then(render);
  const FOOT = [["Follow", [["/2027-budget/","2027 budget"],["/mayor/","Race for mayor"],["/ballot/","Your ballot"],["/progress/decisions/","What’s next"],["/news/","News"],["/stories/","Our analysis"]]],
    ["Your address", [["/address/","Look up an address"],["/wards/","Ward records"],["/lot/","Zoning and rules"],["/grants/","Grants and assistance"]]],
    ["City data", [["/progress/housing/","Housing"],["/progress/around/","Getting around"],["/progress/money/","City money"],["/tracker/","Permit tracker"]]],
    ["Tools", [["/housing/","Housing"],["/transit/","Transit"],["/budget/","Budget"],["/pensions/","Pensions"],["/bears/","Bears stadium"],["/learn/","Learn"],["/plans/","Community plans"]]],
    ["About", [["/about/","About this site"],["/press/","For media"],["/support/","Support"],["/privacy/","Privacy"],["/terms/","Terms"]]]];
  function footer(){
    /* the shared footer: <footer class="sc-foot" data-sc-foot>Not affiliated…</footer> keeps its line and gets the brand,
       four columns of page links, and a bottom row (feedback, languages, support) that later scripts fill (.sc-fextra) */
    document.querySelectorAll("footer[data-sc-foot]").forEach(el => {
      const line = el.textContent.trim() || "Not affiliated with the City of Chicago.";
      el.innerHTML = `<div class="sc-foot-in"><div class="sc-fbrand"><a class="sc-brand" href="/"><svg viewBox="0 0 24 24" aria-hidden="true"><path fill="#e4002b" d="M12 0L14.57 7.55L22.39 6L18.09 10.92L12.45 10.92L12.21 10.86L11.99 10.66L9.67 6.83ZM1.61 18L6.86 12L1.61 6L7.36 7.14L8.62 9.3L10.27 12.01L10.3 12.25L10.19 12.59L9.97 13.15L9.61 13.9L8.81 15.26L7.78 16.78ZM22.39 18L14.57 16.45L12 24L9.83 17.62L11.16 15.56L11.78 14.39L12.21 13.38L12.43 13.15L12.68 13.08L18.09 13.08Z"/></svg><span>Shape Chicago</span></a><p>${esc(line)}</p></div><nav aria-label="All pages"><div class="sc-fcol sc-fph"><a href="/progress/decisions/">What’s next</a><a href="/news/">News</a><a href="/stories/">Our analysis</a></div>${FOOT.map(([h, L]) => `<div class="sc-fcol"><h2>${esc(h)}</h2>${L.map(([u, t]) => `<a href="${u}">${esc(t)}</a>`).join("")}</div>`).join("")}</nav><div class="sc-fextra"></div></div>`;
      el.removeAttribute("data-sc-foot");
    });
    const f = document.querySelector("footer");
    if (f && !f.querySelector('a[href="/support/"]') && !f.querySelector(".sc-foot-extra, .sc-fextra")){
      const p = document.createElement("p"); p.className = "sc-foot-extra";
      p.innerHTML = `<span data-support></span>`;
      (f.querySelector(".wrap, .fw") || f).appendChild(p);
    }
    if (document.querySelector("[data-ad], [data-support]")) window.scShowAds();
  }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", footer); else footer();
})();

/* Every (i) pop-up on the site: scInfo("Title", "<p>…</p>") fills the page's #infoDlg (made if it's missing) and opens it. */
window.scInfo = function(title, html){
  let d = document.getElementById("infoDlg");
  if (!d){ d = document.createElement("dialog"); d.id = "infoDlg"; document.body.appendChild(d); }
  d.className = "sc-info"; d.innerHTML = '<header class="ihd"><h2></h2><button type="button" class="sc-btn">Close</button></header><div class="ibd"></div>';
  const h = d.querySelector("h2"); h.textContent = title; h.id = "infoDlgT"; d.setAttribute("aria-labelledby", "infoDlgT"); const b = d.querySelector(".ibd"); if (typeof html === "string") b.innerHTML = html; else b.append(...[].concat(html));
  d.querySelector(".ihd button").onclick = () => d.close(); d.onclick = e => { if (e.target === d) d.close(); };
  /* "Sources: a, b, c" becomes a heading and one link a line */
  b.querySelectorAll("p").forEach(p => { const A = [...p.querySelectorAll("a")], left = A.reduce((t, a) => t.replace(a.textContent, ""), p.textContent); if (!A.length || !/^Sources?:[\s,.]*$/.test(left.trim())) return;
    const h = document.createElement("h3"), u = document.createElement("ul"); h.textContent = "Sources"; u.className = "isrc"; A.forEach(a => { const li = document.createElement("li"); li.append(a); u.append(li); }); p.replaceWith(h, u); });
  if (!d.open) d.showModal(); d.scrollTop = 0; return d;
};

/* A short first-visit intro for each tool: scIntro("budget", {title, body, art, go}) shows once per browser
   (localStorage sc-intro-<key>); scIntro(key, opts, true) shows it again (e.g. from an "About" link). */
window.scFlash = e => { if (e.animate && !matchMedia("(prefers-reduced-motion: reduce)").matches) e.animate([{boxShadow:"0 0 0 0 rgba(43,93,160,0)"}, {boxShadow:"0 0 0 4px rgba(43,93,160,.55)", offset:.2}, {boxShadow:"0 0 0 4px rgba(43,93,160,.55)", offset:.7}, {boxShadow:"0 0 0 0 rgba(43,93,160,0)"}], {duration:2200}); };
window.scIntro = function(key, o, force){
  if (window.scTryQ && !force) return;
  let seen = false; try { seen = localStorage.getItem("sc-intro-" + key) === "1"; } catch (e){}
  if (seen && !force) return;
  const d = document.createElement("dialog"); d.className = "sc-info sc-intro";
  d.innerHTML = `${o.art ? `<div class="sc-intro-art"><img src="${o.art}" alt=""></div>` : ""}<div class="sc-ibody"><h2>${o.title}</h2>${o.body}<div class="sc-intro-go"><button class="sc-btn primary" type="button">${o.go || "Let’s go"}</button></div></div>`;
  document.body.appendChild(d);
  const done = () => { try { localStorage.setItem("sc-intro-" + key, "1"); } catch (e){} d.close(); };
  d.querySelector(".sc-intro-go button").onclick = done;
  d.addEventListener("close", () => { try { localStorage.setItem("sc-intro-" + key, "1"); } catch (e){} setTimeout(() => d.remove(), 300); });
  d.addEventListener("click", e => { if (e.target === d) done(); });
  const show = () => { try { d.showModal(); } catch (e){ d.setAttribute("open", ""); } };
  if (document.readyState === "complete") setTimeout(show, 250); else addEventListener("load", () => setTimeout(show, 250));
};

// Keyboard camera for every map page (same keys as the housing and transit tools): hold WASD or the arrows to glide,
// Q/E to spin, R/F to tilt, +/- to zoom. Not while typing, in the Simulators menu or with a pop-up open.
// cam = {get() -> {lng, lat, zoom, bearing, pitch, minZoom, maxZoom}, set(view), size() -> [w, h]}; scKeyCam.maplibre(map) makes one.
window.scKeyCam = function(cam){
  const KEYS = new Set(); let raf = 0, last = 0;
  const MAP = {w:"up", arrowup:"up", s:"down", arrowdown:"down", a:"left", arrowleft:"left", d:"right", arrowright:"right", q:"spinL", e:"spinR", r:"tiltU", f:"tiltD", "+":"zoomIn", "=":"zoomIn", "-":"zoomOut", "_":"zoomOut"};
  const loop = now => {
    const dt = Math.max(0, Math.min(0.05, (now - (last || now)) / 1000)); last = now;
    if (!KEYS.size){ raf = 0; last = 0; return; }
    const v = cam.get(), [w, h] = cam.size();
    let dx = 0, dy = 0; if (KEYS.has("left")) dx -= 1; if (KEYS.has("right")) dx += 1; if (KEYS.has("up")) dy -= 1; if (KEYS.has("down")) dy += 1;
    if (dx || dy){ const px = Math.min(w, h) * 0.9 * dt, mpp = 40075016 * Math.cos(v.lat * Math.PI / 180) / (512 * 2 ** v.zoom), b = v.bearing * Math.PI / 180;
      const east = (dx * Math.cos(b) - dy * Math.sin(b)) * px * mpp, north = (-dx * Math.sin(b) - dy * Math.cos(b)) * px * mpp;
      v.lng += east / (111320 * Math.cos(v.lat * Math.PI / 180)); v.lat += north / 110574; }
    if (KEYS.has("spinL")) v.bearing -= 60 * dt;
    if (KEYS.has("spinR")) v.bearing += 60 * dt;
    if (KEYS.has("tiltU")) v.pitch = Math.min(60, v.pitch + 40 * dt);
    if (KEYS.has("tiltD")) v.pitch = Math.max(0, v.pitch - 40 * dt);
    if (KEYS.has("zoomIn")) v.zoom = Math.min(v.maxZoom == null ? 20 : v.maxZoom, v.zoom + 1.2 * dt);
    if (KEYS.has("zoomOut")) v.zoom = Math.max(v.minZoom == null ? 0 : v.minZoom, v.zoom - 1.2 * dt);
    cam.set(v); raf = requestAnimationFrame(loop);
  };
  addEventListener("keydown", e => {
    if (e.metaKey || e.ctrlKey || e.altKey) return;
    const t = e.target, tag = (t.tagName || "").toLowerCase();
    if (tag === "input" || tag === "textarea" || tag === "select" || t.isContentEditable || document.querySelector("dialog[open]") || (t.closest && t.closest(".sc-simmenu"))) return;
    const a = MAP[(e.key || "").toLowerCase()]; if (!a) return;
    e.preventDefault(); KEYS.add(a); if (!raf) raf = requestAnimationFrame(loop);
  });
  addEventListener("keyup", e => { const a = MAP[(e.key || "").toLowerCase()]; if (a) KEYS.delete(a); });
  addEventListener("blur", () => KEYS.clear());
};
window.scKeyCam.maplibre = (map, flat) => { if (map.keyboard) map.keyboard.disable();   // flat: a top-down map (no spin or tilt)
  return {get:() => { const c = map.getCenter(); return {lng:c.lng, lat:c.lat, zoom:map.getZoom(), bearing:map.getBearing(), pitch:map.getPitch(), minZoom:map.getMinZoom(), maxZoom:map.getMaxZoom()}; },
    set:v => map.jumpTo(flat ? {center:[v.lng, v.lat], zoom:v.zoom} : {center:[v.lng, v.lat], zoom:v.zoom, bearing:v.bearing, pitch:v.pitch}),
    size:() => { const c = map.getCanvas(); return [c.clientWidth, c.clientHeight]; }}; };
// call once a page's map exists: works whether or not this file has loaded yet
window.scWhenReady = fn => { if (document.readyState === "loading") addEventListener("DOMContentLoaded", fn); else fn(); };

/* Feedback: a button in every header (and a link in every footer) opens one short form. The note is stored privately
   by the Worker (POST /api/feedback) with the page it came from; nothing typed is ever shown on the site. */
(function(){
  const ICON = '<svg viewBox="0 0 20 20" aria-hidden="true" width="17" height="17"><path d="M3.5 4.5h13a1 1 0 0 1 1 1v8a1 1 0 0 1-1 1H9l-4 3v-3H3.5a1 1 0 0 1-1-1v-8a1 1 0 0 1 1-1z" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round"/></svg>';
  let dlg;
  window.scFeedback = function(){
    if (!dlg){
      dlg = document.createElement("dialog"); dlg.className = "sc-info sc-fb";
      dlg.innerHTML = `<form method="dialog"><header class="ihd"><h2>Send feedback</h2><button type="button" class="sc-btn" data-x>Close</button></header><div class="ibd">
        <p>Something wrong, confusing or missing? Say what you’d change.</p>
        <label class="sc-fbl" for="scFbT">Your note</label><textarea id="scFbT" rows="5" maxlength="2000" placeholder="For example: the rent number on the housing page doesn’t match the source it links to."></textarea>
        <p class="sm sc-fbn">Please leave out names and contact details.</p>
        <p class="sm sc-fbn sc-fbmail"><a href="mailto:hello@shapechicago.city">Want a reply? Email hello@shapechicago.city</a></p>
        <p class="sm sc-fbm" role="status" aria-live="polite"></p>
        <div class="sc-fbr"><button type="submit" class="sc-btn primary sc-fbsend">Send</button></div></div></form>`;
      document.body.appendChild(dlg);
      const t = dlg.querySelector("textarea"), msg = dlg.querySelector(".sc-fbm"), send = dlg.querySelector(".sc-fbsend");
      dlg.querySelector("[data-x]").onclick = () => dlg.close();
      dlg.addEventListener("click", e => { if (e.target === dlg) dlg.close(); });
      dlg.querySelector("form").addEventListener("submit", async e => {
        e.preventDefault(); const text = t.value.trim();
        if (text.length < 3){ msg.textContent = "Write a few words first."; t.focus(); return; }
        send.disabled = true; msg.textContent = "Sending…";
        try {
          const r = await fetch("/api/feedback", {method:"POST", headers:{"content-type":"application/json"}, body:JSON.stringify({text, page: location.pathname.replace(/index\.html$/, "")})});
          if (r.status === 429) msg.textContent = "That’s a lot of notes for one day. Try again tomorrow.";
          else if (!r.ok) throw 0;
          else { t.value = ""; msg.textContent = "Sent. Thank you."; setTimeout(() => { if (dlg.open) dlg.close(); msg.textContent = ""; }, 1400); }
        } catch (err){ msg.textContent = "That didn’t send. Check your connection and try again."; }
        send.disabled = false;
      });
    }
    dlg.querySelector(".sc-fbm").textContent = ""; dlg.querySelector(".sc-fbmail a").href = "mailto:hello@shapechicago.city?subject=" + encodeURIComponent("Shape Chicago: " + (location.pathname.replace(/index\.html$/, "") || "/")); dlg.showModal(); dlg.querySelector("textarea").focus();
  };
  function add(){
    const r = document.querySelector(".sc-head .sc-r");
    if (r && !r.querySelector(".sc-fbbtn")){
      const b = document.createElement("button"); b.type = "button"; b.className = "sc-btn sc-fbbtn"; b.setAttribute("aria-label", "Send feedback");
      b.innerHTML = ICON + "<span>Feedback</span>"; b.onclick = window.scFeedback;
      const fan = r.querySelector(".sc-fan"); if (fan && fan.nextSibling) r.insertBefore(b, fan.nextSibling); else r.appendChild(b);
    }
    document.querySelectorAll("footer").forEach(f => { const n = f.querySelector(".sc-fextra") || f.querySelector("nav"); if (!n || n.querySelector(".sc-fblink")) return;
      const a = document.createElement("a"); a.href = "#feedback"; a.className = "sc-fblink"; a.textContent = "Feedback"; a.onclick = e => { e.preventDefault(); window.scFeedback(); }; n.appendChild(a); });
  }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", () => setTimeout(add, 0)); else setTimeout(add, 0);
})();

/* One look for every map. scMap.style(map) recolors the OpenFreeMap base map (or a page's plain fallback) to the shared
   land, water and park colors, so the housing, transit, lot, street and Bears maps read as one site. It only touches the base
   style's own background, water and green layers; a page's own layers are left alone. Call it right after the map loads.
   scMap.blank() is the plain base to start from where the tiles aren't available. */
window.scMap = {
  land: "#eef1f4", water: "#8cc4e8", green: "#cfe4c3",
  blank(extra){ return Object.assign({version:8, sources:{}, layers:[{id:"bg", type:"background", paint:{"background-color":"#eef1f4"}}]}, extra || {}); },
  style(map, opt){
    opt = opt || {};
    (map.getStyle().layers || []).forEach(l => { const id = l.id;
      try {
        if (l.type === "background") map.setPaintProperty(id, "background-color", scMap.land);
        else if (l.type === "fill" && /water/.test(id)) map.setPaintProperty(id, "fill-color", scMap.water);
        else if (l.type === "line" && /waterway|river|canal/.test(id)) map.setPaintProperty(id, "line-color", scMap.water);
        else if (l.type === "fill" && /park|wood|forest|grass|cemetery|golf|pitch|landcover/.test(id)) map.setPaintProperty(id, "fill-color", scMap.green);
        else if (opt.noBuildings && /building/.test(id)) map.setLayoutProperty(id, "visibility", "none");
      } catch (e) {}
    });
  }
};

/* Languages: English, Spanish, Chinese (Simplified) and Polish, Chicago's three most spoken languages after English (ACS).
   A reader picks one from the language button in the header (or ?lang=es|zh|pl in a link); it is remembered in this browser
   as sc-lang. Translations live in /shape/<lang>.json (built by tools/site/es_build.py), keyed by the English text, so pages
   stay one file each:
     t: {"English text": "translation"}                  a text node or attribute whose whole text matches
     h: {"English with <b>tags</b>": "…<b>…</b>"}        an element whose inner HTML matches (for sentences with links or bold)
     r: [["^(\\d[\\d,]*) homes$", "$1 viviendas"]]     patterns for text with numbers in it (hr: the same for inner HTML;
                                                         w: words a pattern can look up, written {{Nov}} in its replacement;
                                                         [[$1]] in a replacement translates that captured piece with t)
   Anything without a translation stays in English. New text added by a page later (a simulator's results, a pop-up) is
   translated as it appears. Elements marked translate="no" (names, addresses, codes) are left alone. */
(function(){
  const LANGS = {en: {n: "English", c: "EN", html: "en"}, es: {n: "Español", c: "ES", html: "es", offer: "Este sitio también está en español.", yes: "Leer en español", no: "No, gracias", part: "Esta página solo está traducida en parte. El resto sigue en inglés.", ok: "Entendido"},
    zh: {n: "中文", c: "中文", html: "zh-Hans", offer: "本网站也有中文版。", yes: "阅读中文版", no: "不用了", part: "本页面只翻译了一部分，其余仍为英文。", ok: "知道了"},
    pl: {n: "Polski", c: "PL", html: "pl", offer: "Ta strona jest też po polsku.", yes: "Czytaj po polsku", no: "Nie, dziękuję", part: "Ta strona jest przetłumaczona tylko częściowo. Reszta jest po angielsku.", ok: "Rozumiem"}};
  const KEY = "sc-lang", qs = new URLSearchParams(location.search).get("lang");
  let lang = "en"; try { if (LANGS[qs]) localStorage.setItem(KEY, qs); lang = localStorage.getItem(KEY) || "en"; } catch (e) { if (LANGS[qs]) lang = qs; }
  if (!LANGS[lang]) lang = "en";
  window.scLang = lang;
  window.scSetLang = l => { try { localStorage.setItem(KEY, l); } catch (e) {} const u = new URL(location.href); u.searchParams.delete("lang"); location.replace(u.toString()); };
  const norm = s => s.replace(/\u2060/g, "").replace(/\s+/g, " ").replace(/'/g, "’").replace(/[“”]/g, '"').trim();   // keys and patterns are stored with curly apostrophes (es_build.py)
  function button(){
    const r = document.querySelector(".sc-head .sc-r"); if (!r || r.querySelector(".sc-lang")) return;
    const w = document.createElement("div"); w.className = "sc-langw"; w.setAttribute("translate", "no");
    const b = document.createElement("button"); b.type = "button"; b.className = "sc-btn sc-lang"; b.textContent = LANGS[lang].c;
    b.setAttribute("aria-haspopup", "true"); b.setAttribute("aria-expanded", "false"); b.setAttribute("aria-label", "Language · Idioma · 语言 · Język");
    const m = document.createElement("div"); m.className = "sc-langmenu"; m.hidden = true;
    for (const [k, L] of Object.entries(LANGS)){ const o = document.createElement("button"); o.type = "button"; o.lang = L.html; o.textContent = L.n;
      if (k === lang) o.setAttribute("aria-current", "true"); o.onclick = () => k === lang ? close() : window.scSetLang(k); m.appendChild(o); }
    const close = () => { m.hidden = true; b.setAttribute("aria-expanded", "false"); };
    b.onclick = e => { e.stopPropagation(); m.hidden = !m.hidden; b.setAttribute("aria-expanded", String(!m.hidden)); if (!m.hidden) m.querySelector("button").focus(); };
    document.addEventListener("click", e => { if (!w.contains(e.target)) close(); });
    w.addEventListener("keydown", e => { if (e.key === "Escape"){ close(); b.focus(); } });
    w.append(b, m); const fb = r.querySelector(".sc-fbbtn, .sc-menubtn"); fb ? r.insertBefore(w, fb) : r.appendChild(w);
    document.querySelectorAll("footer").forEach(f => { const n = f.querySelector(".sc-fextra") || f.querySelector("nav"); if (!n || n.querySelector(".sc-langlink")) return;
      for (const [k, L] of Object.entries(LANGS)){ if (k === lang) continue;
        const a = document.createElement("a"); a.href = "?lang=" + k; a.className = "sc-langlink"; a.setAttribute("translate", "no"); a.textContent = L.n; a.lang = L.html; n.appendChild(a); } });
  }
  function offer(){   // one quiet offer for readers whose browser is set to Spanish, Chinese or Polish
    if (lang !== "en") return; let seen = null; try { seen = localStorage.getItem("sc-lang-offer"); } catch (e) {}
    const want = ((navigator.language || "").toLowerCase().match(/^(es|zh|pl)/) || [])[1];
    if (seen || !want || (want === "zh" && /^zh-(tw|hk|mo|hant)/i.test(navigator.language))) return;
    const L = LANGS[want], d = document.createElement("div"); d.className = "sc-langoffer"; d.lang = L.html; d.setAttribute("role", "region"); d.setAttribute("aria-label", L.n);
    d.innerHTML = '<span></span><button type="button" class="sc-btn primary"></button><button type="button" class="sc-btn"></button>';
    d.children[0].textContent = L.offer; d.children[1].textContent = L.yes; d.children[2].textContent = L.no;
    const done = () => { try { localStorage.setItem("sc-lang-offer", "1"); } catch (e) {} d.remove(); };
    d.children[1].onclick = () => { done(); window.scSetLang(want); }; d.children[2].onclick = done;
    document.body.appendChild(d);
  }
  // Pages translated in full; on any other page a reader in another language gets one short note (once per page per visit).
  const FULL = ["/", "/2027-budget/", "/budget/2027/", "/address/", "/simulators/", "/stories/", "/stories/two-flats/", "/stories/shops/", "/stories/approved/", "/mayor/", "/mayor/money/", "/mayor/debates/", "/ballot/", "/index.html", "/wards/", "/news/", "/press/", "/progress/", "/grants/", "/404.html", "/about/", "/learn/", "/privacy/", "/terms/", "/support/", "/plans/", "/community/", "/tracker/", "/lot/", "/budget/", "/pensions/", "/bears/", "/history/", "/housing/", "/transit/", "/advertise/"];
  const fullAt = p => FULL.includes(p) || /^\/(progress|mayor)\//.test(p) || /^\/embed\//.test(p);
  function partial(){
    if (lang === "en" || fullAt(location.pathname) || document.querySelector(".sc-err404")) return;
    const k = "sc-part-" + location.pathname; try { if (sessionStorage.getItem(k)) return; } catch (e) {}
    const L = LANGS[lang], d = document.createElement("div"); d.className = "sc-langoffer"; d.setAttribute("role", "status"); d.setAttribute("translate", "no");
    d.innerHTML = '<span></span><button type="button" class="sc-btn"></button>'; d.children[0].textContent = L.part; d.children[1].textContent = L.ok;
    d.children[1].onclick = () => { try { sessionStorage.setItem(k, "1"); } catch (e) {} d.remove(); };
    document.body.appendChild(d); setTimeout(() => d.isConnected && d.children[1].click(), 9000);
  }
  function go(){ button(); offer(); partial(); if (lang !== "en") translate(); }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", () => setTimeout(go, 0)); else setTimeout(go, 0);
  if (lang === "en") return;
  document.documentElement.lang = LANGS[lang].html; document.documentElement.classList.add("sc-" + lang, "sc-tr");
  let T = null, H = null, R = [], HR = [];
  const SKIP = "script,style,code,pre,textarea,[translate=no],.sc-lang,.sc-langlink";
  let W = {};   // words used inside patterns: "{{Nov}}" in a replacement becomes W.Nov (month and day names)
  let depth = 0;   // [[text]] in a replacement: translate that piece too (exact text, then patterns, at most 3 levels deep)
  const words = v => v.replace(/\{\{([^}]+)\}\}/g, (m, w) => W[w] != null ? W[w] : w).replace(/\[\[(.*?)\]\]/g, (m, w) => { if (!w.trim()) return w; if (depth > 2) return w; depth++; const t = tr(w); depth--; return t != null ? t : w; });
  const YI = {million:1e6, billion:1e9};   // Chinese counts in 万 and 亿: $25.8 million is 2580万美元
  function tr(s){ const k = norm(s); if (!k) return null; if (T[k] != null) return T[k];
    if (lang === "zh"){ const m = k.match(/^\$([\d.,]+) (million|billion)$/); if (m){ const v = parseFloat(m[1].replace(/,/g, "")) * YI[m[2]]; return v >= 1e8 ? +(v / 1e8).toFixed(3) + "亿美元" : Math.round(v / 1e4) + "万美元"; } }
    for (const [re, to] of R) if (re.test(k)){ const v = words(k.replace(re, to)); if (v !== k) return v; }
    // a long note: sentence by sentence, but only when every sentence has a translation
    if (k.length > 30 && depth === 0){ const L = []; let a = 0, m; const cut = /([^\s]+[.!?]["”)]?) (?=[A-Z“"0-9])/g;
      while ((m = cut.exec(k))) if (!/^[("“]?(St|Jan|Feb|Mar|Apr|Aug|Sept|Oct|Nov|Dec|U\.S|vs|No|Ald|[A-Z])\.$/.test(m[1])){ L.push(k.slice(a, m.index + m[1].length)); a = m.index + m[0].length; }
      if (L.length){ L.push(k.slice(a)); depth++; const v = L.map(s => tr(s)); depth--; if (v.every(x => x != null)) return v.join(lang === "zh" ? "" : " "); } }
    return null; }
  window.scTr = s => { const v = T && tr(s); return v == null ? s : v; };   // for words drawn into pictures
  function text(n){ const k = n.parentElement && n.parentElement.dataset.i, v = (k && !n.done && T[norm(k)]) || tr(n.nodeValue); if (k) n.done = true;   // data-i: a word that means something else here has its own entry
    if (v != null && v !== norm(n.nodeValue)){ const m = n.nodeValue.match(/^\s*/)[0], e = n.nodeValue.match(/\s*$/)[0]; n.nodeValue = m + v + e; } }
  function attrs(el){ for (const a of ["aria-label", "placeholder", "title", "alt", "data-t"]){ const v = el.getAttribute && el.getAttribute(a); if (v){ const t = tr(v); if (t != null) el.setAttribute(a, t); } } }
  function walk(root){
    if (root.nodeType === 3){ if (!root.parentElement || !root.parentElement.closest(SKIP)) text(root); return; }
    if (root.nodeType !== 1 || root.closest(SKIP)) return;
    root.querySelectorAll(".nb > a.sl").forEach(a => { const nb = a.parentNode, w = nb.firstChild, p = nb.previousSibling; if (w.nodeType !== 3) return; if (p && p.nodeType === 3){ p.nodeValue += w.nodeValue; w.remove(); } else nb.before(w); });   // "…last word[arrow]": the sentence goes back in one piece
    const it = document.createTreeWalker(root, NodeFilter.SHOW_ELEMENT | NodeFilter.SHOW_TEXT, {acceptNode: n => n.nodeType === 1 && n.matches(SKIP) ? NodeFilter.FILTER_REJECT : NodeFilter.FILTER_ACCEPT});
    const todo = []; let n = root;
    do { todo.push(n); } while ((n = it.nextNode()));
    const done = new Set();
    for (const x of todo){
      if (x.nodeType === 1){
        attrs(x);
        if (H && x.childElementCount && x.childElementCount < 12){ const k = norm(x.innerHTML); let v = H[k];
          if (v == null) for (const [re, to] of HR) if (re.test(k)){ v = words(k.replace(re, to)); break; }
          if (v != null){ x.innerHTML = v; x.querySelectorAll("*").forEach(c => done.add(c)); x.childNodes.forEach(c => done.add(c)); done.add(x); continue; } }
      } else if (!done.has(x) && !(x.parentElement && done.has(x.parentElement))) text(x);
    }
    if (root.nodeType === 1) root.querySelectorAll(".nb > a.sl:first-child").forEach(a => { const p = a.parentNode.previousSibling; if (!p || p.nodeType !== 3) return; const s = p.nodeValue.trimEnd(), i = lang === "zh" ? s.length - 2 : s.lastIndexOf(" ") + 1; if (i > 0){ p.nodeValue = s.slice(0, i); a.before(s.slice(i)); } });
  }
  function translate(){
    fetch("/shape/" + lang + ".json").then(r => r.json()).then(d => {
      T = d.t || {}; H = d.h || {}; R = (d.r || []).map(([a, b]) => [new RegExp(a), b]); HR = (d.hr || []).map(([a, b]) => [new RegExp(a), b]); W = d.w || {};
      const te = document.querySelector("title"), tt = () => { const t = tr(document.title); if (t && t !== document.title) document.title = t; };
      if (te){ tt(); new MutationObserver(tt).observe(te, {childList: true, characterData: true, subtree: true}); }
      walk(document.body); window.scWalk = walk; dispatchEvent(new Event("sc-tr"));   // scWalk: translate something a page just built, before it is measured
      let q = new Set(), busy = false;
      new MutationObserver(ms => { for (const m of ms){ if (m.type === "characterData") q.add(m.target); else m.addedNodes.forEach(x => q.add(x)); }
        if (!busy){ busy = true; requestAnimationFrame(() => { busy = false; const L = [...q]; q = new Set(); L.forEach(x => x.isConnected && walk(x)); }); } })
        .observe(document.body, {childList: true, subtree: true, characterData: true});
    }).catch(() => {});
  }
})();

/* Cloudflare Web Analytics on every page: counts page views, no cookies, nothing personal. Only on shapechicago.city (its own
   Web Analytics site, set to "JS Snippet installation" so Cloudflare doesn't add a second copy); off on the workers.dev
   preview, claude.ai previews and local files. */
(function(){
  const CF_TOKEN = "4c952e5d784e48f3af91e460f80d0a17";
  if (location.protocol !== "https:" || !/(^|\.)shapechicago\.city$/.test(location.hostname)) return;
  if (document.querySelector('script[src*="cloudflareinsights"]') || document.documentElement.classList.contains("camp")) return;   // campaigns' private budget links aren't counted
  const b = document.createElement("script"); b.defer = true; b.src = "https://static.cloudflareinsights.com/beacon.min.js";
  b.setAttribute("data-cf-beacon", JSON.stringify({token: CF_TOKEN, spa: false})); document.head.appendChild(b);
})();

/* "Your address": the address page, the lot tool and the grants finder share one address. Any element with [data-atabs] becomes a tab row
   linking the three, each carrying ?q=<address>. Pages call window.scSetAddr(label) when someone picks an address; the address is
   kept in this browser (localStorage "sc-addr") so the next tab opens on it. */
(function(){
  const TABS = [["/address/", "Overview", "Overview"], ["/lot/", "Zoning and rules", "Zoning"], ["/grants/", "Grants and assistance", "Grants"]];   // long and phone labels
  const get = () => { try { return localStorage.getItem("sc-addr") || ""; } catch(e){ return ""; } };
  function draw(){
    const a = get();
    document.querySelectorAll("[data-atabs]").forEach(el => {
      const here = location.pathname.replace(/index\.html$/, "");
      el.innerHTML = `<span class="sc-athd">Your address${a ? ": <b translate=\"no\"></b>" : ""}</span><span class="sc-atl">` + TABS.map(([h, n, sh]) =>
        `<a href="${h}${a ? "?q=" + encodeURIComponent(a) : ""}"${here === h ? ' aria-current="page"' : ""}><span class="sc-atlong">${n}</span><span class="sc-atshort">${sh}</span></a>`).join("") + "</span>";
      const b = el.querySelector("b"); if (b) b.textContent = a;
    });
  }
  window.scSetAddr = label => { if (!label) return; try { localStorage.setItem("sc-addr", label); } catch(e){} draw(); };
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", draw); else draw();
  addEventListener("pageshow", draw);
})();

/* Skip link: the first Tab on any page jumps past the header to the page's content (main, or the tool panel on map pages). */
(function(){
  function add(){
    if (document.querySelector(".sc-skip")) return;
    const t = document.querySelector("main, #panel, aside#panel, .sheet, .panel, [role=main]"); if (!t) return;
    if (!t.id) t.id = "sc-main"; if (!t.hasAttribute("tabindex")) t.setAttribute("tabindex", "-1");
    const a = document.createElement("a"); a.className = "sc-skip"; a.href = "#" + t.id; a.textContent = "Skip to content";
    a.addEventListener("click", e => { e.preventDefault(); t.focus({preventScroll:false}); t.scrollIntoView({block:"start"}); });
    document.body.prepend(a);
  }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", add); else add();
})();

/* The brand is only a star on narrow headers, so it carries its name for screen readers too. */
document.querySelectorAll(".sc-head .sc-brand").forEach(a => a.setAttribute("aria-label", "Shape Chicago"));
/* What the header drops when it runs out of room, always in the same order: first the "Not affiliated…" line (html.sc-nofan; the
   footer's or the tool's own copy, .sc-fanline, says it instead), then "Race for mayor" becomes "Mayor" (sc-short), then the words
   "Shape Chicago" (class sc-tight, only the star stays), then some air around the tabs (sc-snug) and the buttons (sc-slim, an upright iPad). The page tabs are never cut off.
   The last three are decided the same way on every page: each one leaves room for the fullest header on the site (Housing and Transit
   also have Sources and Share), so at any one width the name and the tabs look the same everywhere. */
(function(){
  function fit(){
    const H = document.documentElement, heads = [...document.querySelectorAll(".sc-head")];
    heads.forEach(h => {
      const b = h.querySelector(".sc-brand"), r = h.querySelector(".sc-r"), n = h.querySelector(".sc-nav"), fan = h.querySelector(".sc-fan"); if (!b || !r) return;
      let g = h.querySelector(".sc-ghost");
      if (!g && !h.querySelector(".sc-share")){ g = document.createElement("div"); g.className = "sc-ghost"; g.setAttribute("aria-hidden", "true"); g.innerHTML = '<span class="sc-btn">Sources</span><span class="sc-btn sc-share">Share</span>'; h.append(g); }
      H.classList.remove("sc-nofan"); h.classList.remove("sc-short", "sc-tight", "sc-snug", "sc-slim");
      if (!n || !n.offsetWidth) return;   // phones: the star, the name and Menu always fit
      H.classList.add("sc-nofan");
      const s = getComputedStyle(h), room = h.clientWidth - parseFloat(s.paddingLeft) - parseFloat(s.paddingRight) - 12 - r.offsetWidth - (g ? g.offsetWidth + 8 : 0);
      const full = () => b.offsetWidth + parseFloat(getComputedStyle(b.parentNode).columnGap || 0) + Math.max(n.scrollWidth, n.offsetWidth) > room + 1;
      if (full()) h.classList.add("sc-short");
      if (full()) h.classList.add("sc-tight");
      if (full()) h.classList.add("sc-snug");
      if (full()) h.classList.add("sc-slim");
      if (!fan || h.classList.contains("sc-tight")) return;
      H.classList.remove("sc-nofan");
      if (b.getBoundingClientRect().right > r.getBoundingClientRect().left - 6 || n.scrollWidth > n.clientWidth + 2) H.classList.add("sc-nofan");
    });
  }
  let q = 0; const later = () => { if (!q) q = requestAnimationFrame(() => { q = 0; fit(); }); };
  // buttons added after load (feedback, language) and a wider language can squeeze the tabs too
  const go = () => { fit(); const h = document.querySelector(".sc-head"); if (h) new MutationObserver(later).observe(h, {childList:true, subtree:true, characterData:true}); setTimeout(fit, 400); setTimeout(fit, 1500); };
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", go); else go();
  addEventListener("resize", fit); addEventListener("load", fit); if (document.fonts) document.fonts.ready.then(fit);
})();


/* The River star's three sides: north, south, west (tools/art/riverstar.py). scSides("w") draws it with one side lit;
   SIDE = which side of the river each ward is on, from its land (a side counts from a fifth of the ward). */
window.scStar3 = ["M12 0L14.57 7.55L22.39 6L18.09 10.92L12.45 10.92L12.21 10.86L11.99 10.66L9.67 6.83Z", "M22.39 18L14.57 16.45L12 24L9.83 17.62L11.16 15.56L11.78 14.39L12.21 13.38L12.43 13.15L12.68 13.08L18.09 13.08Z", "M1.61 18L6.86 12L1.61 6L7.36 7.14L8.62 9.3L10.27 12.01L10.3 12.25L10.19 12.59L9.97 13.15L9.61 13.9L8.81 15.26L7.78 16.78Z"];
window.scSides = lit => `<svg class="sc-sides" viewBox="0 0 24 24" aria-hidden="true">${window.scStar3.map((d, i) => `<path${lit.includes("nsw"[i]) ? ' class="on"' : ""} d="${d}"/>`).join("")}</svg>`;
window.scWardSide = w => "w n s s s s s s s s s s s s s s s s s s s ws s w w w w w w w w nw w ws w w w w w n w ns n n w n n n n n".split(" ")[w - 1] || "";
/* The three sides fly in and lock together over an element: a balanced budget. Nothing moves for people who turn motion off. */
window.scLock = el => {
  if (!el || matchMedia("(prefers-reduced-motion: reduce)").matches) return;
  const r = el.getBoundingClientRect(), d = document.createElement("div"); d.className = "sc-lock"; d.setAttribute("aria-hidden", "true");
  d.style.left = Math.min(innerWidth - 80, Math.max(80, r.left + r.width / 2)) + "px"; d.style.top = Math.min(innerHeight - 90, Math.max(150, r.top + r.height * .46)) + "px";
  d.innerHTML = `<svg viewBox="0 0 24 24">${window.scStar3.map(p => `<path d="${p}"/>`).join("")}</svg>`; document.body.appendChild(d); setTimeout(() => d.remove(), 2600);
};
/* Reading star: on a story, the logo in the header fills in one side at a time as you scroll, and is whole at the end. */
(function(){
  if (!/^\/stories\/[^/]+\/?(index\.html)?$/.test(location.pathname)) return;
  const go = () => {
    const a = document.querySelector(".sc-head .sc-brand svg"), m = document.querySelector("main"); if (!a || !m) return;
    const t = document.createElement("template"); t.innerHTML = window.scSides(""); const s = t.content.firstChild; s.classList.add("sc-read");
    s.insertAdjacentHTML("beforeend", window.scStar3.map(p => `<path class="f" d="${p}"/>`).join("")); a.replaceWith(s);
    const [n, so, w] = s.querySelectorAll(".f"); let done = false, tick = 0;
    const put = () => { tick = 0; const end = m.getBoundingClientRect().bottom + scrollY - innerHeight, p = end <= 0 ? 1 : Math.min(1, Math.max(0, scrollY / end));
      n.style.opacity = 1; w.style.opacity = Math.min(1, Math.max(0, (p - .08) / .42)); so.style.opacity = Math.min(1, Math.max(0, (p - .5) / .48));
      if (p > .985 && !done){ done = true; s.classList.add("sc-done"); } };
    const ask = () => { if (!tick) tick = requestAnimationFrame(put); };
    addEventListener("scroll", ask, {passive: true}); addEventListener("resize", ask); put();
  };
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", go); else go();
})();
/* Clay motion on every page (Nov. 12, 2026; samples at /preview/motion/). Off for people who turn motion off.
   - Waiting: any text that reads "Loading…" becomes the turning star (inline) or, for a page-sized wait (.empty, a hero),
     the mid-rise going up floor by floor. scLoading(text, "rise"|"train"|"star") returns the same markup for scripts.
   - Pop-in: clay pictures inside [data-popin] pop in one after another when they scroll into view.
   - A+ burst: scBurst(element) stamps clay stars out from an element (a balanced budget, a right answer).
   Housing keeps its own loader and confetti. */
(function(){
  const RM = matchMedia("(prefers-reduced-motion: reduce)").matches, A = "/shape/art/motion/";
  const STAR3 = window.scStar3;
  const SZ = {rise: [192, 142], train: [280, 130], star: [56, 53]};
  window.scLoading = (t, k) => { k = k || "star"; const [w, h] = SZ[k];
    const src = RM ? A + (k === "star" ? "star_still.png" : k + "_still.png") : A + k + ".webp";
    return k === "star" ? `<span class="sc-spinrow" role="status"><svg class="sc-spin" viewBox="0 0 24 24" width="26" height="26" aria-hidden="true">${STAR3.map(d => `<path d="${d}"/>`).join("")}</svg>${t}</span>`
      : `<div class="sc-loading" role="status"><img src="${src}" alt="" width="${w}" height="${h}"><span>${t}</span></div>`; };
  const RX = /^(Loading|Checking|Cargando|Comprobando|Wczytywanie|Ładowanie|Sprawdzanie|正在加载|加载中|正在检查).*(…|\.\.\.)$/;
  function up(root){
    if (!root.querySelectorAll) return;
    root.querySelectorAll("p,div,li,h1,span,b").forEach(el => {
      if (el.children.length || el.closest(".sc-loading,.sc-spinrow,#loading,.ldcard,.loading,[data-noload]")) return;
      const t = (el.textContent || "").trim(); if (!t || t.length > 90 || !RX.test(t)) return;
      const big = el.matches(".empty") || !!el.closest(".hero"); if (el._scWait) return; el._scWait = true;
      setTimeout(() => { el._scWait = false; if (el.isConnected && !el.children.length && RX.test((el.textContent || "").trim())) el.innerHTML = window.scLoading(el.textContent.trim(), big ? "rise" : "star"); }, 600);      // most waits are shorter than the picture takes to arrive
    });
  }
  function popin(root){
    (root.querySelectorAll ? root.querySelectorAll("[data-popin]:not(.sc-popready,[data-popin=done])") : []).forEach(c => {
      c.classList.add("sc-popready"); if (RM) { c.classList.add("sc-popgo"); return; }
      // threshold 0: a tall grid (the home tools on a phone) is never 25% on screen, so it never popped in
      const show = () => { c.classList.add("sc-popgo"); io.disconnect(); setTimeout(() => c.classList.remove("sc-popready", "sc-popgo"), 1100); c.dataset.popin = "done"; };
      const io = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) show(); }), {threshold: 0, rootMargin: "0px 0px 80px 0px"});
      io.observe(c); setTimeout(() => { if (c.dataset.popin !== "done" && c.getBoundingClientRect().top < innerHeight * 2) show(); }, 2500);
    });
  }
  window.scBurst = el => {
    if (RM || !el) return; const r = el.getBoundingClientRect(), box = document.createElement("div"); box.className = "sc-burst";
    box.style.left = (r.left + r.width / 2) + "px"; box.style.top = (r.top + r.height / 2) + "px";
    for (let k = 0; k < 14; k++){ const i = document.createElement("i"), a = k / 14 * Math.PI * 2 + Math.random() * .3, d = 70 + Math.random() * 60;
      i.style.cssText = `--x:${Math.cos(a) * d}px;--y:${Math.sin(a) * d * .8}px;--r:${(Math.random() - .5) * 540}deg;animation-delay:${Math.random() * .1}s`; box.appendChild(i); }
    document.body.appendChild(box); el.classList.remove("sc-stamp"); void el.offsetWidth; el.classList.add("sc-stamp"); setTimeout(() => box.remove(), 1400);
  };
  function go(){ up(document.body); popin(document.body);
    new MutationObserver(ms => ms.forEach(m => m.addedNodes.forEach(n => { if (n.nodeType === 1){ up(n.parentNode || n); popin(n);
      const g = n.matches && n.matches("b.good") ? n : n.querySelector && n.querySelector("b.good"); if (g && /^Right/.test(g.textContent)) window.scBurst(g); } }))).observe(document.body, {childList: true, subtree: true}); }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", go); else go();
})();

/* Switch rows slide (Nov. 13, 2026): in every gray switch row (.sc-seg .seg .seg2 .tabs .stabs) the navy highlight
   glides to the option you pick instead of jumping. One absolutely placed pill (.sc-thumb) follows the picked button;
   the buttons themselves go transparent (html .sc-slide in shape.css). Red when the picked option is .hard. */
(function(){
  if (window.scSlideOn) return; window.scSlideOn = true;
  const TRACK = ".sc-seg,.seg,.seg2,.tabs,.stabs,.opts,.chips,.chiprow,.bfilt,.tiers,.vote";
  // gray switch rows always show one pick; chip and tile groups (.opts .chips .chiprow .bfilt .tiers .vote) slide only
  // while exactly one option is picked (a multi-pick group keeps its own colors), and the pill copies the chip's corners
  const ROWS = ".sc-seg,.seg,.seg2,.tabs,.stabs";
  const PICK = '[aria-pressed="true"],[aria-checked="true"],[aria-selected="true"],[aria-current="page"],.on';
  const ok = t => !t.closest(".sc-head,dialog.sc-menu") && !t.classList.contains("sc-noslide");
  const ro = "ResizeObserver" in window ? new ResizeObserver(es => es.forEach(e => place(e.target))) : null;
  // pages that redraw a row (innerHTML) drop the pill and often the row itself: remember where each row's pill was
  // (keyed by the row's id, or its nearest id'd ancestor + position) so a redrawn row's new pill starts there and slides
  const MEMO = new Map();
  function rowKey(t){
    if (t.id) return "#" + t.id;
    const a = t.parentElement && t.parentElement.closest("[id]"), root = a || document.body;
    return (a ? "#" + a.id : "body") + ">" + [...root.querySelectorAll(TRACK)].indexOf(t);
  }
  function thumb(t){
    let th = t.querySelector(":scope > .sc-thumb");
    if (!th){ th = document.createElement("span"); th.className = "sc-thumb"; th.setAttribute("aria-hidden", "true"); t.insertBefore(th, t.firstChild); th._new = true; }
    return th;
  }
  function place(t){
    if (![...t.children].some(c => c.tagName === "BUTTON")) return;
    const th = thumb(t);
    const picks = [...t.children].filter(c => c.tagName === "BUTTON" && c.matches(PICK) && c.offsetParent !== null && !c.classList.contains("sc-switch"));
    const b = picks.length === 1 || t.matches(ROWS) ? picks[0] : null;
    t.classList.toggle("sc-one", !!b);
    if (!b || !b.offsetWidth){ th.style.opacity = "0"; return; }
    th.style.borderRadius = getComputedStyle(b).borderRadius;
    const first = th.style.opacity !== "1", key = rowKey(t), was = MEMO.get(key);
    const now = {x: b.offsetLeft, y: b.offsetTop, w: b.offsetWidth, h: b.offsetHeight, t: Date.now()};
    const set = r => { th.style.width = r.w + "px"; th.style.height = r.h + "px"; th.style.transform = "translate(" + r.x + "px," + r.y + "px)"; };
    th.classList.toggle("hard", b.classList.contains("hard"));
    if (first && th._new && was && (was.x !== now.x || was.y !== now.y)){
      th.style.transition = "none"; set(was); th.style.opacity = "1"; th.offsetWidth; th.style.transition = "";
      requestAnimationFrame(() => set(now));
    } else {
      if (first) th.style.transition = "none";
      set(now); th.style.opacity = "1";
      if (first){ th.offsetWidth; th.style.transition = ""; }
    }
    th._new = false; MEMO.set(key, now);
  }
  function arm(t){
    if (t.dataset.scSlide || !ok(t)) return;
    if (t.querySelector(":scope > .sc-switch")) return;
    if (![...t.children].some(c => c.tagName === "BUTTON")) return;
    t.dataset.scSlide = "1"; t.classList.add("sc-slide");
    if (getComputedStyle(t).position === "static") t.style.position = "relative";
    new MutationObserver(ms => { if (ms.some(m => !(m.target.classList && m.target.classList.contains("sc-thumb")))) place(t); }).observe(t, {subtree:true, childList:true, attributes:true, attributeFilter:["aria-pressed","aria-checked","aria-selected","aria-current","class","hidden","style"]});
    if (ro){ ro.observe(t); [...t.children].forEach(c => c.tagName === "BUTTON" && ro.observe(c)); }
    place(t); requestAnimationFrame(() => place(t));
  }
  const scan = root => (root.querySelectorAll ? root.querySelectorAll(TRACK) : []).forEach(arm);
  let q = 0; const later = () => { if (q) return; q = requestAnimationFrame(() => { q = 0; scan(document); }); };
  const go = () => { scan(document); new MutationObserver(later).observe(document.body, {childList:true, subtree:true}); };
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", go); else go();
  window.addEventListener("load", () => document.querySelectorAll(".sc-slide").forEach(place));
  if (document.fonts && document.fonts.ready) document.fonts.ready.then(() => document.querySelectorAll(".sc-slide").forEach(place));
})();

/* Page pills slide across pages (Nov. 14, 2026): the navy pill on the header's current page and on the address tabs
   (Zoning | Grants) moves from where it was on the last page to where it is on this one, instead of jumping. One span
   (.sc-pagepill) sits behind the current item; on pagehide its spot is saved, and the next page starts it there. */
(function(){
  if (window.scPagePill) return; window.scPagePill = true;
  const KEY = "sc-pill", reduce = matchMedia("(prefers-reduced-motion: reduce)").matches;
  const tracks = () => [["nav", document.querySelector(".sc-head .sc-nav")], ["atab", document.querySelector(".sc-atl")]].filter(x => x[1]);
  const cur = t => t.querySelector(':scope > a[aria-current="page"]');
  function rect(t, el){ const a = t.getBoundingClientRect(), b = el.getBoundingClientRect(); return {x: b.left - a.left + t.scrollLeft, y: b.top - a.top + t.scrollTop, w: b.width, h: b.height}; }
  function put(p, r){ p.style.width = r.w + "px"; p.style.height = r.h + "px"; p.style.transform = `translate(${r.x}px,${r.y}px)`; }
  let saved = {}; try { const s = JSON.parse(sessionStorage.getItem(KEY) || "null"); if (s && Date.now() - s.t < 4000) saved = s.r; sessionStorage.removeItem(KEY); } catch (e) {}
  function setup(){
    tracks().forEach(([k, t]) => {
      const el = cur(t); if (!el || t.querySelector(":scope > .sc-pagepill")) return;
      if (getComputedStyle(t).position === "static") t.style.position = "relative";
      const p = document.createElement("span"); p.className = "sc-pagepill"; p.setAttribute("aria-hidden", "true");
      t.insertBefore(p, t.firstChild); t.classList.add("sc-haspill");
      const now = rect(t, el), from = saved[k];
      if (from && !reduce && (Math.abs(from.x - now.x) > 2 || Math.abs(from.w - now.w) > 2)){
        p.style.transition = "none"; t.classList.add("sc-pillgo"); put(p, from); p.offsetWidth; p.style.transition = "";
        let done = false; const go = () => { if (!done){ done = true; t.classList.remove("sc-pillgo"); put(p, rect(t, el)); } };
        requestAnimationFrame(go); setTimeout(go, 80);          // a hidden tab never runs rAF
      } else put(p, now);
      const re = () => put(p, rect(t, el));
      if ("ResizeObserver" in window) new ResizeObserver(re).observe(t); addEventListener("resize", re);
      if (document.fonts && document.fonts.ready) document.fonts.ready.then(re);
      addEventListener("load", re); addEventListener("pageshow", re); setTimeout(re, 700);
    });
  }
  addEventListener("pagehide", () => {
    const r = {}; tracks().forEach(([k, t]) => { const el = cur(t); if (el) r[k] = rect(t, el); });
    try { sessionStorage.setItem(KEY, JSON.stringify({t: Date.now(), r})); } catch (e) {}
  });
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", setup); else setup();
})();

/* Clay pictures that move (shape/alive.js): every page gets them. */
(function(){ if (document.querySelector("script[data-alive]")) return; const s = document.createElement("script"); s.src = "/shape/alive.js"; s.async = true; s.dataset.alive = ""; document.head.appendChild(s); })();

/* "Jan. 13" never breaks across two lines: the space in a date becomes one that doesn't wrap (English only; other languages set their own dates). */
(function(){
  if (window.scLang && window.scLang !== "en") return;
  const RE = /\b(Jan\.|Feb\.|March|April|May|June|July|Aug\.|Sept\.|Oct\.|Nov\.|Dec\.) (?=\d{1,2}\b)/g, SKIP = "script,style,textarea,select,code,pre";
  const one = n => { const v = n.nodeValue; if (v.length > 5 && RE.test(v)){ RE.lastIndex = 0; n.nodeValue = v.replace(RE, "$1\u00a0"); } RE.lastIndex = 0; };
  const glue = r => { if (r.nodeType === 3){ if (r.parentElement && !r.parentElement.closest(SKIP)) one(r); return; } if (r.nodeType !== 1 || r.closest(SKIP)) return;
    const w = document.createTreeWalker(r, NodeFilter.SHOW_TEXT), L = []; while (w.nextNode()) L.push(w.currentNode); L.forEach(n => n.parentElement && !n.parentElement.matches(SKIP) && one(n)); };
  const go = () => { glue(document.body); let q = new Set(), busy = false;
    new MutationObserver(ms => { ms.forEach(m => m.addedNodes.forEach(n => q.add(n))); if (!busy && q.size){ busy = true; requestAnimationFrame(() => { busy = false; const L = [...q]; q = new Set(); L.forEach(n => n.isConnected && glue(n)); }); } }).observe(document.body, {childList: true, subtree: true}); };
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", go); else go();
})();

/* The arrow at the end of a link never sits on a line by itself: "See the route ›" keeps its last word with it. */
(() => {
  const tie = () => document.querySelectorAll("a,button,b").forEach(e => { const n = e.lastChild; if (n && n.nodeType === 3 && /\S[ \n]+›\s*$/.test(n.nodeValue)) n.nodeValue = n.nodeValue.replace(/[ \n]+›\s*$/, "\u00a0›"); });
  document.readyState === "loading" ? document.addEventListener("DOMContentLoaded", tie) : tie(); addEventListener("sc-tr", tie);
})();
