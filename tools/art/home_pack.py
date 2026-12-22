"""frames from city.py -> the home page's loop:  python3 tools/art/home_pack.py <look> <framesdir> <outdir>
Writes city-<look>.webp (first frame) and city-<look>.mp4 (8 seconds, 24 a second, seamless)."""
import sys, os, json, subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
L, D, O = sys.argv[1], sys.argv[2].rstrip("/") + "/", sys.argv[3].rstrip("/") + "/"
BG = {"day": "#e9efe9", "night": "#26375a", "snow": "#e6ecf2", "snownight": "#22314f"}[L]; SH = {"day": 70, "snow": 62, "night": 120, "snownight": 120}[L]
base = Image.open(D + "base.png").convert("RGBA"); w, h = base.size; W, H = w // 2 * 2, h // 2 * 2
a = np.asarray(base.getchannel("A")).astype(np.float32); ys, xs = np.where(a > 128); x0, x1, y0, y1 = xs.min(), xs.max(), ys.min(), ys.max()
# the board's soft shadow on the page: its own outline, pushed down and left and blurred
sh = Image.fromarray(a.astype(np.uint8)).resize((w // 4, h // 4)); s2 = Image.new("L", sh.size, 0); s2.paste(sh, (-6, 8)); s2 = s2.filter(ImageFilter.GaussianBlur(9)).resize((w, h)); edge = np.ones((h, w), np.float32); r = 26
for k in range(r): edge[k] = np.minimum(edge[k], k / r); edge[-1 - k] = np.minimum(edge[-1 - k], k / r); edge[:, k] = np.minimum(edge[:, k], k / r); edge[:, -1 - k] = np.minimum(edge[:, -1 - k], k / r)
page = Image.new("RGB", (w, h), BG); page.paste(Image.new("RGB", (w, h), "#1a2433" if "night" not in L else "#0a1122"), (0, 0), Image.fromarray((np.asarray(s2).astype(np.float32) * edge * SH / 255).astype(np.uint8)))
def flat(i): o = page.copy(); o.paste(i, (0, 0), i); return o
still = flat(base); v = D + "v/"; os.makedirs(v, exist_ok=True); n = len([f for f in os.listdir(D) if f.startswith("city_") and f.endswith(".png")])
for k in range(n):
    f = flat(Image.open(D + f"city_{k:03d}.png").convert("RGBA")); m = Image.new("L", (w, h), 0); d = ImageDraw.Draw(m)
    for q in json.load(open(D + f"city_{k:03d}.json")): d.rectangle(q, fill=255)
    o = still.copy(); o.paste(f, (0, 0), m.filter(ImageFilter.GaussianBlur(1.6))); o.crop((0, 0, W, H)).save(v + f"{k:03d}.png", compress_level=1)
subprocess.run(f'ffmpeg -y -loglevel error -stream_loop 2 -framerate {n / 8} -i {v}%03d.png -vf "scale=in_range=pc:out_color_matrix=bt709:out_range=tv:flags=accurate_rnd+full_chroma_int,format=yuv420p,setparams=colorspace=bt709:range=tv,minterpolate=fps=24:mi_mode=mci:mc_mode=aobmc:vsbmc=1,trim=start=8:end=16,setpts=PTS-STARTPTS" -c:v libx264 -crf 23 -preset slow -colorspace bt709 -color_primaries bt709 -color_trc bt709 -color_range tv -movflags +faststart -an {O}city-{L}.mp4', shell=True, check=True)
Image.open(v + "000.png").save(O + f"city-{L}.webp", quality=84, method=5); print({f: os.path.getsize(O + f) // 1024 for f in (f"city-{L}.mp4", f"city-{L}.webp")}, (W, H))
