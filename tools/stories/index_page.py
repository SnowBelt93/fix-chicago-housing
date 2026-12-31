"""Writes /stories/index.html: every story of ours, newest first. Add a row to S; never edit the page.   python3 tools/stories/index_page.py"""
import json, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); sys.path.insert(0, os.path.join(ROOT, 'tools', 'site')); from nav import nav_for
P = lambda *a: os.path.join(ROOT, *a)
TF = json.load(open(P('stories', 'two-flats', 'data.json')))['city']['n']
S = [('/mayor/#flow', 'Who’s paying for the race for mayor?', 'Fourteen people are running. We sorted their money by who gave it, then checked who also deals with City Hall.', '/shape/art/race.webp', 'Follow the money'),
     ('/stories/shops/', 'Why is the shop downstairs empty?', '350 new buildings, 78 shops with no business. More traffic doesn’t help.', '/shape/art/stories/shops_now.webp', 'Which building would you pick?'),
     ('/stories/approved/', 'The City Council said yes. Then what?', '398 housing plans passed. 111 have nothing to show for it.', '/shape/art/progress/zoning.webp', 'Follow them down the page'),
     ('/stories/two-flats/', 'What happened to Chicago’s two-flats?', f'{TF:,} small apartment buildings came down in ten years. We checked every lot.', '/shape/art/stories/tf_before.webp', 'See your neighborhood')]
# the home page's version of each: the finding in a number, and a second picture when there is a before and an after (shape/today.js)
O = json.load(open(P('stories', 'two-flats', 'data.json')))['city']['out']
FIND = {'/mayor/#flow': ('14', 'people are running. See who paid for each campaign.'), '/stories/shops/': ('78 of 350', 'new buildings have no business downstairs.'), '/stories/approved/': ('111 of 398', 'approved housing plans have nothing to show for it.'),
        '/stories/two-flats/': (f'{100 * O[0] / TF:.0f}%', 'of the lots where one was torn down are still empty.')}
PAIR = {'/stories/two-flats/': ['/shape/art/stories/block-wilcox-then.webp', '/shape/art/stories/block-wilcox-now.webp']}
json.dump([dict(u=u, t=t, i=PAIR.get(u) or [i], n=FIND[u][0], l=FIND[u][1]) for u, t, d, i, c in S], open(P('stories', 'list.json'), 'w'), ensure_ascii=False, separators=(',', ':'))
hd = open(P('press', 'index.html')).read(); header = re.sub(r'<nav class="sc-nav".*?</nav>', lambda m: nav_for('/stories/'), re.search(r'<header class="sc-head">.*?</header>', hd, re.S).group(0), flags=re.S)
rows = ''.join(f'<a class="si{" top1" if i == 0 else ""}" href="{h}"><span class="sip"><img src="{img}" alt=""{"" if i == 0 else " loading=lazy"}></span><span class="sit"><b>{t}</b><span>{d}</span><i>{c}</i></span></a>' for i, (h, t, d, img, c) in enumerate(S))
D = 'Stories Shape Chicago reported from the city’s own records: what we counted, what we found, and every row to check.'
open(P('stories', 'index.html'), 'w').write(f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<link rel="icon" href="/shape/icon.svg" type="image/svg+xml"><link rel="icon" href="/favicon.ico" sizes="32x32"><link rel="apple-touch-icon" href="/shape/icon-180.png"><link rel="manifest" href="/site.webmanifest"><script src="/shape/guard.js"></script><meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>Stories · Shape Chicago</title>
<meta name="description" content="{D}"><meta property="og:title" content="Stories"><meta property="og:description" content="{D}"><meta property="og:image" content="https://shapechicago.city/shape/art/og-stories.jpg"><meta name="twitter:card" content="summary_large_image">
<link rel="canonical" href="https://shapechicago.city/stories/">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Instrument+Sans:wght@400;500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/shape/shape.css"><link rel="stylesheet" href="/progress/progress.css">
<script src="/shape/shape.js" defer></script>
<style>
.sis{{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:16px;margin:8px 0 56px}}
.si{{display:flex;flex-direction:column;background:#fff;border:1px solid var(--sc-line);border-radius:18px;overflow:hidden;color:var(--sc-ink) !important;text-decoration:none !important;transition:transform .15s,box-shadow .15s,border-color .15s}}
.si:hover{{transform:translateY(-2px);border-color:var(--sc-navy);box-shadow:0 8px 24px rgba(43,93,160,.14)}}
.sip{{background:linear-gradient(#b5d9ea,#dfeef5);aspect-ratio:16/8;display:grid;place-items:center;overflow:hidden}}
.sip :is(img,canvas){{width:88%;height:92%;object-fit:contain}}
.sit{{padding:18px 22px 22px;display:flex;flex-direction:column;gap:8px;align-items:flex-start;flex:1}}
.sit b{{font-size:21px;line-height:1.2;letter-spacing:-.015em}}
.sit > span{{font-size:16px;line-height:1.5;color:var(--sc-ink2);text-wrap:pretty}}
.sit i{{font-style:normal;font-weight:600;color:var(--sc-navy);margin-top:auto;padding-top:4px}}
.si.top1{{grid-column:1/-1;display:grid;grid-template-columns:minmax(0,1.25fr) minmax(0,1fr)}}
.si.top1 .sip{{aspect-ratio:auto;min-height:340px}} .si.top1 .sit{{justify-content:center;padding:32px}} .si.top1 .sit b{{font-size:34px;line-height:1.08}} .si.top1 .sit > span{{font-size:18px}} .si.top1 .sit i{{margin-top:6px}}
.si:not(.top1){{display:grid;grid-template-columns:200px minmax(0,1fr);align-items:center}} .si:not(.top1) .sip{{height:100%;aspect-ratio:auto;min-height:150px}} .si:not(.top1) .sit{{padding:16px 22px}}
.sis{{grid-template-columns:repeat(3,minmax(0,1fr))}} @media (min-width:761px) and (max-width:1180px){{.sis{{grid-template-columns:minmax(0,1fr)}}}} @media (min-width:1181px){{.si:not(.top1){{display:flex}}.si:not(.top1) .sip{{height:auto;aspect-ratio:16/8;min-height:0}}.si:not(.top1) .sit{{padding:18px 22px 22px}}}}
@media (max-width:760px){{.sis{{gap:12px}}.si:not(.top1){{grid-template-columns:112px minmax(0,1fr)}}.si:not(.top1) .sip{{min-height:112px}}.si:not(.top1) .sit{{padding:12px 14px;gap:4px}}.si:not(.top1) .sit b{{font-size:17px}}.si:not(.top1) .sit > span{{font-size:14.5px;line-height:1.4}}.si:not(.top1) .sit i{{display:none}}.sis,.si.top1{{grid-template-columns:minmax(0,1fr)}}.si.top1 .sip{{min-height:0;aspect-ratio:16/9}}.si.top1 .sit{{padding:20px 22px 24px}}.si.top1 .sit b{{font-size:26px}}}}
</style>
</head>
<body class="pg">
{header}
<main class="sc-main">
<div class="sc-pghead"><div><p class="sc-trail"><a href="/">Home</a> › Our analysis</p><h1>Our analysis</h1><p class="sc-lede">Original reporting from the city’s own records.</p></div></div>
<div class="sis">{rows}</div>
</main>
<footer class="sc-foot" data-sc-foot>Not affiliated with the City of Chicago.</footer>
</body>
</html>
''')
print(len(S), 'stories')
