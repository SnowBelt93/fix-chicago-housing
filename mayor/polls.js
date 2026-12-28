/* Race for mayor: the polls (one at a time, rows slide to their new places), and how many days until each debate. */
(function(){
  const $ = id => document.getElementById(id), CALM = matchMedia("(prefers-reduced-motion: reduce)").matches;

  /* ---- the debates: drop the ones that are over, count down to the next. Chicago's date, not the reader's ---- */
  const now = new URLSearchParams(location.search).get("day") || new Intl.DateTimeFormat("en-CA", {timeZone: "America/Chicago"}).format(new Date()), days = d => Math.round((Date.parse(d) - Date.parse(now)) / 864e5);
  if ($("ds")){ let first = true; $("ds").querySelectorAll("li").forEach(l => { const n = days(l.dataset.d); if (n < 0){ l.classList.add("past"); return; } l.querySelector(".dl").textContent = n === 0 ? "Today" : n === 1 ? "Tomorrow" : `In ${n} days`; l.querySelector(".dl").classList.toggle("soon", n <= 3); first = false; }); if (first){ const h = $("next"); $("ds").hidden = true; if (h) h.hidden = true; } }

  const po = $("po"); if (!po) return;
  const D = JSON.parse($("pj").textContent), pl = $("pl"), li = {}, name = {}, O = JSON.parse($("md").textContent).c.map(c => c[0]);
  JSON.parse($("md").textContent).c.forEach(c => name[c[0]] = c[1].split(" ").pop());
  const pc = v => v < .5 ? "<1%" : Math.floor(v + .5) + "%", esc = t => String(t).replace(/[&<>"]/g, c => ({"&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;"}[c]));
  pl.querySelectorAll("li").forEach(l => li[l.dataset.k] = l);
  const row = (k, cls, html) => { if (!li[k]){ const l = document.createElement("li"); l.dataset.k = k; l.className = cls; l.innerHTML = `${html}<span class="pb"><i style="width:0"></i></span><em></em>`; li[k] = l; } return li[k]; };
  let id = Object.keys(D)[0], two = false;
  function put(k, v, moe){
    const l = li[k], b = l.querySelector(".pb"); let u = b.querySelector("u"); l.querySelector("em").textContent = pc(v); b.querySelector("i").style.width = 2 * v + "%";
    if (moe){ const m = moe * 2 * Math.sqrt(v / 100 * (1 - v / 100)), a = Math.max(0, v - m); if (!u){ u = document.createElement("u"); b.append(u, document.createElement("s")); } b.querySelector("i").style.width = 2 * a + "%"; u.style.cssText = `left:${2 * a}%;width:${2 * (v + m - a)}%`; b.querySelector("s").style.left = 2 * v + "%"; } else if (u){ u.remove(); b.querySelector("s").remove(); }
  }
  function show(){
    const p = D[id], q = two && p.b || p.a, was = {}; Object.keys(li).forEach(k => { if (li[k].isConnected && !li[k].hidden) was[k] = li[k].getBoundingClientRect().top; });
    const rest = "rest", K = O.filter(k => k in q.r).sort((a, b) => q.r[b] - q.r[a] || O.indexOf(a) - O.indexOf(b)), n = p.n[1] || (two ? O.length - K.length : 0);
    Object.values(li).forEach(l => l.hidden = true); const L = ["Not sure", ...K]; put("Not sure", q.u); K.forEach(k => put(k, q.r[k], q.m));
    if (q.o){ row(rest, "ns", "<span></span>").firstChild.textContent = `${n} others`; put(rest, q.o); L.push(rest); }
    L.forEach(k => { li[k].hidden = false; pl.appendChild(li[k]); });
    $("ps").innerHTML = `<h2>${esc(q.s[0])}</h2><p class="bd">${esc(q.s[1])}</p>`; $("pd").innerHTML = p.f; $("pw").hidden = !p.b; po.classList.toggle("two", !!(two && p.b)); $("pn").innerHTML = q.m ? "The lighter part is the margin of error. The real number could be anywhere in it." : p.n[0] || (q.o && !two ? "The others are lumped together in the write-up." : "");
    $("pt").querySelectorAll("button").forEach(b => b.setAttribute("aria-pressed", b.dataset.p === id)); $("pw").querySelectorAll("button").forEach(b => b.setAttribute("aria-pressed", (b.dataset.v === "2") === !!(two && p.b)));
    if (!CALM) L.forEach(k => { const y = was[k] - li[k].getBoundingClientRect().top; if (!(k in was)) li[k].animate([{opacity: 0}, {opacity: 1}], {duration: 380}); else if (Math.abs(y) > 2) li[k].animate([{transform: `translateY(${y}px)`}, {transform: "none"}], {duration: 620, easing: "cubic-bezier(.3,.7,.25,1)"}); });
  }
  if (innerWidth > 900) po.querySelector(".old").open = true;
  $("pt").querySelectorAll("button").forEach(b => b.onclick = () => { id = b.dataset.p; two = false; show(); });
  $("pw").querySelectorAll("button").forEach(b => b.onclick = () => { two = b.dataset.v === "2"; show(); });
  if (!CALM && "IntersectionObserver" in window){ pl.classList.add("wait"); const o = new IntersectionObserver(e => { if (e[0].isIntersecting){ o.disconnect(); pl.classList.remove("wait"); } }, {threshold: .15}); o.observe(pl); }
})();
