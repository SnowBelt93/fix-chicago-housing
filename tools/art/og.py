"""Link-preview images (1200x630) for each Shape Chicago page: the page's render on the right, its name and one line on the left.
python3 tools/art/og.py <renders dir, or shape/art for the newer ones> <Instrument Sans .woff dir> [only these keys, comma-separated] → shape/art/og-*.jpg"""
import sys, os
from PIL import Image, ImageDraw, ImageFont

R, FD = sys.argv[1], sys.argv[2]
OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "shape", "art")
font = lambda w, s: ImageFont.truetype(os.path.join(FD, f"instrument-sans-latin-{w}-normal.woff"), s)
INK, INK2, MUTE, FLAG, STAR = (26, 29, 33), (61, 67, 75), (90, 96, 105), (65, 182, 230), (228, 0, 43)
STARP = [(12, 1), (14.4, 7.84), (21.53, 6.5), (16.8, 12), (21.53, 17.5), (14.4, 16.16), (12, 23), (9.6, 16.16), (2.47, 17.5), (7.2, 12), (2.47, 6.5), (9.6, 7.84)]

PAGES = [
    ("home", "home/city-summer-day.webp", "How would you shape Chicago?", "The budget, the race for mayor, your address and what’s next at City Hall."),
    ("housing", "og_housing.png", "Fix Chicago Housing", "Rezone the real city, vote on real policies, and watch 15 years of building."),
    ("transit", "og_transit.png", "Expand Chicago Transit", "Switch on real proposals or draw your own line, and see riders, cost and cars off the road."),
    ("tracker", "og_tracker.png", "Chicago Permit Tracker", "Every new-home permit since 2006, updated daily from the city's own data."),
    ("progress", "progress.webp", "City data", "Housing, transit, streets and city money, from public records and updated daily."),
    ("budget", "budget.webp", "Balance the Chicago Budget", "Close the 2028 gap with real taxes, cuts and one-time money, and see who pays."),
    ("budget-2027", "progress/capital.webp", "Chicago’s 2027 budget", "Every tax and fee: today, in the Mayor’s plan and as passed. And what it means for 2028."),
    ("address", "wards.webp", "Your address", "Your alderperson, ballot, zoning, new buildings nearby, grants and ward news."),
    ("simulators", "stadium.webp", "Tools", "Simulators for housing, transit, the budget, pensions and the Bears stadium, plus short lessons."),
    ("pensions", "pensions.png", "Pay Down Chicago's Pensions", "See what it takes to fill the four city pension funds, and what each path costs."),
    ("bears", "bears/soldier.webp", "Where Should the Bears Play?", "Eight sites, five questions: trains, traffic, parking, hotels and neighbors. Then run game day."),
    ("lot", "lot.png", "Zoning and rules", "Look up any Chicago address: what its zoning allows, the rules on it and what sells nearby."),
    ("grants", "grants.webp", "Grants and assistance", "City, county, state and federal programs you might qualify for, and where to apply."),
    ("learn", "zoning.png", "Learn", "Short, hands-on explainers on how Chicago builds homes, runs transit and pays for it."),
    ("news", "news.png", "Chicago planning news", "Headlines on housing, transit and the budget from Chicago outlets, every few hours."),
    ("wards", "wards.png", "Your ward", "Your alderperson's votes, the rezonings and permits in your ward, and meetings coming up."),
    ("two-flats", "tf_empty.png", "What happened to Chicago’s two-flats?", "Thousands came down in ten years. We checked what stands on every lot now."),
    ("debates", "debate.webp", "When the candidates for mayor debate", "Dates, how to watch, and what each one said so far."),
    ("ballot", "ballot.webp", "What’s on your ballot?", "Type your Chicago address to see every race and question on Feb. 23, and what each job does."),
    ("mayor", "mayor.webp", "Who’s running for mayor of Chicago?", "All 14 candidates side by side: background, record, plans, backers and money. And where to vote."),
    ("stories", "stories/tf_before.webp", "Stories", "Questions we answered ourselves, from the city’s own records."),
    ("shops", "stories/shops_now.webp", "Why is the shop downstairs empty?", "We checked 350 new buildings. 78 have no business today."),
    ("approved", "progress/zoning.webp", "The City Council said yes. Then what?", "398 housing plans got a yes. 111 have nothing to show for it."),
    ("decisions", "progress/decisions.webp", "What’s next", "City Hall meetings, elections, debates and Springfield deadlines on one calendar."),
    ("plans", "plans.webp", "Community plans", "Housing, transit, budget and pension plans Chicagoans built and shared."),
]
ONLY = set(sys.argv[3].split(",")) if len(sys.argv) > 3 else None

def wrap(d, text, f, width):
    lines, cur = [], ""
    for w in text.split():
        t = (cur + " " + w).strip()
        if d.textlength(t, font=f) <= width: cur = t
        else: lines.append(cur); cur = w
    lines.append(cur); return lines

for key, art, title, sub in PAGES:
    if ONLY and key not in ONLY: continue
    W, H = 1200, 630
    im = Image.new("RGB", (W, H), (244, 246, 242))
    g = Image.new("RGB", (1, H));
    for y in range(H):
        t = y / H; g.putpixel((0, y), tuple(int(a + (b - a) * t) for a, b in zip((248, 250, 247), (229, 235, 228))))
    im.paste(g.resize((W, H)))
    d = ImageDraw.Draw(im)
    # the render, right side
    a = Image.open(os.path.join(R, art)).convert("RGBA")
    if key == "home":      # the living city, edge to edge, fading into the ground behind the words
        k = max(W / a.width, H / a.height); a = a.resize((int(a.width * k), int(a.height * k)), Image.LANCZOS)
        x0, y0 = (a.width - W) // 2, (a.height - H) // 2; a = a.crop((x0, y0, x0 + W, y0 + H))
        ramp = Image.new("L", (W, 1)); [ramp.putpixel((x, 0), int(255 * min(1, max(0, (x - 500) / 280)))) for x in range(W)]
        a.putalpha(ramp.resize((W, H))); im.paste(a, (0, 0), a)
    else:
        k = {"housing": 0.66, "transit": 0.6, "tracker": 0.6}.get(key) or min(660 / a.width, 470 / a.height)
        a = a.resize((int(a.width * k), int(a.height * k)), Image.LANCZOS)
        if key == "transit":   # its ground runs off both ends: trim the left and fade that edge into the background
            a = a.crop((int(a.width * 0.22), 0, a.width, a.height))
            ramp = Image.new("L", a.size, 255); px = ramp.load()
            for x in range(min(150, a.width)):
                v = int(255 * x / 150)
                for y in range(a.height): px[x, y] = v
            from PIL import ImageChops
            a.putalpha(ImageChops.multiply(a.getchannel("A"), ramp))
        old = key in ("housing", "transit", "tracker")
        im.paste(a, (W - a.width + 40, H - a.height - 20) if old else (W - a.width - 36, (H - a.height) // 2 + 30), a)
    # brand
    s = 1.6; ox, oy = 64, 50
    d.polygon([(ox + x * s, oy + y * s) for x, y in STARP], fill=STAR)
    d.text((ox + 48, oy + 2), "Shape Chicago", font=font(700, 30), fill=INK)
    # title and line
    tf = font(600, 62 if len(title) < 26 else 56)
    y = 150
    for ln in wrap(d, title, tf, 500):
        d.text((64, y), ln, font=tf, fill=INK); y += int(tf.size * 1.08)
    y += 18
    sf = font(400, 27)
    for ln in wrap(d, sub, sf, 440):
        d.text((64, y), ln, font=sf, fill=INK2); y += 38
    d.text((64, H - 56), "Not affiliated with the City of Chicago.", font=font(400, 20), fill=MUTE)
    out = os.path.join(OUT, f"og-{key}.jpg"); im.save(out, quality=88); print(out)
