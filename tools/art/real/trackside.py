"""Which way trains run on each track of the home page picture. After export.py (and put.py):
    python3 tools/art/real/trackside.py
Adds eld and raild to shape/art/home/live.json: 1 = trains follow the drawn path, -1 = the other way. The L keeps right, so on a pair of
tracks the train coming at you is on your left. The Union Pacific lines out of Ogilvie are the exception in Chicago: they keep left."""
import json, math, os
P = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../shape/art/home/live.json'); D = json.load(open(P))
EX, EY, _ = D['ax']; det = EX[0] * EY[1] - EX[1] * EY[0]; ground = lambda x, y: ((x * EY[1] - y * EY[0]) / det, (y * EX[0] - x * EX[1]) / det)      # picture -> meters
def sides(T):
    """For each track: at how many places its nearest neighbor is on the left of the drawn direction, and on the right."""
    W = [[ground(p[k], p[k + 1]) for k in range(0, len(p) - 1, 2)] for p, _ in T]; out = []
    for i, A in enumerate(W):
        L = R = 0
        for k in range(5, len(A) - 5, 8):
            ux, uy = A[k + 3][0] - A[k - 3][0], A[k + 3][1] - A[k - 3][1]; n = math.hypot(ux, uy) or 1; ux, uy = ux / n, uy / n; best = None
            for j, B in enumerate(W):
                if j == i: continue
                for m in range(2, len(B) - 2):
                    ox, oy = B[m][0] - A[k][0], B[m][1] - A[k][1]
                    if abs(ox) > 9 or abs(oy) > 9: continue
                    vx, vy = B[m + 2][0] - B[m - 2][0], B[m + 2][1] - B[m - 2][1]; s = ux * oy - uy * ox
                    if abs(vx * ux + vy * uy) > .9 * (math.hypot(vx, vy) or 1) and abs(s) > 1.5 and (best is None or abs(s) < abs(best)): best = s
            if best: L, R = L + (best > 0), R + (best < 0)
        out.append((L, R))
    return out
def ways(T, keep_left=False): return [(1 if i % 2 == 0 else -1) if L == R else (1 if (L > R) != keep_left else -1) for i, (L, R) in enumerate(sides(T))]
D['eld'], D['raild'] = ways(D['el']), ways(D['rail'], keep_left=True); print(sides(D['el']), D['eld']); print(sides(D['rail']), D['raild'])
json.dump(D, open(P, 'w'), separators=(',', ':'))
