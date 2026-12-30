"""No card with a colored edge on one side (the owner, Dec. 28, 2026: "The one side color accent screams AI").
Lists any style that draws one: a thick border on a single side, a shadow with no blur that sticks out on one side,
or a hard-edged gradient strip. Rules between sections, chart axes, map keys and arrows are listed in OK.
Run: python3 tools/checks/edges.py   (exits 1 if it finds one)"""
import os, re, sys
OK = ("summary::", ".sc-ky", "lgtoggle::", ".pb", " th{", ".paper", ".cls", ".brand", ".hd1", ".pend", ".mast", "footer", ".tab", ".legs", ".sw-base", ".lname", "style=", "background:none", "height:0", ".policy.on", ".seg button")
SKIP = {"node_modules", ".git", "raw", "embed", "data", "b", ".walkart", "tools"}
R = re.compile(r"(border-(?:left|right|top|bottom)\s*:\s*([\d.]+)px[^;}\"']*|box-shadow\s*:\s*[^;}\"']+|background(?:-image)?\s*:\s*linear-gradient\((?:180deg,)?#?[^;}]*?0 [2-9]px[^;}]*)")
bad = []
for d, ds, fs in os.walk(os.path.join(os.path.dirname(__file__), "..", "..")):
    ds[:] = [x for x in ds if x not in SKIP]
    for f in fs:
        if not f.endswith((".html", ".css", ".js")): continue
        t = open(os.path.join(d, f), errors="ignore").read()
        for m in R.finditer(t):
            s = m.group(1); sel = t[max(t.rfind("}", 0, m.start()) + 1, m.start() - 400):m.start()]
            if any(o in (" " + sel[-160:].replace("\n", " ")) for o in OK): continue
            if s.startswith("border") and (float(m.group(2)) < 2 or "transparent" in s): continue
            if s.startswith("box"):
                hit = False
                for p in re.split(r",(?![^(]*\))", s.split(":", 1)[1]):
                    n = [float(x) for x in re.findall(r"(-?[\d.]+)(?:px)?(?=\s|$)", re.sub(r"[a-z-]+\([^)]*\)|#\w+", "", p))]
                    hit |= len(n) >= 2 and max(abs(n[0]), abs(n[1])) >= 2 and (len(n) < 3 or n[2] == 0)
                if not hit: continue
            bad.append(f"{os.path.relpath(os.path.join(d, f))}:{t.count(chr(10), 0, m.start()) + 1}  {sel.split('{')[0].strip()[-70:]}  {s[:90]}")
print("\n".join(bad) or "No one-side colored edges.")
sys.exit(bool(bad))
