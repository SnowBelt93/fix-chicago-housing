"""Writes /mayor/index.html from tools/mayor/data.py.   python3 tools/mayor/page.py"""
import html, json, os, re, sys
H = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(H)); sys.path[:0] = [H, os.path.join(ROOT, 'tools', 'site')]
from nav import nav_for
from data import C, S, I, Q, CHECKED
P = lambda *a: os.path.join(ROOT, *a); e = html.escape
hd = open(P('press', 'index.html')).read(); header = re.sub(r'<nav class="sc-nav".*?</nav>', lambda m: nav_for('/mayor/'), re.search(r'<header class="sc-head">.*?</header>', hd, re.S).group(0), flags=re.S)
SHORT = dict(housing='Housing', taxes='Taxes', pensions='Pensions', police='Police', care='Mental health', cta='CTA', schools='Schools', immigration='Immigration', jobs='Jobs', water='Water and air')
ICON = dict(housing='z_3flat', taxes='b_property', pensions='p_pay', police='m_police', care='m_care', cta='train', schools='m_school', immigration='m_globe', jobs='b_biz', water='m_water')
ON = dict(shot='police', cops='police', head='taxes', rich='taxes', close='schools', city='immigration', flats='housing')      # which issue each yes-or-no question sits under
assert set(ON) == {q[0] for q in Q} and set(ICON) == {i[0] for i in I} == set(SHORT)
D = json.dumps(dict(c=[[k, n, j, u] for k, n, j, u in C], s=S, i=[[k, n, w, d, SHORT[k], ICON[k]] for k, n, w, d in I], q=[[ON[q[0]], *q[1:]] for q in Q]), ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')
T = 'Who’s running for mayor?'; DESC = 'Fourteen people are running for mayor of Chicago. Pick an issue and see what each one has said, with a link to where they said it.'
open(P('mayor', 'index.html'), 'w').write(f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<link rel="icon" href="/shape/icon.svg" type="image/svg+xml"><link rel="icon" href="/favicon.ico" sizes="32x32"><link rel="apple-touch-icon" href="/shape/icon-180.png"><link rel="manifest" href="/site.webmanifest"><script src="/shape/guard.js"></script><meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{T} · Shape Chicago</title>
<meta name="description" content="{DESC}"><meta property="og:title" content="{T}"><meta property="og:description" content="{DESC}"><meta name="twitter:card" content="summary_large_image">
<link rel="canonical" href="https://shapechicago.city/mayor/">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Instrument+Sans:wght@400;500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/shape/shape.css"><link rel="stylesheet" href="/mayor/mayor.css">
<script src="/shape/shape.js" defer></script>
</head>
<body class="my">
{header}
<main class="sc-main">
<div class="sc-pghead"><div><p class="sc-trail"><a href="/">Home</a> › Race for mayor</p><h1>{T}</h1><p class="sc-lede">Fourteen people. The election is Feb. 23. Pick what matters to you and see what each one says about it.</p></div><img class="sc-pgart" src="/shape/art/podiums.webp" width="1600" height="860" alt="Fourteen identical podiums on a stage"></div>

<section class="mc" id="mm" aria-label="Compare the candidates"><div class="sc-seg" role="group" aria-label="Show" id="by"><button type="button" data-v="i" aria-pressed="true">By issue</button><button type="button" data-v="c" aria-pressed="false">By candidate</button></div><div class="g"><nav class="rail" id="rail" aria-label="Pick one"></nav><div class="pane" id="pane" aria-live="polite"></div></div></section>

<ul class="when"><li><b>Jan. 25</b><span>All the candidates are invited to <a href="https://news.wttw.com/2026/12/17/wttw-news-host-chicago-mayoral-forum-featuring-all-candidates" target="_blank" rel="noopener">WTTW’s forum</a>, 8 p.m. on Channel 11.</span></li><li><b>Feb. 23</b><span>Election day. <a href="/progress/decisions/city-election-2027/">How to register and vote</a>, and what else is on the ballot.</span></li></ul>

<section class="mf"><details><summary>How we did this</summary><ul class="how"><li>We used each candidate’s campaign site, interviews, answers to questionnaires, and what they’ve done in office. Last read {CHECKED}.</li><li>Each line is our short version of what they said. The link goes to the original.</li><li>We asked the same thing of all 14, list them in ballot order, and show at most three lines a person on each issue. When we found nothing, we say so. It doesn’t mean they have no opinion.</li><li>We don’t check whether a promise would work or whether a claim about their record is right.</li><li>We don’t endorse anyone, score anyone or tell you who fits you best. No campaign has paid for or reviewed this page.</li><li>The names come from the <a href="https://cboeprod.blob.core.usgovcloudapi.net/prod/2026-12/Candidate%20List_20261222-1.pdf" target="_blank" rel="noopener">Board of Elections’ list of Dec. 22</a>. Challenges to some candidates were still being decided, so names can come off.</li><li>We couldn’t open one source ourselves: The Real Deal’s September interview with Joe Holberg, for his answer on the employer tax. That answer comes from <a href="https://playpotus.com/il/chicago/joe-holberg" target="_blank" rel="noopener">a candidate guide that quotes it</a>.</li></ul></details>
<p class="fix">Something wrong or missing? Write to <a href="mailto:hello@shapechicago.city?subject=Race%20for%20mayor">hello@shapechicago.city</a> with a link.</p></section>
</main>
<footer class="sc-foot" data-sc-foot>Not affiliated with the City of Chicago.</footer>
<script id="md" type="application/json">{D}</script>
<script src="/mayor/mayor.js"></script>
</body>
</html>
''')
print(sum(len(l) for *_, d in I for l in d.values()), 'statements')
