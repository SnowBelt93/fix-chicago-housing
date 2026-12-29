/* The transit and housing simulators, opened from a campaign's plan (?plan, campaign/form.js): one bar in place of the site's header, with a button that hands
   the map back to the form in the other tab. It travels through this browser's storage; the campaign's private link never reaches this page. */
"use strict";
(() => {
  const k = location.pathname.startsWith("/transit") ? "t" : "h"; let a = null; try { a = JSON.parse(localStorage.getItem("sc-camp-ask") || "null"); } catch (e){}
  if (!a || a.k !== k || Date.now() - a.t > 2 * 864e5) return;
  const st = document.createElement("style"); st.textContent = `.cmb{position:fixed;left:0;right:0;top:0;z-index:400;box-sizing:border-box;background:var(--sc-ink,#1a1d21);color:#fff;display:flex;align-items:center;gap:6px 16px;padding:0 20px;font:500 15px/1.35 var(--sc-font,system-ui)}.cmb p{margin:0;flex:1;min-width:0}.cmb button{all:unset;box-sizing:border-box;cursor:pointer;background:#fff;color:var(--sc-ink,#1a1d21);font:600 15px/1.2 var(--sc-font,system-ui);border-radius:999px;padding:0 18px;min-height:40px;display:inline-flex;align-items:center;white-space:nowrap}.cmb button:hover{background:#e6eef7}.cmb button:focus-visible{outline:3px solid #7fb2dc;outline-offset:2px}@media (max-width:620px){.cmb{padding:0 12px;font-size:14px}.cmb button{padding:0 14px}}`; document.head.append(st);
  const b = document.createElement("div"); b.className = "cmb"; b.setAttribute("role", "region"); b.setAttribute("aria-label", "Your campaign’s plan");
  b.innerHTML = `<p role="status">${k === "t" ? "Draw your lines, then add the map to your plan." : "Set your zoning, then add the map to your plan."}</p><button type="button">Add to your plan</button>`; document.body.append(b);
  const h = document.querySelector(".sc-head"), size = () => b.style.height = Math.max(48, h ? Math.ceil(h.getBoundingClientRect().bottom) : 0) + "px", say = t => b.querySelector("p").textContent = t; size(); addEventListener("resize", size); addEventListener("load", size); if (h) h.inert = true;
  b.querySelector("button").onclick = () => { let p = null; try { p = window.scPlanOut && scPlanOut(); } catch (e){}
    if (!p || !p.code) return say(k === "t" ? "Add a line first." : "Change some zoning first.");
    try { localStorage.setItem("sc-camp-map", JSON.stringify({k, code:p.code, stats:p.stats || {}, t:Date.now()})); say("Added. Close this tab to go back to your plan, or change the map and add it again."); } catch (e){ say("This browser won’t let us pass the map along. Copy the Share link and email it to us instead."); } };
})();
