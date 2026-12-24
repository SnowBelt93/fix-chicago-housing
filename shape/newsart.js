/* Which clay picture stands in for a story without a photo (news page, home). The headline's own words choose first; otherwise the topic's
   pictures take turns, so two stories in a row don't look the same. */
(function(){
  const L = "learn/", P = "progress/";
  const WORDS = [[/bears|stadium|soldier field/i, ["stadium"]], [/pension|retire/i, ["pensions"]], [/office/i, ["icons/office_conversion"]], [/airbnb|short-term rental/i, ["icons/short_term_rentals"]], [/coach house|adu\b|granny/i, ["icons/coach_house"]],
    [/city-owned|vacant lot|empty lot/i, ["icons/city_lots"]], [/property tax|assessor/i, ["icons/b_property"]], [/parking/i, ["icons/park"]], [/metra\b|amtrak|commuter/i, ["icons/metra", "icons/train"]], [/bus lane|bus rapid|\bbrt\b/i, ["icons/brt", "icons/bus_lane"]], [/nita\b|transit (budget|board|agency)|fare/i, [L + "nita"]],
    [/bike|pedestrian|traffic|crash|speed camera|street/i, [P + "streets"]], [/rent(s|er|ers|al)?\b|tenant/i, [L + "rents", P + "rents"]], [/affordable|\bcha\b|public housing/i, [P + "affordable", L + "aro", "icons/social"]], [/demoli|tear down|torn down|teardown/i, ["icons/down"]],
    [/tower|high-rise|skyscraper|megaproject|the 78|1901 project/i, [L + "megaprojects", "icons/mega", P + "projects"]], [/school|library|clinic|police|fire station/i, ["icons/b_civic", "icons/b_services"]], [/landmark|historic/i, [L + "history"]], [/springfield|pritzker|illinois house|state senate|lawmakers/i, [P + "springfield"]],
    [/shutdown|vote|alder|council/i, [P + "decisions", L + "prerogative"]]];
  const TOPIC = [["transit", [P + "transit", "icons/elevated", L + "riders", "icons/subway", L + "modes"]], ["budget", ["budget", P + "capital", L + "funding", "icons/b_spend", P + "decisions"]], ["zoning", [P + "zoning", L + "zoning", L + "illegal", "icons/permits"]],
    ["housing", [P + "homes", "icons/build", L + "shortage", "icons/z_6flat"]], ["development", [P + "projects", "icons/mega", "icons/z_mid", L + "megaprojects"]], ["policy", [P + "decisions", "wards", L + "prerogative"]]];
  let recent = [];
  window.scNewsArt = i => {
    const pool = [...new Set([...(WORDS.find(([re]) => re.test(i.t || "")) || [0, []])[1], ...(TOPIC.find(([g]) => (i.g || []).includes(g)) || [0, ["news"]])[1]])];
    const p = pool.find(x => !recent.includes(x)) || pool[0], n = /icons\//.test(p) ? "tart ic" : "tart";
    recent = [p, ...recent].slice(0, 3); return {src: "/shape/art/" + p + ".webp", cls: n};
  };
})();
