"""Writes /mayor/index.html from tools/mayor/data.py.   python3 tools/mayor/page.py"""
import html, json, os, re, sys
H = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(H)); sys.path[:0] = [H, os.path.join(ROOT, 'tools', 'site')]
from nav import nav_for
from data import C, S, I, Q, CHECKED
P = lambda *a: os.path.join(ROOT, *a); e = html.escape
hd = open(P('press', 'index.html')).read(); header = re.sub(r'<nav class="sc-nav".*?</nav>', lambda m: nav_for('/mayor/'), re.search(r'<header class="sc-head">.*?</header>', hd, re.S).group(0), flags=re.S)
D = json.dumps(dict(c=[[k, n, j, u] for k, n, j, u in C], s=S, i=[[k, n, w, d] for k, n, w, d in I], q=Q), ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')
T = 'Who should run Chicago?'; DESC = 'Fourteen people are running for mayor of Chicago. Compare what each has said on housing, taxes, police, the CTA, schools and more, with a link for every line.'
who = ''.join(f'<li><b translate="no">{e(n)}</b><span>{e(j)}</span>' + (f'<a href="{e(u)}" target="_blank" rel="noopener">Campaign site</a>' if u else '<em>We didn’t find a campaign site</em>') + '</li>' for k, n, j, u in C)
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
<div class="sc-pghead"><div><p class="sc-trail"><a href="/">Home</a> › Race for mayor</p><h1>{T}</h1><p class="sc-lede">Fourteen people are on the ballot for mayor on Feb. 23. Say what you think, then see what they’ve said. Every line links to where they said it.</p></div><img class="sc-pgart" src="/shape/art/podiums.webp" width="1600" height="860" alt="Fourteen identical podiums on a stage"></div>

<section class="mc" id="you" aria-labelledby="youH"><h2 id="youH">Start with what you think</h2><p class="sub">Seven questions where the candidates give different answers. Nothing you tap leaves your phone or computer.</p><div id="quiz" aria-live="polite"></div></section>

<section class="mc" id="issues" aria-labelledby="isH"><div class="mh"><div><h2 id="isH">What do they say about it?</h2><p class="sub">Pick an issue. Everyone is listed in ballot order.</p></div><label class="hn"><span>Hide the names</span><button type="button" class="sc-switch" role="switch" aria-checked="false" aria-label="Hide the names" id="hide"><i></i></button></label></div><div class="chips" role="group" aria-label="Issue" id="isc"></div><p class="can" id="can"></p><div class="ps" id="ps"></div><p class="none" id="none"></p></section>

<section class="mc" id="side" aria-labelledby="sdH"><h2 id="sdH">Put them side by side</h2><p class="sub">Pick two or three.</p><div class="pick" id="pick"></div><div class="sbs" id="sbs"></div></section>

<section class="mc two" aria-label="Dates and candidates"><div><h2>Hear them in person</h2><p class="sub">WTTW has invited all the candidates to a forum on Jan. 25 at 8 p.m. It airs on Channel 11.</p><p class="go"><a class="sc-btn" href="https://news.wttw.com/2026/12/17/wttw-news-host-chicago-mayoral-forum-featuring-all-candidates" target="_blank" rel="noopener">About the forum</a></p></div><div><h2>Get ready to vote</h2><p class="sub">Dates to register and vote, and everything else on the ballot, from the Chicago Board of Elections.</p><p class="go"><a class="sc-btn primary" href="/progress/decisions/city-election-2027/">Dates and ballot questions</a></p></div></section>

<section class="mf"><details><summary>Who’s running</summary><ul class="who">{who}</ul><p class="fine">In ballot order, from the <a href="https://cboeprod.blob.core.usgovcloudapi.net/prod/2026-12/Candidate%20List_20261222-1.pdf" target="_blank" rel="noopener">Board of Elections’ list of Dec. 22</a>. Challenges to some candidates were still being decided, so names can come off.</p></details>
<details><summary>How we did this</summary><ul class="how"><li>We used each candidate’s campaign site, interviews, answers to questionnaires, and what they’ve done in office. Last read {CHECKED}.</li><li>Each line is our short version of what they said. The link goes to the original.</li><li>We asked the same thing of all 14, and show at most three lines a person on each issue. When we found nothing, we say so. It doesn’t mean they have no opinion.</li><li>We don’t check whether a promise would work or whether a claim about their record is right.</li><li>We don’t endorse anyone, score anyone or tell you who fits you best. No campaign has paid for or reviewed this page.</li><li>We couldn’t open one source ourselves: The Real Deal’s September interview with Joe Holberg, for his answer on the employer tax. That answer comes from <a href="https://playpotus.com/il/chicago/joe-holberg" target="_blank" rel="noopener">a candidate guide that quotes it</a>.</li></ul></details>
<p class="fix">Is something wrong or missing? Campaigns and voters can write to <a href="mailto:hello@shapechicago.city?subject=Race%20for%20mayor">hello@shapechicago.city</a> with a link.</p></section>
</main>
<footer class="sc-foot" data-sc-foot>Not affiliated with the City of Chicago.</footer>
<script id="md" type="application/json">{D}</script>
<script src="/mayor/mayor.js"></script>
</body>
</html>
''')
print(sum(len(l) for *_, d in I for l in d.values()), 'statements')
