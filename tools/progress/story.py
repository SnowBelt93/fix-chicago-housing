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
/* the overview: one question per section */
.pg .qs{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:16px}.pg .q{display:flex;flex-direction:column;gap:8px;padding:20px 22px 18px;min-width:0}
.pg .q .t{font-size:15px;line-height:1.35;color:var(--sc-ink2);font-weight:500}.pg .q .n{font-size:26px;font-weight:600;letter-spacing:-.025em;line-height:1.12;color:var(--sc-ink)}.pg .q .d{font-size:14px;line-height:1.45;color:var(--sc-ink2)}.pg .q .spark{margin-top:auto;padding-top:8px}
@media (max-width:1000px){ .pg .qs{grid-template-columns:repeat(2,minmax(0,1fr))} }
@media (max-width:900px){ .pg main > .beat{grid-template-columns:minmax(0,1fr);gap:16px} }
@media (max-width:760px){
  html body:not(.emb) main .beat .btx h2,html body:not(.emb) main .nxt h2{font-size:21px !important}
  .pg .mapb,.pg .beat.wide .mapr{grid-template-columns:minmax(0,1fr)}.pg .mapb .mp{max-width:none}.pg .mside .key{flex-direction:row}.pg .mside .winfo{min-height:0}
  .pg .nxt{grid-template-columns:minmax(0,1fr)}.pg .nxt :is(img,canvas){order:-1;max-height:130px;width:auto;max-width:100%}
  .pg .bacts button{display:none} }
@media (max-width:560px){ .pg ol.bl li{grid-template-columns:minmax(0,1fr) auto}.pg ol.bl b{grid-column:1/-1;order:3} .pg .qs{grid-template-columns:minmax(0,1fr);gap:12px}.pg .q{padding:16px 16px 14px} }
'''
