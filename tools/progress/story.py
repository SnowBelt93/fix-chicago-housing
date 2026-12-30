"""How every Progress page tells its story (owner, Dec. 25, 2026: "I want every page to tell a story... I don't want to data dump on people but I do want the data to be available").

  question + answer   the page top: a question people ask, and the answer in one or two sentences        build.top(slug, name, thru, q, a)
  beats               three or four cards. Each: the finding, a sentence or two, one chart or map        beat(...)
  what next           one card that hands the reader to a tool, with a clay picture                      nxt(...)
  all the numbers     every table behind the page, closed, each with a CSV file to download              numbers(...)
  how we count        method and sources, closed                                                         build.bottom(...)

COLORS, the same on every page of the site (shape.css has the same values as --c-…):
  NAVY  the thing being counted          LIGHT  the years or places around it, and "before"
  AMBER the second thing, next to navy   RED    a loss, or the third thing          GRAY   everything else
  SEQ   maps: five steps of navy, more is darker.  Striped = this year so far.
  Status words only: good #1f7a45, bad #b3001e.  The L keeps its own line colors."""
import csv, os, re
NAVY, LIGHT, AMBER, RED3, GRAY = '#2b5da0', '#a9c3e6', '#e09a2b', '#c8354a', '#8a97a6'
SEQ = ['#dbe6f3', '#b3c9e6', '#7fa3d1', '#4f7cb8', '#1f4d8f']
strip = lambda s: re.sub(r'\s+', ' ', re.sub('<[^>]+>', '', str(s))).replace('&amp;', '&').replace('&quot;', '"').strip()

def csv_file(root, name, head, rows):
    """Every table is also a file at /progress/data/<name>.csv, rewritten with the page."""
    d = os.path.join(root, 'progress', 'data'); os.makedirs(d, exist_ok=True)
    with open(os.path.join(d, name + '.csv'), 'w', newline='', encoding='utf-8-sig') as fh:
        w = csv.writer(fh); w.writerow([strip(h) for h in head]); w.writerows([[re.sub(r'(?<=\d),(?=\d{3})', '', strip(c)) if re.fullmatch(r'[$\d,.%+−-]+', strip(c)) else strip(c) for c in r] for r in rows])
    return f'/progress/data/{name}.csv'

def nxt(title, text, links, art):
    """The last card: what the reader can do with this. art = a clay picture in /shape/art/."""
    L = ''.join(f'<a class="sc-btn{" primary" if i == 0 else ""}" href="{u}">{t}</a>' for i, (t, u) in enumerate(links))
    return (f'<section class="card pad nxt"><div><h2>{title}</h2><p class="say">{text}</p><div class="acts">{L}</div></div>'
            f'<img src="/shape/art/{art}" alt="" loading="lazy" decoding="async"></section>')

def ask(title, text, go='Look it up'):
    """An address box: pick a lot and the lot tool opens on it (shape/addr.js finds the address in the browser)."""
    return (f'<section class="card zask"><div><h2>{title}</h2><p>{text}</p></div><form action="/lot/" method="get" id="zask"><div class="fld"><label class="sc-vh" for="zq">A Chicago address</label><input type="text" id="zq" name="q" placeholder="2150 N Milwaukee Ave" autocomplete="street-address" aria-controls="zs"><div class="zs" id="zs" hidden></div></div><button class="sc-btn primary" type="submit">{go}</button><p class="zm" id="zm" aria-live="polite"></p></form></section>'
            '<script src="/shape/addr.js" defer></script><script>addEventListener("DOMContentLoaded",()=>{const q=document.getElementById("zq"),m=document.getElementById("zm"),s=document.getElementById("zs"),go=t=>{location.href="/lot/?q="+encodeURIComponent(t)},H=window.SCAddr&&SCAddr.attach(q,s,P=>go(P.label),t=>m.textContent=t),miss=()=>{if(q.value.trim()&&!s.querySelector("button"))m.textContent="Couldn’t find that street."};q.addEventListener("input",()=>m.textContent="");q.addEventListener("keydown",e=>{if(e.key==="Enter")setTimeout(miss,600)});document.getElementById("zask").addEventListener("submit",async e=>{e.preventDefault();if(!q.value.trim())return q.focus();if(!H)return go(q.value.trim());await H.pickText();miss()})})</script>')

CSS = '''
/* an address box under the answer */
.pg main > .zask{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.15fr);gap:14px 40px;align-items:center;padding:20px 26px;overflow:visible;position:relative;z-index:3}
html body:not(.emb) main .zask h2{font:600 21px/1.25 var(--sc-font) !important;letter-spacing:-.02em !important;margin:0 0 3px !important}.pg .zask p{margin:0;font-size:15px;line-height:1.45;color:var(--sc-ink2)}
.pg .zask form{display:flex;flex-wrap:wrap;gap:10px;align-items:center}.pg .zask .fld{position:relative;flex:1 1 210px;min-width:0}.pg .zask input{width:100%;box-sizing:border-box;min-height:46px !important;font-size:16px !important}.pg .zask .sc-btn{min-height:46px}
.pg .zask .zm{flex-basis:100%;font-size:14px;color:var(--sc-mute)}.pg .zask .zm:empty{display:none}
.pg .zask .zs{position:absolute;left:0;right:0;top:calc(100% + 4px);background:#fff;border:1px solid var(--sc-line);border-radius:12px;box-shadow:0 10px 28px rgba(20,30,50,.16);z-index:6;overflow:hidden}.pg .zask .zs[hidden]{display:none}
.pg .zask .zs button{display:block;width:100%;text-align:left;font:500 16px/1.3 var(--sc-font);color:var(--sc-ink);border:0;background:#fff;padding:12px 14px;cursor:pointer}.pg .zask .zs button:is([aria-selected="true"],:hover){background:#eef3fa}
@media (max-width:760px){.pg main > .zask{grid-template-columns:minmax(0,1fr);padding:18px}}
/* STORY PAGES (tools/progress/story.py): a finding on the left, its picture on the right */
.pg main > .beat{display:grid;grid-template-columns:minmax(0,320px) minmax(0,1fr);gap:20px 48px;align-items:start}
.pg .btx{display:flex;flex-direction:column;gap:10px;min-width:0}
html body:not(.emb) main .beat .btx h2{font:600 24px/1.22 var(--sc-font) !important;letter-spacing:-.022em !important;margin:0 !important;text-wrap:balance}
.pg .say{margin:0;font-size:16px;line-height:1.55;color:var(--sc-ink2);text-wrap:pretty}.pg .say b{color:var(--sc-ink)}
.pg .beat .bf{min-width:0;display:flex;flex-direction:column;gap:14px}.pg .beat .bf h3{margin:0 0 10px}
.pg .beat .chart{max-width:none}
.pg .bacts{display:flex;gap:4px 16px;flex-wrap:wrap;margin-top:2px}.pg .bacts :is(a,button){font:500 13px/1.4 var(--sc-font);color:var(--sc-mute);background:none;border:0;padding:4px 0;cursor:pointer;text-decoration:underline;text-decoration-color:var(--sc-line2);text-underline-offset:3px}
.pg .bacts :is(a,button):hover{color:var(--sc-navy);text-decoration-color:currentColor}
.pg .mapb{display:grid;grid-template-columns:minmax(0,1fr) 190px;gap:20px 28px;align-items:start}.pg .mapb .mp{width:100% !important;max-width:470px}.pg .mside{display:flex;flex-direction:column;gap:16px;min-width:0}.pg .mside .key{flex-direction:column;gap:7px;font-size:13.5px}.pg .mside .winfo{min-height:72px;font-size:14px;line-height:1.45}
.pg .blist{margin-top:8px;display:flex;flex-direction:column}.pg .blist h3{margin:0 0 10px}
.pg main > .beat.wide{grid-template-columns:minmax(0,1fr)}.pg .beat.wide .btx{max-width:640px}.pg .beat.wide .mapr{display:grid;grid-template-columns:minmax(0,380px) minmax(0,1fr);gap:20px 40px}.pg .beat.wide .mp{width:100% !important}
.pg .hb > div.lo .tr i{background:#a9c3e6}
.pg ol.bl{list-style:none;margin:0;padding:0}.pg ol.bl li{display:grid;grid-template-columns:76px minmax(0,1fr) auto;gap:4px 16px;align-items:baseline;padding:13px 0;border-top:1px solid var(--sc-line)}.pg ol.bl li:first-child{border-top:0;padding-top:0}.pg ol.bl a{font-weight:600;font-size:14px;white-space:nowrap}.pg ol.bl b{font-size:16px;font-weight:500;line-height:1.45}
.pg .nxt{display:grid !important;grid-template-columns:minmax(0,1fr) minmax(0,300px);gap:20px 40px;align-items:center}.pg .nxt :is(img,canvas){width:100%;height:auto;max-height:190px;object-fit:contain}.pg .nxt > div{display:flex;flex-direction:column;gap:12px;align-items:flex-start}
html body:not(.emb) main .nxt h2{font:600 24px/1.22 var(--sc-font) !important;letter-spacing:-.022em !important;margin:0 !important}.pg .nxt .acts{display:flex;gap:10px;flex-wrap:wrap;margin-top:4px}.pg main .nxt a.sc-btn{color:var(--sc-ink)}.pg main .nxt a.sc-btn.primary{color:#fff}
.pg .nums details{border-top:1px solid var(--sc-line)}.pg .nums{gap:0}.pg .nums .hd{padding:0 0 12px}.pg .nums summary{display:flex;align-items:center;gap:0;padding:13px 0;cursor:pointer;font-size:15.5px;font-weight:600;color:var(--sc-ink)}
.pg .nums summary span{margin-left:auto;font-size:13px;font-weight:400;color:var(--sc-mute);padding-left:12px;white-space:nowrap}.pg .nums .nb{padding:0 0 18px;display:flex;flex-direction:column;gap:12px}.pg .nums .tw{max-height:440px;overflow:auto}
.pg .nums a.csv{align-self:flex-start}
.pg .plain2{display:flex;flex-direction:column;gap:6px}
/* two ways to see the same chart */
.pg .tog{display:flex;flex-direction:column;gap:14px}.pg .tog > .sc-seg{align-self:flex-start}.pg .tog > [data-v][hidden]{display:none}
/* homes going up year by year on the map */
.pg .mp .wrapm{position:relative}.pg .mp .wrapm canvas{position:absolute;inset:0;width:100%;height:100%;pointer-events:none}.pg .mplay{display:grid;grid-template-columns:auto minmax(0,1fr);align-items:center;gap:2px 12px}.pg .mplay button{grid-row:1/3}.pg .mplay b:empty{display:none}.pg .mplay b:empty + span{grid-row:1/3}
.pg .mplay button{flex:none;width:44px;height:44px;border-radius:50%;border:0;background:var(--sc-navy);color:#fff;cursor:pointer;display:grid;place-items:center}.pg .mplay button svg{width:16px;height:16px;fill:currentColor}
.pg .mplay b{font-size:20px;letter-spacing:-.02em;min-width:52px}.pg .mplay span{font-size:13.5px;color:var(--sc-ink2)}
/* what "affordable" means: household size, then rent bars */
.pg .afp{display:flex;flex-wrap:wrap;gap:8px 14px;align-items:center}.pg .afp > span{font-weight:600;font-size:15px}.pg .afp .chips{display:flex;gap:6px}.pg .afp .chip{min-width:42px;justify-content:center}.pg #afOut .hb > div:last-child .tr i{background:#e09a2b}.pg #afOut .hb i{transition:width .35s cubic-bezier(.2,.8,.2,1)}
/* look up a street on the crash map */
.pg .stl label{display:block;font-weight:600;font-size:15px;margin-bottom:6px}.pg .stl > div{display:flex;gap:8px;max-width:470px}.pg .stl input{flex:1 1 auto;min-width:0;min-height:44px;font-size:16px}.pg .stl p{margin:10px 0 0;font-size:15.5px;line-height:1.45;display:flex;flex-direction:column}.pg .stl p b{font-size:19px;letter-spacing:-.01em}.pg .stl p:empty{display:none}
.pg .wys{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:22px 28px}.pg .wy h3{font-size:16px;font-weight:600;margin:0}.pg .wy p{margin:2px 0 0;display:flex;flex-wrap:wrap;gap:0 8px;align-items:baseline;font-size:15px;color:var(--sc-ink2)}.pg .wy p b{font-size:28px;letter-spacing:-.02em;color:var(--sc-ink);font-weight:600}.pg .wb{display:flex;align-items:flex-end;gap:4px;height:76px;margin-top:10px;border-bottom:1px solid #b9c9d4}.pg .wb i{flex:1;background:var(--sc-c-light);border-radius:3px 3px 0 0}.pg .wb i.hi{background:var(--sc-c-main)}.pg .wy p.wa{justify-content:space-between;font-size:13px;margin-top:4px}
.pg .wf{margin:14px 0 18px}.pg .wf .chips{display:flex;flex-wrap:wrap;gap:6px}.pg .wf p{margin:10px 0 0;font-size:16px;font-weight:600}.pg .wf p:empty{display:none}
.pg .wmap .dt{transition:opacity .25s}.pg .wmap.one .dt:not(.hit){opacity:.13}.pg .wmap .dt.hit .s0{stroke-width:4}.pg .wmap .dt.hit .s1{stroke:#e09a2b;stroke-width:3}
/* nine projects on one map */
.pg .pmc{display:grid !important;grid-template-columns:minmax(0,1.25fr) minmax(0,1fr);gap:22px 40px;align-items:center}.pg .pmm{display:flex;flex-direction:column;gap:12px;min-width:0}.pg .pmap{width:100%;height:auto;display:block;border-radius:12px;background:#e7ebe6}
.pg .pmap image{pointer-events:none}.pg .pmap .ld path{stroke:#1a1d21;stroke-width:.45}.pg .pmap .ld circle{fill:#1a1d21}.pg .pmap .pn_ circle{stroke:#fff;stroke-width:.55;transition:r .15s}.pg .pmap .pn_ a:is(:hover,:focus-visible) circle{r:3.8px}.pg .pmap text{font:700 3.4px var(--sc-font);text-anchor:middle;pointer-events:none}.pg .pmap .pl_{font-weight:600;font-size:3.1px;fill:#3d4650;paint-order:stroke;stroke:#fff;stroke-width:.7}.pg .pmap .pl_.lk_{fill:#3b7ba6;stroke:none}
.pg .pml{list-style:none;margin:0;padding:0}.pg .pml li + li{border-top:1px solid var(--sc-line)}.pg .pml a{display:grid;grid-template-columns:26px minmax(0,1fr) auto;gap:10px;align-items:center;padding:9px 0;text-decoration:none;color:var(--sc-ink);font-size:15.5px}.pg .pml i{width:24px;height:24px;border-radius:50%;display:grid;place-items:center;font:700 13px/1 var(--sc-font)}.pg .pml b{font-weight:600}.pg .pml span{color:var(--sc-ink2);font-size:14.5px;white-space:nowrap}.pg .pml a:hover b{color:var(--sc-navy);text-decoration:underline;text-underline-offset:3px}
.pg .mega h2{display:flex;align-items:center}.pg .mega{scroll-margin-top:80px}
@media (max-width:760px){.pg .pmc{grid-template-columns:minmax(0,1fr)}.pg .pml{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:0 18px}.pg .pml li + li{border-top:0}.pg .pml a{padding:7px 0;grid-template-columns:24px minmax(0,1fr);gap:8px;font-size:15px}.pg .pml a > span{display:none}}
/* how far each bill got: four stops, the line runs to the last step it took */
.pg .trk{position:relative;height:38px;max-width:460px;margin:8px 0 4px;font-size:12.5px;color:var(--sc-mute)}.pg .trk .tl{position:absolute;left:7px;right:7px;top:5px;height:4px;border-radius:4px;background:#dbe3eb}.pg .trk .tl i{display:block;height:100%;border-radius:4px;background:var(--sc-navy)}
.pg .trk .ts{position:absolute;top:0;left:0;display:flex;flex-direction:column;align-items:flex-start;gap:5px;white-space:nowrap}.pg .trk .ts:nth-child(3){left:calc(7px + (100% - 14px)/3);transform:translateX(-50%);align-items:center}.pg .trk .ts:nth-child(4){left:calc(7px + (100% - 14px)*2/3);transform:translateX(-50%);align-items:center}.pg .trk .ts:last-child{left:auto;right:0;align-items:flex-end}
.pg .trk .ts i{width:14px;height:14px;border-radius:50%;background:#fff;border:2px solid #c3ced9;box-sizing:border-box}.pg .trk .ts.on i{background:var(--sc-navy);border-color:var(--sc-navy)}.pg .trk .ts.now{color:var(--sc-ink);font-weight:600}
.pg .trk.law :is(.tl i,.ts.on i){background:#1f7a45;border-color:#1f7a45}.pg .trk.law .now{color:#1f7a45}.pg .trk.dead :is(.tl i,.ts.on i){background:#b3001e;border-color:#b3001e}
@media (min-width:900px){.pg li.bill > details > summary{grid-template-columns:minmax(0,1fr) 340px;gap:4px 48px;padding-right:44px}.pg li.bill summary > *{grid-column:1}.pg li.bill summary > .trk{grid-column:2;grid-row:1/3;align-self:center;margin:0}}
/* two plans, the same rows */
.pg table.pvp{width:100%;border-collapse:collapse;font-size:16px;line-height:1.45}.pg .pvp :is(th,td){text-align:left;vertical-align:top;padding:13px 18px 13px 0;border-top:1px solid var(--sc-line);font-weight:400}.pg .pvp thead :is(th,td){border-top:0;padding-top:4px;font-weight:600;color:var(--sc-navy);font-size:17px}.pg .pvp tbody th{width:22%;font-weight:600}.pg .pvp td{width:39%}
@media (max-width:760px){.pg table.pvp,.pg .pvp :is(thead,tbody){display:block}.pg .pvp tr{display:grid;grid-template-columns:1fr 1fr;gap:2px 16px;padding:11px 0;border-top:1px solid var(--sc-line)}.pg .pvp :is(th,td),.pg .pvp tbody th,.pg .pvp td{border:0;padding:0;width:auto;font-size:15.5px}.pg .pvp tbody th{grid-column:1/-1;font-size:14px;font-weight:500;color:var(--sc-mute)}.pg .pvp thead td{display:none}.pg .pvp thead tr{border:0;padding:0 0 10px;position:sticky;top:58px;background:#fff;z-index:1}.pg .pvp thead th{font-size:15.5px;color:var(--sc-navy)}}
.pg .nm_{display:block;margin-top:7px;padding-top:7px;border-top:1px solid var(--sc-line);font-size:14px;color:var(--sc-ink2)}.pg .nm_ b{display:inline !important;font-size:14px !important;color:var(--sc-ink)}
/* the overview: one question per section */
.pg .qs{display:grid;grid-template-columns:repeat(6,minmax(0,1fr));gap:16px}.pg .q{display:grid;grid-template-columns:minmax(0,1fr) 128px;grid-template-rows:auto auto auto 1fr;gap:6px 14px;padding:18px 22px;min-width:0;grid-column:span 2}.pg .q:nth-child(4),.pg .q:nth-child(5),.pg .q:nth-child(-n+2):nth-last-child(-n+2){grid-column:span 3}
.pg .qg{display:flex;flex-direction:column;gap:12px}.pg .qg > h2{font-size:22px}.pg .q :is(img,canvas){grid-column:2;grid-row:1/3;width:128px;height:72px;object-fit:contain;align-self:start}.pg .q .d,.pg .q > div{grid-column:1/-1}.pg .q .t,.pg .q .n{grid-column:1}
.pg .q .t{font-size:15px;line-height:1.35;color:var(--sc-ink2);font-weight:500}.pg .q .n{font-size:26px;font-weight:600;letter-spacing:-.025em;line-height:1.12;color:var(--sc-ink)}.pg .q .d{font-size:14px;line-height:1.45;color:var(--sc-ink2)}.pg .q .spark{margin-top:auto;padding-top:8px;align-self:end}
@media (max-width:1000px){ .pg .q,.pg .q:nth-child(n){grid-column:span 3}.pg .q:nth-child(5):last-child{grid-column:1/-1} }
@media (max-width:900px){ .pg main > .beat{grid-template-columns:minmax(0,1fr);gap:16px} }
@media (max-width:760px){
  html body:not(.emb) main .beat .btx h2,html body:not(.emb) main .nxt h2{font-size:21px !important}
  .pg .mapb,.pg .beat.wide .mapr{grid-template-columns:minmax(0,1fr)}.pg .mapb .mp{max-width:none}.pg .mside .key{flex-direction:row}.pg .mside .winfo{min-height:0}
  .pg .nxt{grid-template-columns:minmax(0,1fr)}.pg .nxt :is(img,canvas){order:-1;max-height:130px;width:auto;max-width:100%}
  .pg .bacts button{display:none} }
@media (max-width:560px){ .pg ol.bl li{grid-template-columns:minmax(0,1fr) auto}.pg ol.bl b{grid-column:1/-1;order:3} .pg .qs{gap:12px}.pg .qg .qs .q:nth-child(n):nth-last-child(n){grid-column:1/-1;padding:14px 16px;grid-template-columns:minmax(0,1fr) 108px}.pg .q :is(img,canvas){width:108px;height:62px} }
'''
