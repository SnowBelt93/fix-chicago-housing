"""Smaller copies of three big files for the Bears page, holding only what it uses. Same numbers, fewer bytes.
    python3 tools/bears/slim.py        (after tools/bears/build.py, or when transit/data/net.json or geo.json changes;
                                        then run  node tools/bears/sites.cjs )
  bears/data/net.json    lines, lake and city limits from transit/data/net.json
  bears/data/roads.gz    expressways and main streets from transit/data/geo.json, in the same order
  bears/data/blocks.gz   bears/data/blocks.bin, in the same order (the game-day dice depend on it)
roads.gz, unpacked: uint32 length of a JSON, the JSON [names, expressway pieces, all pieces, points], then columns written as all
the low bytes, then all the high bytes: name number, points in each piece (16 bits), and x and y of every point as the step from the
point before it (24 bits, meters). blocks.gz, unpacked: uint32 n, then x and y (steps from the block before), people, homes, jobs (16 bits)."""
import gzip, json, os, struct
import numpy as np
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); P = lambda *a: os.path.join(ROOT, *a)
def planes(a):   # 16-bit numbers as all the low bytes, then all the high bytes: gzip finds far more to repeat
    a = np.asarray(a).astype(np.int64); u = (a & 0xffff).astype('<u2'); return (u & 255).astype(np.uint8).tobytes() + (u >> 8).astype(np.uint8).tobytes()
def planes3(a): u = np.asarray(a).astype(np.int64) & 0xffffff; return b''.join(((u >> k) & 255).astype(np.uint8).tobytes() for k in (0, 8, 16))   # 24-bit, for steps longer than 32 km
def pack(path, b): open(P('bears', 'data', path), 'wb').write(gzip.compress(b, 9, mtime=0))
net = json.load(open(P('transit', 'data', 'net.json')))
line = lambda l: {k: l[k] for k in ('id', 'color', 'paths') if k in l}
json.dump({'lLines': [line(l) for l in net['lLines']], 'metraLines': [line(l) for l in net['metraLines']], 'southShore': {'lines': [line(l) for l in net['southShore']['lines']]}, 'lake': net['lake'], 'cityOutline': net['cityOutline']},
          open(P('bears', 'data', 'net.json'), 'w'), separators=(',', ':'))
geo = json.load(open(P('transit', 'data', 'geo.json'))); names, ix, nm, cnt, xs, ys = [], {}, [], [], [], []
px = py = 0
for cls in ('motorway', 'arterial'):
    for name, c in geo[cls]:
        name = name or ''
        if name not in ix: ix[name] = len(names); names.append(name)
        nm.append(ix[name]); cnt.append(len(c) // 2)
        for i in range(0, len(c), 2): xs.append(c[i] - px); ys.append(c[i + 1] - py); px, py = c[i], c[i + 1]
assert all(isinstance(v, int) for v in xs[:1000]) and len(names) < 65536
head = json.dumps([names, len(geo['motorway']), len(nm), len(xs)], separators=(',', ':'), ensure_ascii=False).encode()
pack('roads.gz', struct.pack('<I', len(head)) + head + planes(nm) + planes(cnt) + planes3(xs) + planes3(ys))
b = open(P('bears', 'data', 'blocks.bin'), 'rb').read(); n = struct.unpack_from('<I', b)[0]
X, Y = [np.frombuffer(b, '<i2', n, 4 + 2 * n * i).astype(np.int64) for i in range(2)]; R = [np.frombuffer(b, '<u2', n, 4 + 2 * n * (2 + i)) for i in range(3)]
pack('blocks.gz', struct.pack('<I', n) + planes(np.diff(X, prepend=0)) + planes(np.diff(Y, prepend=0)) + b''.join(planes(r) for r in R))
for f in ('net.json', 'roads.gz', 'blocks.gz'): print(f, os.path.getsize(P('bears', 'data', f)))
