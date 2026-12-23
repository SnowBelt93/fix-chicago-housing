"""Writes block/index.html from the shared header (lot/index.html) and block/body.html.  python3 tools/block_page.py"""
import re, os, sys
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); L=open(R+'/lot/index.html').read(); sys.path.insert(0,R+'/tools/site')
head=L[L.index('<header class="sc-head"'):L.index('</header>')+9]
try:
    from nav import nav_for; head=re.sub(r'<nav class="sc-nav".*?</nav>',lambda m:nav_for('/block/'),head,flags=re.S)
except Exception as e: print('nav',e)
icons=''.join(re.findall(r'<link rel="(?:icon|apple-touch-icon|manifest)[^>]*>\n?',L))
T='Build your block'; D="A real Chicago block as a clay model. Drop in a three-flat, a coach house or a tower and see which lots today's zoning allows it on."
open(R+'/block/index.html','w').write(f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{T} · Shape Chicago</title>
<meta name="description" content="{D}">
<meta property="og:title" content="{T}"><meta property="og:description" content="{D}">
<meta property="og:image" content="https://shapechicago.city/shape/art/og-block.jpg"><meta property="og:url" content="https://shapechicago.city/block/"><meta name="twitter:card" content="summary_large_image">
<link rel="canonical" href="https://shapechicago.city/block/">
{icons}<script src="/shape/guard.js"></script>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Instrument+Sans:wght@400;500;600;700&display=swap">
<link rel="stylesheet" href="/shape/shape.css">
<link rel="stylesheet" href="/block/block.css">
<script type="importmap">{{"imports":{{"three":"https://unpkg.com/three@0.169.0/build/three.module.min.js"}}}}</script>
</head>
<body>
{head}
{open(R+'/block/body.html').read()}<script src="/shape/shape.js"></script>
<script src="/shape/addr.js"></script>
<script type="module" src="/block/block.js"></script>
</body>
</html>
''')
