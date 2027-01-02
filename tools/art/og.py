"""Link-preview images (1200x630) for each Shape Chicago page: the page's render on the right, its name and one line on the left.
python3 tools/art/og.py shape/art <Instrument Sans .woff dir> [only these keys, comma-separated] → shape/art/og-*.jpg"""
import sys, os
from PIL import Image, ImageDraw, ImageFont
from fontTools.ttLib import TTFont
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import riverstar

R, FD = sys.argv[1], sys.argv[2]
OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "shape", "art")
font = lambda w, s: ImageFont.truetype(os.path.join(FD, f"instrument-sans-latin-{w}-normal.woff"), s)
INK, INK2, MUTE, FLAG, STAR = (26, 29, 33), (61, 67, 75), (90, 96, 105), (65, 182, 230), (228, 0, 43)
_f = TTFont(os.path.join(OUT, "..", "fonts", "shape-serif.woff2")); _f.flavor = None; _f.save("/tmp/shape-serif.ttf")
serif = lambda s: ImageFont.truetype("/tmp/shape-serif.ttf", s)
def logo(px, fill=STAR):       # drawn four times too big, then shrunk, so the edges are clean
    m = Image.new("L", (px * 4, px * 4), 0); q = ImageDraw.Draw(m)
    for p in riverstar.pieces(9): q.polygon([(x * px * .04, (100 - y) * px * .04) for x, y in p.exterior.coords], fill=255)
    m = m.resize((px, px), Image.LANCZOS); c = Image.new("RGBA", (px, px), fill + (255,)); c.putalpha(m); return c

PAGES = [
    ("home", "home/city-summer-day.webp", "How would you shape Chicago?", "The budget, the race for mayor, your address and what’s next at City Hall."),
    ("housing", "housing.webp", "Fix Chicago Housing", "Rezone the real city, vote on real policies, and watch 15 years of building."),
    ("transit", "transit.webp", "Expand Chicago Transit", "Switch on real proposals or draw your own line, and see riders, cost and cars off the road."),
    ("tracker", "tracker.webp", "Chicago Permit Tracker", "Every new-home permit since 2006, updated daily from the city’s own data."),
    ("progress", "progress.webp", "City data", "Housing, transit, streets and city money, from public records and updated daily."),
    ("budget", "budget.webp", "Balance the Chicago Budget", "Close the 2028 gap with real taxes, cuts and one-time money, and see who pays."),
    ("budget-2027", "progress/capital.webp", "Chicago’s 2027 budget", "Every tax and fee: today, in the Mayor’s plan and as passed. And what it means for 2028."),
    ("address", "wards.webp", "Your address", "Your alderperson, ballot, zoning, new buildings nearby, grants and ward news."),
    ("simulators", "stadium.webp", "Tools", "Simulators for housing, transit, the budget, pensions and the Bears stadium, plus short lessons."),
    ("pensions", "pensions.webp", "Pay Down Chicago’s Pensions", "See what it takes to fill the four city pension funds, and what each path costs."),
    ("bears", "bears/soldier.webp", "Where Should the Bears Play?", "Eight sites, five questions: trains, traffic, parking, hotels and neighbors. Then run game day."),
    ("lot", "lot.webp", "Zoning and rules", "Look up any Chicago address: what its zoning allows, the rules on it and what sells nearby."),
    ("grants", "grants.webp", "Grants and assistance", "City, county, state and federal programs you might qualify for, and where to apply."),
    ("learn", "learn_head.webp", "Learn", "Short, hands-on explainers on how Chicago builds homes, runs transit and pays for it."),
    ("news", "news.webp", "Chicago planning news", "Headlines on housing, transit and the budget from Chicago outlets, every few hours."),
    ("wards", "wards.webp", "Your ward", "Your alderperson’s votes, the rezonings and permits in your ward, and meetings coming up."),
    ("two-flats", "stories/block-wilcox-now.webp", "What happened to Chicago’s two-flats?", "Thousands came down in ten years. We checked what stands on every lot now."),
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
    im = Image.new("RGB", (W, H), (233, 242, 247))
    g = Image.new("RGB", (1, H));
    for y in range(H):
        t = y / H; g.putpixel((0, y), tuple(int(a + (b - a) * t) for a, b in zip((205, 229, 241), (240, 247, 251))))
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
        a.putalpha(a.getchannel("A").point(lambda v: 0 if v < 26 else int((v - 26) * 255 / 229)))     # clears the faint haze around a cut-out
        if key in ("two-flats",): a = a.crop((a.width // 6, 0, a.width * 5 // 6, a.height))
        k = min(660 / a.width, 470 / a.height); a = a.resize((int(a.width * k), int(a.height * k)), Image.LANCZOS)
        if a.getchannel("A").getextrema()[0] > 250:       # a full picture, not a cut-out: round its corners
            r = Image.new("L", (a.width * 3, a.height * 3), 0); ImageDraw.Draw(r).rounded_rectangle((0, 0, a.width * 3 - 1, a.height * 3 - 1), 66, fill=255); a.putalpha(r.resize(a.size, Image.LANCZOS))
        im.paste(a, (W - a.width - 36, (H - a.height) // 2 + 30), a)
    # brand
    lg = logo(50); im.paste(lg, (60, 46), lg); d.text((122, 51), "Shape Chicago", font=serif(34), fill=INK)
    # title and line
    tf = serif(62 if len(title) < 26 else 55)
    y = 150
    for ln in wrap(d, title, tf, 500):
        d.text((64, y), ln, font=tf, fill=INK); y += int(tf.size * 1.08)
    y += 18
    sf = font(400, 27)
    for ln in wrap(d, sub, sf, 440):
        d.text((64, y), ln, font=sf, fill=INK2); y += 38
    d.text((64, H - 56), "Not affiliated with the City of Chicago.", font=font(400, 20), fill=MUTE)
    out = os.path.join(OUT, f"og-{key}.jpg"); im.save(out, quality=88); print(out)
