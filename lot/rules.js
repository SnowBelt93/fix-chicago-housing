/* Chicago zoning, in one place: the lot tool and the address page both read it. */
"use strict";
/* ---------- zoning rules (Chicago Zoning Ordinance, Title 17) ----------
   Residential: §17-2-0303 (lot area per home), §17-2-0304 (floor area ratio), §17-2-0311 (height).
   Business/commercial: §17-3-0402, -0403, -0408 (height with ground-floor commercial, 50–99 ft frontage).
   Downtown: floor area ratio is the number in the name; homes are estimated from floor area at 900 sq ft each. */
const CODE_R = "https://codelibrary.amlegal.com/codes/chicago/latest/chicagozoning_il/0-0-0-48908";
const CODE_B = "https://codelibrary.amlegal.com/codes/chicago/latest/chicagozoning_il/0-0-0-48935";
const RES = {
  "RS-1":{mla:6250, far:0.5, h:30, name:"Detached houses on big lots"},
  "RS-2":{mla:5000, far:0.65, h:30, name:"Detached houses"},
  "RS-3":{mla:2500, far:0.9, h:30, name:"Houses, and two-flats on some blocks"},
  "RT-3.5":{mla:1250, far:1.05, h:35, name:"Houses, two-flats and townhouses"},
  "RT-4":{mla:1000, far:1.2, h:38, name:"Two-flats, three-flats, townhouses and small apartment buildings"},
  "RT-4A":{mla:1000, far:1.2, h:38, name:"Two-flats, three-flats and small apartment buildings"},
  "RM-4.5":{mla:700, far:1.7, h:45, name:"Small apartment buildings"},
  "RM-5":{mla:400, far:2.0, h:47, name:"Apartment buildings"},
  "RM-5.5":{mla:400, far:2.5, h:47, name:"Larger apartment buildings"},
  "RM-6":{mla:300, far:4.4, h:0, name:"Mid-rise apartments"},
  "RM-6.5":{mla:300, far:6.6, h:0, name:"High-rise apartments"}};
const SUF = {"1":{mla:2500, far:1.2, h:38}, "1.5":{mla:1350, far:1.5, h:38}, "2":{mla:1000, far:2.2, h:50}, "3":{mla:400, far:3.0, h:65}, "5":{mla:200, far:5.0, h:70}};
const BC = {B1:"Neighborhood shopping street, homes upstairs", B2:"Neighborhood mixed-use, homes allowed on any floor", B3:"Community shopping district, homes upstairs",
            C1:"Neighborhood commercial, homes upstairs", C2:"Motor-vehicle commercial, homes upstairs", C3:"Commercial, no homes allowed"};
function zoneInfo(raw){
  const z = (raw || "").toUpperCase().replace(/^RM-?(\d)-?(\.5)?$/, "RM-$1$2").trim();
  if (RES[z]) return {z, fam:"R", ...RES[z], code:CODE_R, res:true};
  let m = z.match(/^(B[123]|C[123])-(1\.5|1|2|3|5)$/);
  if (m){
    const s = SUF[m[2]];
    if (m[1] === "C3") return {z, fam:"C", name:BC.C3, mla:0, far:s.far, h:s.h, code:CODE_B, nohomes:true};
    return {z, fam:"B", name:BC[m[1]], mla:s.mla, far:s.far, h:s.h, code:CODE_B, upstairs:m[1] !== "B2"};
  }
  m = z.match(/^D([XRCS])-(\d+)$/);
  if (m){
    const nm = {X:"Downtown mixed-use", R:"Downtown residential", C:"Downtown core", S:"Downtown service"}[m[1]];
    if (m[1] === "S") return {z, fam:"D", name:nm + ", no new homes", far:+m[2], h:0, nohomes:true};
    return {z, fam:"D", name:nm, far:+m[2], h:0, downtown:true};
  }
  if (/^PD/.test(z)) return {z, fam:"PD", name:"Planned development", pd:true};
  if (/^PMD/.test(z)) return {z, fam:"M", name:"Planned manufacturing district, no homes allowed", nohomes:true};
  if (/^M[123]/.test(z)) return {z, fam:"M", name:"Manufacturing, no homes allowed", nohomes:true};
  if (/^POS/.test(z)) return {z, fam:"P", name:"Park or open space", nohomes:true};
  if (z === "T") return {z, fam:"M", name:"Transportation (rail and road land), no homes", nohomes:true};
  return {z, fam:"?", name:"Zoning not recognized", unknown:true};
}
const FAM_COLOR = {R:"#7fb6d9", B:"#b48fd1", C:"#c99ad1", D:"#2b5da0", PD:"#e0a24a", M:"#9aa3ad", P:"#8cc084", "?":"#cfd4da"};
function inkOn(hex){   // dark or white text, whichever reads better on this background
  const c = (hex || "#2b5da0").replace("#", "").match(/../g).map(x => { const v = parseInt(x, 16) / 255; return v <= 0.03928 ? v / 12.92 : Math.pow((v + 0.055) / 1.055, 2.4); });
  const L = 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]; return (L + 0.05) / 0.0802 > 1.05 / (L + 0.05) ? "#16324f" : "#fff"; }
function famColor(z){ const i = zoneInfo(z); if (i.fam === "R"){ return /^RS/.test(i.z) ? "#cfe3f1" : /^RT/.test(i.z) ? "#9fcbe8" : "#5ea2d4"; } return FAM_COLOR[i.fam]; }
/* the next step up, as people usually ask for it in a zoning change */
const UP = {"RS-1":"RT-4", "RS-2":"RT-4", "RS-3":"RT-4", "RT-3.5":"RT-4", "RT-4":"RM-5", "RT-4A":"RM-5", "RM-4.5":"RM-5", "RM-5":"RM-6", "RM-5.5":"RM-6", "RM-6":"RM-6.5"};
function upOf(i){
  if (UP[i.z]) return UP[i.z];
  if (i.fam === "B" || i.fam === "C"){ const s = i.z.split("-")[1]; return s === "3" || s === "5" ? "B2-5" : "B2-3"; }
  if (i.fam === "M") return "B2-3";
  return null;
}
function homesFor(i, lot){
  if (!i || i.nohomes || i.pd || i.unknown) return 0;
  if (i.downtown) return Math.floor(i.far * lot / 900);
  const n = Math.floor(lot / i.mla);
  return i.res ? Math.max(1, n) : n;
}
/* Assessor property classes, in plain words (Cook County Assessor's classification code) */
const CLS = {"100":"Vacant land", "190":"Vacant land", "241":"Vacant lot next to a home", "200":"Residential land", "201":"Residential garage", "202":"One-story house, small", "203":"One-story house",
  "204":"One-story house, large", "205":"Two-story house, older", "206":"Two-story house, older, larger", "207":"Two-story house", "208":"Two-story house, large", "209":"Two-story house, very large",
  "210":"Townhouse or row house", "211":"Apartment building, 2–6 homes", "212":"Mixed-use building, 6 homes or fewer", "234":"Split-level house", "278":"Two-story house, newer", "295":"Townhouse or row house",
  "299":"Condo building", "313":"Apartment building, 7+ homes", "314":"Apartment building, 7+ homes", "315":"Apartment building, 7+ homes", "318":"Mixed-use building, 7+ homes", "391":"Apartment building, 7+ homes", "396":"Apartment building, 7+ homes", "399":"Condo building",
  "517":"Commercial building", "522":"Commercial building", "523":"Commercial building", "529":"Commercial building", "530":"Commercial building", "531":"Commercial building", "590":"Commercial building", "592":"Commercial building",
  "593":"Industrial building", "597":"Commercial building", "599":"Commercial building", "EX":"Exempt from property tax (public, church, school…)", "RR":"Railroad"};
function clsName(c){ return CLS[c] || (c && c[0] === "5" ? "Commercial or industrial property" : c && c[0] === "3" ? "Apartment building, 7+ homes" : c && c[0] === "2" ? "Residential property" : "Property"); }

