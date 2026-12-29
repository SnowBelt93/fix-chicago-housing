/* What the home page opens with. The dates come from tools/progress/build.py (DECISIONS); this picks by today's date in Chicago: the vote marked first (the mayor's race), or else the nearest one inside its own lead time, takes over the
   top of the page, with the next nearest as a link beside its button, and when nothing is close our newest story stays there. The next four dates always show in the row under the picture. ?day=2027-01-14 shows any day. */
(function(){
  const L = window.SC_DATES || [], q = new URLSearchParams(location.search).get("day"), now = /^\d{4}-\d\d-\d\d$/.test(q || "") ? q : new Intl.DateTimeFormat("en-CA", {timeZone: "America/Chicago"}).format(new Date());
  const left = d => Math.round((Date.parse(d + "T12:00Z") - Date.parse(now + "T12:00Z")) / 864e5), D = L.map(x => ({...x, k: left(x.d)})).filter(x => x.k >= 0).sort((a, b) => a.k - b.k);
  const esc = s => String(s).replace(/[&<>"]/g, c => ({"&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;"}[c])), days = k => k + (k === 1 ? " day" : " days");
  const near = x => x.lead && x.k <= x.lead, top = D.find(x => x.first && near(x)) || D.find(near), also = top && top.first && D.find(x => x !== top && near(x)), box = document.querySelector(".hh.lead");
  if (top && box){
    const a = box.querySelector("a.bigbtn"), was = box.querySelector(".why"); if (was) was.remove(); box.querySelector("h1").textContent = top.k ? top.big.replace("{n}", days(top.k)) : top.last;
    a.href = top.u; a.querySelector("span").textContent = top.cta;
    const w = document.createElement("p"); w.className = "why"; const say = top.say || top.c; w.textContent = say + (/[.?!]$/.test(say) ? "" : "."); a.before(w);
    const r = document.createElement("div"); r.className = "btns2"; a.before(r); r.append(a); const al = also ? [also.p, (also.k ? also.big.replace("{n}", days(also.k)) : also.last).replace(/\.$/, "")] : top.u !== top.p ? [top.p, top.u === "/mayor/" ? "What’s on the ballot" : "How it gets decided"] : null;
    if (al) r.insertAdjacentHTML("beforeend", `<a class="al" href="${esc(al[0])}">${esc(al[1])}</a>`);
  }
  window.scDates = function(){
    if (top){ const s = document.getElementById("stA"), m = document.getElementById("stM"); if (s) s.hidden = false; if (m && top.u === "/mayor/") m.hidden = true; }   // the row of stories never repeats the big picture
    const e = document.getElementById("dts"); if (!e || !D.some(x => x !== top)) return;
    e.innerHTML = D.filter(x => x !== top || !box).slice(0, 4).map(x => `<a href="${esc(x.p)}"${x.k <= 3 ? ' class="soon"' : ""}><span class="n${x.k ? "" : " now"}">${x.k ? x.k + `<small>${x.k === 1 ? "day" : "days"}</small>` : "Today"}</span><b>${esc(x.n)}</b><span class="x">${esc(x.c)}.</span></a>`).join("");
    document.getElementById("dates").hidden = false;
  };
  document.readyState === "loading" ? document.addEventListener("DOMContentLoaded", window.scDates) : window.scDates();
})();
