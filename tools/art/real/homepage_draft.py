"""Home page E: the living city (built from D's lower half). Clips, loops and spots come from tools/art/home_motion.py."""
import json,re
s=open('preview/home-d/index.html').read()
SP=json.load(open("/home/claude/work/spots.json"))
AR='<svg viewBox="0 0 16 16" aria-hidden="true"><path d="M3 8h9M8 4l4 4-4 4" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>'
P=[('housing','Housing','/housing/','97,000','homes Chicago needs to add by 2041','Change what can be built on a 3D map of the city, then watch 15 years go by.','Fix the housing shortage','build'),
('transit','Transit','/transit/','1.1 million','rides a weekday on the L, buses and Metra','Draw your own train or bus line, or switch on real proposals. See riders and cost.','Draw a new line','train'),
('budget','Budget','/budget/','$919M','short in the 2027 city budget','','Balance the budget','b_savings'),
('pensions','Pensions','/pensions/','27%','of what the four city pension funds need is saved so far','Decide how much the city pays each year. See when the funds catch up.','Pay down the pensions','p_pay'),
('bears','Bears','/bears/','6 sites','to compare, or drop your own pin','Rank them by what matters to you, then run a game day.','Pick a stadium site','stadium')]
Q={'housing': 'Rent’s too high. What would you do?', 'transit': 'What train line is Chicago missing?', 'budget': 'Think you can balance the budget?', 'pensions': 'Chicago owes $36&nbsp;billion. Now what?', 'bears': 'Got a better spot for the Bears?'}
heads=''.join(f'<div class="hh" data-k="{k}" hidden><h2 class="ask">{Q[k]}</h2><p class="lab"><b{" id=gapN" if k=="budget" else ""}>{n}</b> <span{" id=gapT" if k=="budget" else ""}>{l}</span></p></div>' for k,_,_,n,l,_,_,_ in P)
tabs=''.join(f'<button type="button" class="pk" aria-pressed="false" data-k="{k}"><img src="/shape/art/icons/{ic}.webp" alt="" width="56" height="56">{n}</button>' for k,n,*_,ic in P)
SL='<label for="gapR">Drag to raise taxes or cut costs</label><input type="range" id="gapR" min="0" max="919" value="0">'
info=''.join(f'<div class="pi" data-k="{k}" hidden>{SL if k=="budget" else "<p>"+p+"</p>"}<a class="sc-btn primary bigbtn" href="{u}"><span>{b}</span> {AR}</a></div>' for k,_,u,_,_,p,b,_ in P)
spots=''.join(f'<button type="button" class="spot" data-k="{k}" style="left:{SP[k][0]*100:.1f}%;top:{SP[k][1]*100:.1f}%"><i></i><span>{n}</span></button>' for k,n,*_ in P)
ALT='Downtown Chicago seen from over the lake: Soldier Field, Grant Park, the towers of the Loop, the river and Navy Pier.'
EGG={'wheel':'Navy Pier','willis':'Willis Tower','fountain':'Buckingham Fountain','soldier':'Soldier Field','adler':'Adler Planetarium','train':'The L','crane':'1010 S. Wells, under construction','fire':'The Fire’s new stadium, under construction'}
eggs=''.join(f'<button type="button" class="eg"{" id=egT" if k=="train" else ""} data-e="{k}" aria-label="{n}" style="left:{SP["egg_"+k][0]*100:.1f}%;top:{SP["egg_"+k][1]*100:.1f}%"></button>' for k,n in EGG.items())
LC=['#00A1DE','#62361B','#009B3A','#F9461C','#E27EA6','#522398']
labels=f'<p class="zl h" style="--x:28;--y:21.2">The 78 as proposed<span>10,000 homes planned, none built yet</span><span>Building heights are our estimate</span></p><p class="zl t" style="--x:63.9;--y:39.9">Clark/Lake<span>Six of the eight L lines stop here</span>{"".join(f'<i style="background:{c}"></i>' for c in LC)}</p>'
hero=f'''<main>
  <section class="city" id="city" aria-label="Pick a problem">
    <div class="pic" id="pic"><div class="fit" id="fit"><img id="still" alt="{ALT}" width="3040" height="1600" fetchpriority="high"><div id="dim"></div><div id="hl"></div></div><canvas id="live" aria-hidden="true"></canvas><div class="fit" id="pins">{spots}{eggs}</div></div>
    <script src="/shape/when.js"></script>
    <canvas id="flakes" aria-hidden="true"></canvas>
    <div class="scrim" aria-hidden="true"></div>
    <div class="fit" id="tags">{labels}</div>
    <div class="cin">
      <button type="button" class="whole" id="whole" aria-label="Back to the whole city" hidden><svg viewBox="0 0 16 16" aria-hidden="true"><path d="M13 8H4M8 4L4 8l4 4" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg><span>Whole city</span></button>
      <div class="hh" data-k="all"><h1>Can you fix Chicago?</h1><p class="lede">Pick a problem and try your own fix, using real city data.</p></div>
      {heads}
      <div class="pks" role="group" aria-label="Pick a problem">{tabs}</div>
      <div class="pis" aria-live="polite">{info}</div>
    </div>
    <div class="looks"><button type="button" id="lkS" aria-label="Change the season"></button><button type="button" id="lkH" aria-label="Change the time of day"></button></div>
    <p class="egg" id="egg" role="status" hidden></p>
    <div class="veil" id="veil" aria-hidden="true"></div>
  </section>
  <script src="/shape/live.js"></script><script src="/preview/home-e/city.js"></script>
'''
a=s.index('<main>'); b=s.index('  <section class="band look"')
s=s[:a]+hero+s[b:]
a=s.index('/* D: one question'); b=s.index('.look .addrrow{margin')
css='''/* The home city: a toy Chicago that fills the screen and takes the real season and hour. */
.city{position:sticky;top:var(--sc-head,62px);z-index:0;overflow:hidden;height:clamp(540px,calc(100svh - 62px - 76px),1100px);--fg:var(--sc-ink);--fg2:#39424d;--sc:188,208,220;--on:var(--sc-navy);background:rgb(var(--sc));color:var(--fg);isolation:isolate}
.city[data-look$=dusk]{--fg:#fff;--fg2:#efe9f3;--sc:84,66,98;--on:#fff}
.city[data-look$=dawn]{--sc:196,190,212} .city[data-look^=winter][data-look$=day],.city[data-look^=holiday][data-look$=day]{--sc:176,198,210}
.city[data-look$=night]{--fg:#fff;--fg2:#d9e2f2;--sc:16,32,68;--on:#fff}
.city [hidden]{display:none !important}
.pic{position:absolute;inset:0;overflow:hidden;touch-action:pan-y;cursor:grab} .city.zoom .pic{cursor:default}
.fit{position:absolute;transform-origin:0 0;will-change:transform} .fit img{position:absolute;inset:0;width:100%;height:100%;display:block;user-select:none;-webkit-user-drag:none} #pins,#tags{pointer-events:none} #pins button{pointer-events:auto}
#dim{position:absolute;inset:0;background:rgb(10,20,44,var(--dm,.42));opacity:0;transition:opacity .9s} .city[data-look$=dawn]{--dm:.38} .city[data-look$=dusk]{--dm:.32} .city[data-look$=night]{--dm:.24}
#hl div{position:absolute;opacity:0;transition:opacity .7s} #hl div.in{opacity:1} #hl img + img{opacity:0;transform:translateY(1.6%);transition:opacity .7s,transform .9s cubic-bezier(.2,.8,.2,1)} #hl .in img{opacity:1;transform:none}
.zl{position:absolute;transform:translate(-50%,-100%);transform-origin:50% 100%;background:#fff;color:#1a1d21;border-radius:10px;padding:7px 12px;font-size:14px;font-weight:600;line-height:1.35;box-shadow:0 3px 14px rgba(10,20,40,.35);white-space:nowrap;opacity:0;transition:opacity .4s;pointer-events:none} .zl.h{transform:translate(-50%,0);transform-origin:50% 0} .zl span{display:block;font-weight:400;font-size:13px;color:#39424d} .zl i{display:inline-block;width:12px;height:12px;border-radius:50%;margin:5px 4px 0 0}
@media (max-width:640px){ .zl.t{--x:66.7 !important;--y:43.5 !important;transform:translate(-50%,0)} .zl.h{--x:24.4 !important;--y:21 !important} }
.city[data-at=transit] .zl.t,.city[data-at=housing] .zl.h{opacity:1;transition-delay:1.6s}
#live{transition:opacity .6s;position:absolute;inset:0;width:100%;height:100%;pointer-events:none}
#flakes{position:absolute;inset:0;width:100%;height:100%;pointer-events:none}
.scrim{position:absolute;inset:0;pointer-events:none;background:radial-gradient(ellipse 760px 470px at 200px 100%,rgba(var(--sc),.94) 30%,rgba(var(--sc),.6) 62%,rgba(var(--sc),0));transition:opacity .5s}
.city.zoom .scrim{background:radial-gradient(ellipse 860px 600px at 200px 100%,rgba(var(--sc),.96) 42%,rgba(var(--sc),.78) 66%,rgba(var(--sc),0))}
.cin{position:absolute;left:max(24px,calc((100% - 1200px) / 2),env(safe-area-inset-left));bottom:60px;width:min(480px,calc(100% - 48px))}
.city h1{margin:0 0 12px;font-size:64px;line-height:1;letter-spacing:-.04em;font-weight:600;white-space:nowrap}
.city .lede{margin:0;font-size:19px;line-height:1.45;color:var(--fg2)}
.hh{animation:hhin .6s .15s cubic-bezier(.2,.8,.2,1) both} @keyframes hhin{from{opacity:0;transform:translateY(16px)}to{opacity:1;transform:none}}
.city .ask{margin:0;font-size:46px;line-height:1.06;letter-spacing:-.035em;font-weight:600;color:var(--fg);text-wrap:balance} .lab b{font-weight:600;color:var(--fg);font-variant-numeric:tabular-nums} .lab{text-wrap:balance;margin:12px 0 0;font-size:20px;line-height:1.3;color:var(--fg2)}
.spot{position:absolute;z-index:2;width:44px;height:44px;margin:-22px 0 0 -22px;border:0;background:none;padding:0;cursor:pointer;transition:opacity .3s}
.spot i{position:absolute;inset:13px;border-radius:50%;background:#fff;border:5px solid #e4002b;box-shadow:0 2px 8px rgba(10,20,40,.45);transition:transform .2s}
.spot::before{content:"";position:absolute;inset:13px;border-radius:50%;background:#e4002b;animation:spot 2.8s ease-out infinite}
.spot:nth-of-type(2)::before{animation-delay:.5s}.spot:nth-of-type(3)::before{animation-delay:1s}.spot:nth-of-type(4)::before{animation-delay:1.5s}.spot:nth-of-type(5)::before{animation-delay:2s}
@keyframes spot{from{opacity:.6;transform:scale(1)}to{opacity:0;transform:scale(3)}}
.spot span{position:absolute;left:50%;bottom:36px;transform:translate(-50%,4px);background:#fff;color:var(--sc-ink);font-size:14px;font-weight:600;border-radius:10px;padding:5px 11px;box-shadow:0 2px 10px rgba(10,20,40,.28);opacity:0;transition:opacity .15s,transform .15s;pointer-events:none;white-space:nowrap}
.spot:focus-visible span,.spot.hot span{opacity:1;transform:translate(-50%,0)} .spot.hot i{transform:scale(1.25)}
@media (hover:hover){ .spot:hover span{opacity:1;transform:translate(-50%,0)} .spot:hover i{transform:scale(1.25)} }
.city.zoom .spot{opacity:0;pointer-events:none}
.eg{position:absolute;z-index:1;width:48px;height:48px;margin:-24px 0 0 -24px;border:0;background:none;padding:0;cursor:pointer;border-radius:50%}
.egg{position:absolute;left:50%;top:22px;transform:translateX(-50%);margin:0;background:#fff;color:var(--sc-ink);border-radius:14px;padding:9px 16px;font-size:15px;font-weight:600;box-shadow:0 4px 18px rgba(10,20,40,.3);z-index:5;animation:eggin .35s cubic-bezier(.3,1.5,.5,1);max-width:calc(100% - 40px);text-align:center} .egg small{display:block;font-weight:500;font-size:13px;color:var(--sc-ink2)}
@keyframes eggin{from{opacity:0;transform:translate(-50%,-14px)}to{opacity:1;transform:translate(-50%,0)}}
html body .whole{margin:0 0 16px;display:inline-flex;align-items:center;gap:7px;min-height:44px;border:0;border-radius:22px;background:#fff;color:var(--sc-ink);font:600 14.5px var(--sc-font);padding:0 17px 0 13px;box-shadow:0 2px 10px rgba(10,20,40,.18);cursor:pointer} .whole svg{width:16px;height:16px}
.looks{position:absolute;right:max(20px,env(safe-area-inset-right));bottom:48px;z-index:3;display:flex;gap:8px}
.looks button{width:44px;height:44px;border-radius:50%;border:0;background:rgba(255,255,255,.95);color:var(--sc-ink2);box-shadow:0 2px 10px rgba(10,20,40,.22);display:grid;place-items:center;cursor:pointer;padding:0}
.looks svg{width:21px;height:21px;fill:none;stroke:currentColor;stroke-width:1.8;stroke-linecap:round;stroke-linejoin:round}
.pks{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:8px;margin-top:20px}
.pk{font:inherit;font-size:13.5px;font-weight:600;color:var(--sc-ink);background:#fff;border:2px solid transparent;border-radius:16px;padding:6px 0 9px;display:flex;flex-direction:column;align-items:center;gap:2px;cursor:pointer;min-width:0;box-shadow:0 2px 10px rgba(10,20,40,.16);transition:border-color .15s,box-shadow .15s,transform .2s cubic-bezier(.3,1.5,.5,1)}
.pk img{width:56px;height:56px;object-fit:contain;display:block;transition:transform .25s cubic-bezier(.3,1.6,.5,1)} .pk[aria-pressed=true]{border-color:#41b6e6;color:var(--sc-navy2,#1d4580)} .pk[aria-pressed=true] img{transform:scale(1.1)}
@media (hover:hover){ .pk:hover{transform:translateY(-3px);box-shadow:0 10px 22px rgba(10,20,40,.26)} }
.pis{margin-top:16px} .city:not(.zoom) .pis{display:none} .pi{animation:hhin .5s .25s cubic-bezier(.2,.8,.2,1) both}
.pi p{margin:0 0 14px;font-size:17px;line-height:1.45;color:var(--fg2)} .pi label{display:block;font-size:15px;color:var(--fg2)}
.city:is([data-look$=dusk],[data-look$=night]) .pi a.bigbtn{background:#fff !important;color:var(--sc-navy2,#1d4580) !important;border-color:#fff !important}
/* The rest of the page is a sheet that slides up over the picture; its top edge shows so people know to scroll. */
.below{position:relative;z-index:1;margin-top:-24px;background:var(--sc-page,#f3f5f7);border-radius:26px 26px 0 0;box-shadow:0 -10px 36px rgba(10,20,44,.22)} .below::before{content:"";display:block;width:44px;height:5px;border-radius:3px;background:#c3cad2;margin:0 auto;position:relative;top:11px} .below > .band:first-of-type{padding-top:32px} .below .band{background:none;border:0;padding-block:30px}
.veil{position:absolute;inset:0;background:#0a142c;opacity:0;pointer-events:none;z-index:4}
.free{margin:0;padding:0 24px 40px;text-align:center;font-size:14px;color:var(--sc-ink2)}
#gapR{-webkit-appearance:none;appearance:none;width:100%;height:46px;margin:2px 0 8px;background:none;touch-action:pan-y;--t:rgba(90,110,140,.4);--f:var(--sc-navy)} .city:is([data-look$=dusk],[data-look$=night]) #gapR{--t:rgba(255,255,255,.3);--f:#41b6e6}
#gapR::-webkit-slider-runnable-track{height:12px;border-radius:6px;background:linear-gradient(90deg,var(--f) var(--p,0%),var(--t) var(--p,0%))} #gapR::-moz-range-track{height:12px;border-radius:6px;background:linear-gradient(90deg,var(--f) var(--p,0%),var(--t) var(--p,0%))}
#gapR::-webkit-slider-thumb{-webkit-appearance:none;width:36px;height:36px;margin-top:-12px;border-radius:50%;background:#fff;border:5px solid var(--sc-navy);box-shadow:0 2px 8px rgba(10,20,40,.3)} #gapR::-moz-range-thumb{width:27px;height:27px;border-radius:50%;background:#fff;border:5px solid var(--sc-navy)}
.city :focus-visible{outline:3px solid #41b6e6;outline-offset:2px}
@media (max-width:1100px){ .city h1{font-size:54px} .city .ask{font-size:40px} .cin{width:min(440px,calc(100% - 48px));bottom:50px} }
@media (max-width:640px){
  .city{height:clamp(480px,calc(100svh - 58px - 66px),900px)}
  .scrim{background:linear-gradient(0deg,rgb(var(--sc)) 24%,rgba(var(--sc),.86) 36%,rgba(var(--sc),0) 58%)} .city.zoom .scrim{background:linear-gradient(0deg,rgb(var(--sc)) 46%,rgba(var(--sc),.86) 56%,rgba(var(--sc),0) 72%)}
  .below{margin-top:-22px;border-radius:22px 22px 0 0} .below > .band:first-of-type{padding-top:26px} .below .band{padding-block:20px} .sh{flex-direction:column;align-items:flex-start;gap:4px;margin-bottom:14px} .sh .shl{justify-content:flex-start} .wnews{scroll-padding-left:16px}
  .cin{left:16px;right:16px;width:auto;bottom:38px} .city h1{font-size:min(37px,8.5vw);letter-spacing:-.035em;margin-bottom:6px} .city .lede{font-size:16px} .city .ask{font-size:min(29px,7.4vw)} .lab{font-size:16px;margin-top:6px}
  html body .whole{position:absolute;left:14px;top:12px;margin:0;z-index:3}
  .looks{top:14px;right:14px;bottom:auto} .looks button{width:40px;height:40px}
  .pks{gap:6px;margin-top:14px} .pk{font-size:12.5px;border-radius:14px;padding:4px 0 6px} .pk img{width:46px;height:46px} .pis{margin-top:12px} .pi p{font-size:15.5px;margin-bottom:12px} .pi a.bigbtn{width:100%;justify-content:center} .egg{top:66px}
}
@media (max-width:480px){ html[lang=es] .pk{font-size:11px;letter-spacing:-.02em} }
@media (max-width:360px){ .city h1{font-size:31px} .pk{font-size:11px} .pk img{width:40px;height:40px} }
@media (max-height:520px) and (min-width:641px){ .pk img{display:none} .city h1{font-size:40px} }
@media (prefers-reduced-motion:reduce){ .hh,.pi,.pk,.pk img,.spot::before,.egg{transition:none;animation:none} }
'''
s=s[:a]+css+s[b:]
# drop D-only rules that followed
s=re.sub(r'\n@keyframes lpin.*?\n','\n',s); s=re.sub(r'@media \(hover:hover\)\{ \.pk:hover\{border-color:var\(--sc-navy\)\} \}\n','',s)
a=s.index('@media (max-width:1000px){ .lpd'); b=s.index('</style>',a)
s=s[:a]+'@media (max-width:640px){ .more.six{grid-template-columns:1fr 1fr} }\n'+s[b:]
s=s.replace('Or look something up','Find out what’s happening near you')
# what's below the picture: the week's news first, then your address, your ward, plans and the basics
m0=s.index('  <section class="band look"'); m1=s.index('</main>',m0); B=s[m0:m1]
S=re.findall(r'  <section class="band.*?</section>\n',B,flags=re.S); k=lambda i:next(x for x in S if f'id="{i}"' in x); ad='  <div class="wrap"><div data-ad="home"></div></div>\n'
s=s[:m0]+'  <div class="below" id="below">\n'+''.join(k(i) for i in('weekH','lookH','ywH','plansH'))+ad+k('learnH')+'  <p class="free">Free, no sign-up. Every number has a source.</p>\n  </div>\n'+s[m1:]
open('preview/home-e/index.html','w').write(s)
