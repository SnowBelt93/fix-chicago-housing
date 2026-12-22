/* Which Chicago is it right now? Season, hour and the calendar, set before the first paint. SCWhen.look -> "winter-night". */
(function(){
  const city = document.getElementById("city"), q = new URLSearchParams(location.search).get("look");
  const chi = d => new Date(d.toLocaleString("en-US", {timeZone: "America/Chicago"}));
  function sun(d){                                                                          // sunrise and sunset in Chicago, in local hours (good to a few minutes)
    const t = chi(d), off = Math.round((t - new Date(d.toLocaleString("en-US", {timeZone: "UTC"}))) / 36e5), day = Math.floor((t - new Date(t.getFullYear(), 0, 0)) / 864e5), B = 2 * Math.PI * (day - 81) / 364;
    const eq = 9.87 * Math.sin(2 * B) - 7.53 * Math.cos(B) - 1.5 * Math.sin(B), dec = 23.45 * Math.PI / 180 * Math.sin(2 * Math.PI * (284 + day) / 365), lat = 41.88 * Math.PI / 180;
    const H = Math.acos((Math.sin(-.833 * Math.PI / 180) - Math.sin(lat) * Math.sin(dec)) / (Math.cos(lat) * Math.cos(dec))) * 12 / Math.PI, noon = 12 - eq / 60 + 87.63 / 15 + off; return [noon - H, noon + H];
  }
  function season(d){
    const t = chi(d), m = t.getMonth(), n = t.getDate(), wd = t.getDay();
    if (m === 11 || (m === 0 && n <= 6)) return "holiday";
    if (m === 2 && n <= 17 && (n === 17 || (wd === 6 && n + 7 > 17))) return "green";        // the river is dyed the Saturday on or before St. Patrick's Day
    return m < 2 ? "winter" : m < 5 ? "spring" : m < 8 || (m === 8 && n < 22) ? "summer" : "fall";
  }
  function hour(d){ const t = chi(d), h = t.getHours() + t.getMinutes() / 60, [r, s] = sun(d); return h < r - .3 || h > s + .4 ? "night" : h < r + .6 || h > s - .9 ? "gold" : "day"; }
  function fix(s, h){ return s === "green" && h !== "day" ? "spring-" + h : s + "-" + h; }
  const now = new Date(), W = window.SCWhen = {season, hour, sun, fix, chi, look: /^(spring|summer|fall|winter|holiday)-(day|gold|night)$|^green-day$/.test(q || "") ? q : fix(season(now), hour(now))};
  city.dataset.look = W.look; document.getElementById("still").src = "/shape/art/home/city-" + W.look + ".webp";
})();
