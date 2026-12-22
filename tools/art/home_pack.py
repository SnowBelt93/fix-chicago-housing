"""frames from chicago.py -> the home page's loop:  python3 tools/art/home_pack.py <look> <framesdir> <outdir>
Writes city-<look>.webp (first frame), city-<look>.mp4 (8 seconds, 24 a second, seamless) and a smaller city-<look>-s.mp4.
The still city is used everywhere; each frame only fills in the boxes around what moves."""
import sys, os, json, subprocess
from PIL import Image, ImageDraw, ImageFilter
L, D, O = sys.argv[1], sys.argv[2].rstrip("/") + "/", sys.argv[3].rstrip("/") + "/"; os.makedirs(O, exist_ok=True)
still = Image.open(D + "base.png").convert("RGB"); w, h = still.size; v = D + "v/"; os.makedirs(v, exist_ok=True); n = len([f for f in os.listdir(D) if f.startswith("city_") and f.endswith(".png")])
for k in range(n):
    m = Image.new("L", (w, h), 0); d = ImageDraw.Draw(m)
    for q in json.load(open(D + f"city_{k:03d}.json")):
        if q[2] > q[0] and q[3] > q[1]: d.rectangle(q, fill=255)
    o = still.copy(); o.paste(Image.open(D + f"city_{k:03d}.png").convert("RGB"), (0, 0), m.filter(ImageFilter.GaussianBlur(1.6))); o.save(v + f"{k:03d}.png", compress_level=1)
C = "-colorspace bt709 -color_primaries bt709 -color_trc bt709 -color_range tv -movflags +faststart -an"
def enc(size, crf, out): subprocess.run(f'ffmpeg -y -loglevel error -stream_loop 2 -framerate {n / 8} -i {v}%03d.png -vf "scale={size}:in_range=pc:out_color_matrix=bt709:out_range=tv:flags=lanczos+accurate_rnd+full_chroma_int,format=yuv420p,setparams=colorspace=bt709:range=tv,minterpolate=fps=24:mi_mode=mci:mc_mode=aobmc:vsbmc=1,trim=start=8:end=16,setpts=PTS-STARTPTS" -c:v libx264 -crf {crf} -preset slow {C} {O}{out}', shell=True, check=True)
enc(f"{w}:{h}", 24, f"city-{L}.mp4"); enc(f"{w * 2 // 3 // 2 * 2}:{h * 2 // 3 // 2 * 2}", 25, f"city-{L}-s.mp4")
Image.open(v + "000.png").save(O + f"city-{L}.webp", quality=82, method=5); os.path.exists(D + "spots.json") and os.replace(D + "spots.json", O + "spots.json")
print({f: os.path.getsize(O + f) // 1024 for f in os.listdir(O) if L in f}, (w, h))
