"""The change of year. Used by build.py and tools/checks/check.py.
In January there is too little of the new year to say anything ("14 homes permitted, 200% finished"), so every count that starts over keeps showing the finished year until its data runs into February.
After that, pages say "this year" only when the year on the page is the year it is (ty())."""
import time
TYR = int(time.strftime('%Y'))
def ty(y, so=False):      # "this year" / "so far this year", or "in 2026" once it isn't
    return ('so far this year' if so else 'this year') if int(y) == TYR else f'in {y}'
def then(y): return 'by then last year' if int(y) == TYR else f'by then in {int(y) - 1}'
def homes(T):
    """tracker/data.json"""
    if T['through'][5:7] != '01' or T['ytd']['year'] != int(T['through'][:4]): return T
    y = T['ytd']['year'] - 1; V = {r['year']: r for r in T['years']}
    return {**T, 'years': [r for r in T['years'] if r['year'] <= y], 'ytd': dict(year=y, homes=V[y]['homes'], prev=V[y - 1]['homes'], days=365, needed_so_far=T['goal']['close'])}
def times(TL):
    """tracker/timelines.json: the newest year with enough permits for a median to mean something (the lot tool does the same)"""
    ys = [y for y in sorted(TL['years']) if (TL['years'][y].get('all') or {}).get('n', 0) >= 200]; return ys[-1] if ys else sorted(TL['years'])[0]
def streets(D):
    """tracker/streets.json: each count has its own last day, and the two that are split by way of getting around follow theirs"""
    if not D: return D
    out = dict(D); back = {}
    for k, g in D.items():
        if isinstance(g, dict) and 'ytd' in g and g.get('through', '')[5:7] == '01':
            y = int(g['through'][:4]) - 1; Y = {a: b for a, b in (g.get('years') or {}).items() if int(a) <= y}
            if str(y) in Y and str(y - 1) in Y: out[k] = {**g, 'years': Y, 'through': f'{y}-12-31', 'ytd': Y[str(y)], 'ytd_prev': Y[str(y - 1)]}; back[k + '_by'] = y
    for k, y in back.items():
        if k in D: out[k] = {w: {**g, 'years': {a: b for a, b in g['years'].items() if int(a) <= y}, 'ytd': g['years'].get(str(y), 0), 'ytd_prev': g['years'].get(str(y - 1), 0)} for w, g in D[k].items()}
    return out
