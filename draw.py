"""Draws entry.png: 40 stories of Friday 27 November 2026, ranked by importance, with a locator map.

Needs Pillow and Natural Earth's public-domain 1:110m countries file (ne_110m_admin_0_countries.geojson):
    python draw.py <path to ne_110m_admin_0_countries.geojson>
"""
import json
import math
import sys
from PIL import Image, ImageDraw, ImageFont

S = 2  # draw at 2x, then downsample for smooth edges
PAGE, CARD, INK, GREY = "#eef2f1", "#ffffff", "#0f1f1d", "#4b5c59"
TEAL, GOLD = "#0b4f4a", "#f2b134"
REGION = {  # name: colour
    "Europe": "#2457c5", "Middle East": "#d4570e", "Africa": "#13854e",
    "Asia": "#c0263a", "Americas": "#7a3fb8", "Oceania": "#0e8a8f",
}

img = Image.new("RGB", (1024 * S, 1024 * S), PAGE)
d = ImageDraw.Draw(img)
_fonts = {}


def font(face, size):
    key = (face, size)
    if key not in _fonts:
        _fonts[key] = ImageFont.truetype(face + ".ttf", max(1, round(size * S)))
    return _fonts[key]


def rect(x, y, w, h, fill, r=0): d.rounded_rectangle([x * S, y * S, (x + w) * S, (y + h) * S], r * S, fill=fill)
def oval(cx, cy, r, fill=None, outline=None, w=0): d.ellipse([(cx - r) * S, (cy - r) * S, (cx + r) * S, (cy + r) * S], fill=fill, outline=outline, width=round(w * S))


def text(x, y, s, size, fill=INK, face="arialbd", anchor="lm", fit=None):
    while fit and d.textlength(s, font=font(face, size)) > fit * S and size > 6:
        size -= 0.5
    d.text((x * S, y * S), s, font=font(face, size), fill=fill, anchor=anchor)
    return d.textlength(s, font=font(face, size)) / S


# ---- pictures: each is drawn in a 300 by 100 virtual box, scaled to fit the card's picture area ----
class Pic:
    def __init__(self, x, y, w, h, bg):
        rect(x, y, w, h, bg)
        self.s = h / 100
        self.ox, self.oy = x + (w - 300 * self.s) / 2, y

    def p(self, vx, vy): return ((self.ox + vx * self.s) * S, (self.oy + vy * self.s) * S)
    def rect(self, x, y, w, h, fill, r=0):
        a, b = self.p(x, y), self.p(x + w, y + h)
        d.rounded_rectangle([a, b], r * self.s * S, fill=fill)
    def oval(self, cx, cy, r, fill=None, outline=None, w=0):
        a, b = self.p(cx - r, cy - r), self.p(cx + r, cy + r)
        d.ellipse([a, b], fill=fill, outline=outline, width=round(w * self.s * S))
    def poly(self, pts, fill): d.polygon([self.p(*q) for q in pts], fill=fill)
    def line(self, pts, fill, w): d.line([self.p(*q) for q in pts], fill=fill, width=max(1, round(w * self.s * S)), joint="curve")
    def text(self, x, y, s, size, fill, anchor="lm"):
        d.text(self.p(x, y), s, font=font("arialbd", size * self.s), fill=fill, anchor=anchor)
    def star(self, cx, cy, r, fill):
        self.poly([(cx + (r if k % 2 == 0 else r * 0.42) * math.sin(k * math.pi / 5),
                    cy - (r if k % 2 == 0 else r * 0.42) * math.cos(k * math.pi / 5)) for k in range(10)], fill)


def china(v):
    for i, h in enumerate((30, 24, 27, 20, 23, 18, 44, 74)):
        v.rect(178 + i * 15, 92 - h, 10, h, GOLD if i >= 6 else "#d98b7c")
    v.line([(176, 72), (250, 74), (284, 22)], "#ffffff", 5)
    v.poly([(296, 4), (270, 10), (290, 30)], "#ffffff")
    v.text(44, 52, "+4.2%", 40, "#ffffff")


def drones(v):
    for i, h in enumerate((30, 50, 26, 58, 36, 22, 46, 34, 54, 28)):
        v.rect(i * 30, 100 - h, 25, h, "#060c18")
        v.rect(6 + i * 30, 106 - h, 5, 5, GOLD if i % 3 == 0 else "#26344f")
    for dx, dy in ((222, 32), (256, 58), (284, 20)):
        v.poly([(dx - 22, dy + 9), (dx + 20, dy - 10), (dx + 4, dy + 14)], "#d5dbe5")
    v.star(120, 74, 22, "#f97316")
    v.star(120, 74, 11, "#fde68a")
    v.text(44, 26, "155 drones", 26, "#ffffff")


def reichstag(v):
    for i, c in enumerate(("#111111", "#d00000", "#ffce00")):
        v.rect(128, 6 + i * 6, 44, 6, c)
    v.poly([(70, 46), (150, 26), (230, 46)], "#7c8a99")
    v.rect(70, 46, 160, 7, "#7c8a99")
    for i in range(7):
        v.rect(80 + i * 21, 53, 9, 38, "#9aa7b5")
    v.rect(60, 91, 180, 9, "#7c8a99")
    v.text(250, 70, "€", 40, "#2457c5", "mm")


def offline(v):
    v.rect(100, 8, 100, 64, "#cbd5e1", 5)
    v.rect(106, 14, 88, 52, "#0f172a")
    v.rect(140, 72, 20, 10, "#94a3b8")
    v.rect(126, 82, 48, 6, "#94a3b8")
    v.oval(150, 34, 10, outline=GOLD, w=4)
    v.rect(135, 36, 30, 22, GOLD, 3)
    v.text(40, 50, "DWP", 19, "#ffffff")


def clinic(v):
    v.poly([(105, 100), (105, 14), (175, 14), (184, 40), (198, 34), (198, 100)], "#ffffff")
    v.rect(140, 26, 16, 50, "#d92d20")
    v.rect(123, 43, 50, 16, "#d92d20")
    for cx, cy, r in ((192, 26, 15), (210, 14, 12), (224, 8, 7)):
        v.oval(cx, cy, r, "#6b6f76")
    for rx in (40, 66, 212, 238):
        v.poly([(rx, 100), (rx + 12, 80), (rx + 26, 100)], "#9c8660")


def cloud(v):
    for cx, cy, r in ((120, 56, 26), (152, 42, 32), (186, 56, 24)):
        v.oval(cx, cy, r, "#cfe1ff")
    v.rect(96, 56, 112, 26, "#cfe1ff")
    v.oval(152, 52, 9, outline="#c0263a", w=4)
    v.rect(140, 54, 24, 20, "#c0263a", 3)
    v.text(222, 26, "USAF", 18, "#ffffff")


def scales(v):
    v.line([(150, 12), (150, 88)], "#5b4a2e", 6)
    v.rect(120, 86, 60, 8, "#5b4a2e", 3)
    v.line([(90, 26), (210, 26)], "#5b4a2e", 5)
    for cx in (90, 210):
        v.line([(cx, 26), (cx - 18, 58)], "#5b4a2e", 2)
        v.line([(cx, 26), (cx + 18, 58)], "#5b4a2e", 2)
        v.poly([(cx - 24, 58), (cx + 24, 58), (cx + 14, 68), (cx - 14, 68)], "#c99a3b")


def submarine(v):
    v.rect(0, 58, 300, 42, "#1d5f7a")
    v.rect(60, 46, 190, 30, "#1b222c", 15)
    v.rect(136, 22, 42, 28, "#1b222c", 5)
    v.line([(157, 22), (157, 8)], "#1b222c", 4)
    v.poly([(66, 60), (42, 42), (42, 80)], "#1b222c")


def rally(v):
    for i, h in enumerate((24, 34, 30, 52, 70)):
        v.rect(70 + i * 34, 100 - h, 22, h, "#9bd8b4")
    v.line([(60, 74), (120, 54), (160, 62), (232, 20)], "#067647", 7)
    v.poly([(252, 6), (220, 10), (238, 36)], "#067647")


def gavel(v):
    v.line([(150, 36), (226, 72)], "#7c4a21", 11)
    v.line([(128, 60), (164, 12)], "#4e2c12", 26)
    v.rect(96, 80, 100, 13, "#4e2c12", 4)


def vaccine(v):
    v.rect(92, 36, 100, 28, "#ffffff", 4)
    v.rect(126, 40, 62, 20, "#10a368")
    for t in range(104, 190, 18):
        v.line([(t, 36), (t, 47)], INK, 3)
    v.line([(192, 50), (240, 50)], INK, 4)
    v.line([(92, 50), (68, 50)], INK, 7)
    v.line([(68, 32), (68, 68)], INK, 7)


def ballot(v):
    v.poly([(126, 6), (176, 6), (182, 46), (120, 46)], "#ffffff")
    v.line([(134, 20), (168, 20)], "#9aa7b5", 3)
    v.line([(134, 30), (160, 30)], "#9aa7b5", 3)
    v.rect(96, 40, 110, 58, "#1c3f8f", 4)
    v.rect(112, 40, 78, 6, "#0b1f4d")
    v.text(151, 72, "27 DEC", 18, "#ffffff", "mm")


def barrier(v):
    v.rect(0, 80, 300, 20, "#9aa7b5")
    v.rect(70, 34, 14, 66, "#4b5563")
    for i in range(6):
        v.rect(84 + i * 26, 38, 26, 12, "#d92d20" if i % 2 == 0 else "#ffffff")
    v.text(250, 60, "1 DEC", 20, "#0f1f1d", "mm")


def jets(v):
    for r in (30, 50, 70):
        v.line([(40 + r * math.cos(a / 10), 100 - r * math.sin(a / 10)) for a in range(0, 16)], "#9db4d6", 2)
    v.poly([(130, 50), (230, 40), (240, 46), (150, 58)], "#3b4a63")
    v.poly([(180, 44), (164, 20), (176, 20), (204, 42)], "#3b4a63")
    v.poly([(186, 52), (168, 74), (180, 74), (208, 52)], "#3b4a63")
    v.poly([(256, 70), (282, 62), (272, 76)], "#c0263a")


def seats(v):
    for row, r in enumerate((30, 44, 58, 72)):
        n = 9 + row * 3
        for i in range(n):
            share = i / (n - 1)
            a = math.pi * share
            c = "#1d4ed8" if share > 0.55 else "#dc2626" if share < 0.4 else GOLD
            v.oval(150 - r * math.cos(a), 94 - r * math.sin(a), 4.2, c)


def court(v):
    v.rect(118, 6, 64, 18, "#d80621")
    v.rect(140, 6, 20, 18, "#ffffff")
    v.poly([(80, 46), (150, 28), (220, 46)], "#8a8f99")
    for i in range(6):
        v.rect(90 + i * 22, 50, 10, 40, "#a8aeb8")
    v.rect(74, 90, 152, 10, "#8a8f99")


# ---- the 40 stories, most important first ----
# number, region, place tag, headline lines, detail, picture, picture background, map point (lon, lat)
CARDS = [
    ("Asia", "CHINA · MARKETS", ["China stocks post", "best day in two years"], "CSI 300 +4.2% as cabinet backs state funds", china, "#8f1d1d", (121.5, 31.2)),
    ("Europe", "UKRAINE · WAR", ["Russian drone barrage", "kills at least 4"], "155 drones; rail and power hit in 9 regions", drones, "#14233f", (30.5, 50.4)),
    ("Europe", "GERMANY · BUDGET", ["Parliament passes", "record €556bn budget"], "Vote 317–260; €210bn of new borrowing", reichstag, "#dbe7f3", (13.4, 52.5)),
    ("Europe", "BRITAIN · CYBER", ["Cyber incident shuts", "benefit websites"], "DWP says benefit payments still go out", offline, "#1f2937", (-0.1, 51.5)),
    ("Middle East", "GAZA", ["Israeli strike kills", "2 MSF staff"], "Israel says both were Hamas", clinic, "#e8d8bb", (34.4, 31.5)),
    ("Americas", "UNITED STATES", ["Hackers breach Air", "Force cloud platform"], "Cloud One platform compromised", cloud, "#1f3a68", (-77.0, 38.9)),
    ("Americas", "UNITED STATES", ["OpenAI countersues", "Apple"], "Claim over trade secrets", scales, "#efe6d2", (-122.4, 37.8)),
    ("Europe", "RUSSIA", ["Putin unveils new", "nuclear submarine"], "Five more promised by 2030", submarine, "#bfe0ea", (37.6, 55.8)),
    ("Americas", "WALL STREET", ["Stocks rally as AI", "shares rebound"], "Nasdaq +2.3%, S&P 500 +1.6%", rally, "#e3f4ea", (-74.0, 40.7)),
    ("Africa", "KENYA · COURT", ["Starvation-cult", "leader convicted"], "Manslaughter over 100+ deaths", gavel, "#e6d3c0", (39.7, -4.0)),
    ("Africa", "UGANDA · HEALTH", ["Africa’s first mRNA", "Ebola vaccine trial"], "224 volunteers to take part", vaccine, "#d3f5e3", (32.5, 0.1)),
    ("Europe", "SERBIA", ["Students name a", "presidential pick"], "Chemist Radomir Saičić", ballot, "#dfe6f5", (20.5, 44.8)),
    ("Europe", "ESTONIA", ["Russia road border", "crossings to close"], "All five shut from 1 December", barrier, "#e5e9ee", (24.7, 59.4)),
    ("Europe", "LATVIA", ["Drone breaches", "Latvian airspace"], "NATO jets scrambled", jets, "#e4ecf7", (24.1, 56.9)),
    ("Oceania", "NEW ZEALAND", ["Final count leaves", "no majority"], "Newcomer party holds balance", seats, "#e9e7f6", (174.8, -41.3)),
    ("Americas", "CANADA · COURT", ["Top court upholds", "most of Bill 21"], "Only the ban on legislators struck", court, "#e8edf2", (-75.7, 45.4)),
]
BRIEFS = [
    ("Middle East", "YEMEN", "Houthis say strike killed 11, incl. children", (44.2, 15.4)),
    ("Middle East", "LEBANON", "Proposes extending UN force UNIFIL", (35.5, 33.9)),
    ("Americas", "COSTA RICA", "Bars UN rapporteur Albanese", (-84.1, 9.9)),
    ("Americas", "US", "Trump would welcome Putin at Florida G20", (-80.2, 25.8)),
    ("Europe", "SPAIN", "Canaries migrant boat death toll hits 14", (-15.5, 28.1)),
    ("Americas", "PUERTO RICO", "Protests as living standards fall", (-66.1, 18.4)),
    ("Europe", "GERMANY", "SAP weighs 10,000+ job cuts", (8.6, 49.3)),
    ("Europe", "FRANCE", "Inflation 2.9%; S&P outlook cut", (2.35, 48.85)),
    ("Asia", "CHINA", "Floating-bridge tests for Taiwan landings", (119.3, 26.1)),
    ("Europe", "BELGIUM", "Orders Google to halt data-centre work", (4.35, 50.85)),
    ("Europe", "AUSTRIA", "Joins push for European TikTok owner", (16.4, 48.2)),
    ("Middle East", "IRAN", "Jailed twin faces execution, family says", (51.4, 35.7)),
    ("Asia", "ARMENIA", "Civil peace talks with Azerbaijan", (44.5, 40.2)),
    ("Asia", "KAZAKHSTAN", "Key Uzbek border crossing reopens", (69.2, 41.3)),
    ("Asia", "PHILIPPINES", "VP Duterte won’t quit during trial", (121.0, 14.6)),
    ("Asia", "S. KOREA", "Returns six North Korean fishermen", (127.0, 37.6)),
    ("Asia", "HONG KONG", "Ferry collision injures dozens", (114.2, 22.3)),
    ("Asia", "CHINA", "Industrial profits up 20.1% in October", (116.4, 39.9)),
    ("Americas", "US", "Trade gap widens on record AI imports", (-77.0, 38.9)),
    ("Oceania", "AUSTRALIA", "Sanctions 2 over Iran-backed arson", (149.1, -35.3)),
    ("Americas", "CANADA", "C$6.5bn package for forestry", (-75.7, 45.4)),
    ("Europe", "IRELAND", "Troops home as Lebanon mission ends", (-6.3, 53.3)),
    ("Asia", "JAPAN", "Malinin’s 114.81 is a skating record", (139.7, 35.7)),
    ("Europe", "SPAIN", "Márquez says he will quit MotoGP", (-0.4, 39.5)),
]
COUNTRIES = {  # Natural Earth ADM0_A3 code: region of the story there
    "CHN": "Asia", "UKR": "Europe", "DEU": "Europe", "GBR": "Europe", "PSX": "Middle East", "USA": "Americas",
    "RUS": "Europe", "KEN": "Africa", "UGA": "Africa", "SRB": "Europe", "EST": "Europe", "LVA": "Europe",
    "NZL": "Oceania", "CAN": "Americas", "YEM": "Middle East", "LBN": "Middle East", "CRI": "Americas",
    "ESP": "Europe", "PRI": "Americas", "FRA": "Europe", "BEL": "Europe", "AUT": "Europe", "IRN": "Middle East",
    "ARM": "Asia", "KAZ": "Asia", "PHL": "Asia", "KOR": "Asia", "JPN": "Asia", "AUS": "Oceania", "IRL": "Europe",
}
assert len(CARDS) + len(BRIEFS) == 40


def badge(x, y, n, region, r=11):
    oval(x, y, r, REGION[region], "#ffffff", 1.5)
    text(x, y + 0.5, str(n), r * 1.05, "#ffffff", anchor="mm")


def card(x, y, w, art_h, n, story, head, small):
    region, tag, heads, detail, art, bg, _ = story
    h = art_h + (124 - 52 if small else 186 - 84)
    rect(x, y, w, h, CARD)
    art(Pic(x, y, w, art_h, bg))
    badge(x + (13 if small else 16), y + (13 if small else 16), n, region, 10 if small else 13)
    ty = y + art_h
    text(x + 8, ty + 11, tag, 11 if small else 13, REGION[region], fit=w - 14)
    for i, s in enumerate(heads):
        text(x + 8, ty + (28 if small else 29) + i * (head + 3), s, head, INK, "georgiab", fit=w - 14)
    if small:
        text(x + 8, h + y - 10, detail, 11, GREY, "arial", fit=w - 14)
    else:
        text(x + 8, h + y - 29, detail, 13, INK, "arial", fit=w - 14)
        text(x + 8, h + y - 12, "Source: " + CREDITS[n], 11.5, GREY, "ariali", fit=w - 14)


CREDITS = {1: "Reuters · Global Times", 2: "Euronews · Ukrainian government",
           3: "Euronews · Bundestag vote", 4: "Euronews · DWP statement"}


# Masthead
rect(0, 0, 1024, 104, TEAL)
text(512, 15, "40 STORIES · 6 REGIONS · ALL FROM FRIDAY 27 NOVEMBER 2026 · NUMBERED 1 (MOST IMPORTANT) TO 40", 13.5, GOLD, anchor="mm", fit=1000)
text(512, 50, "FRIDAY 27 NOVEMBER 2026", 50, "#ffffff", "georgiab", "mm", 990)
text(512, 88, "China’s stocks have their best day in two years · Russia fires 155 drones at Ukraine · Germany passes a record budget",
     15.5, "#d6ece8", "georgiai", "mm", 1000)

# 1-4: lead stories
for i in range(4):
    card(10 + i * 253, 110, 245, 84, i + 1, CARDS[i], 19, False)
# 5-16: two rows of six
for i in range(4, 16):
    j = i - 4
    card(10 + (j % 6) * 169, 302 + (j // 6) * 130, 161, 52, i + 1, CARDS[i], 15.5, True)

# 17-40: briefs in three columns
LY = 564
rect(10, LY, 1004, 176, CARD)
rect(10, LY, 1004, 24, TEAL)
text(20, LY + 12, "17–40 · MORE NEWS FROM FRIDAY 27 NOVEMBER 2026", 14, GOLD)
for k, (region, place, what, _) in enumerate(BRIEFS):
    col, row = k // 8, k % 8
    x, y = 22 + col * 334, LY + 38 + row * 18.5
    badge(x, y, k + 17, region, 8.5)
    pw = text(x + 13, y, place, 12.5, REGION[region])
    text(x + 18 + pw, y, what, 12.5, INK, "arial", fit=334 - 36 - pw)

# Map of where each story happened
MX, MY, MW, MH = 10, 746, 680, 244
LON0, LON1, LAT0, LAT1 = -128.0, 180.0, -46.0, 64.0
k = min(MW / (LON1 - LON0), MH / (LAT1 - LAT0))


def proj(lon, lat): return MX + (lon - LON0) * k, MY + (LAT1 - lat) * k


rect(MX, MY, MW, MH, "#d9e8ee")
layer = Image.new("RGBA", (MW * S, MH * S), (0, 0, 0, 0))
ld = ImageDraw.Draw(layer)
with open(sys.argv[1], encoding="utf-8") as f:
    world = json.load(f)
for feat in world["features"]:
    code = feat["properties"]["ADM0_A3"]
    fill = REGION[COUNTRIES[code]] + "70" if code in COUNTRIES else "#c3cdcb"
    geom = feat["geometry"]
    polys = geom["coordinates"] if geom["type"] == "MultiPolygon" else [geom["coordinates"]]
    for poly in polys:
        ring = [((proj(lon, lat)[0] - MX) * S, (proj(lon, lat)[1] - MY) * S) for lon, lat in poly[0]]
        if len(ring) > 2:
            ld.polygon(ring, fill=fill, outline="#ffffff")
img.paste(layer, (MX * S, MY * S), layer)

# Numbered pins, pushed apart where they crowd, each tied to its place by a thin line.
pins = []
for n, (region, *_rest, point) in enumerate(CARDS + [(b[0], b[3]) for b in BRIEFS], 1):
    ax, ay = proj(*point)
    pins.append([ax, ay, ax, ay, n, region])
R = 7.5
for _ in range(400):
    for i in range(len(pins)):
        for j in range(i + 1, len(pins)):
            a, b = pins[i], pins[j]
            dx, dy = b[0] - a[0], b[1] - a[1]
            dist = math.hypot(dx, dy)
            if dist < 2 * R + 1:
                if dist < 1e-6:
                    dx, dy, dist = math.cos(i + j), math.sin(i + j), 1.0
                push = (2 * R + 1 - dist) / 2
                a[0] -= dx / dist * push; a[1] -= dy / dist * push
                b[0] += dx / dist * push; b[1] += dy / dist * push
    for p in pins:
        p[0] += (p[2] - p[0]) * 0.03
        p[1] += (p[3] - p[1]) * 0.03
        p[0] = min(max(p[0], MX + R + 1), MX + MW - R - 1)
        p[1] = min(max(p[1], MY + R + 1), MY + MH - R - 1)
for x, y, ax, ay, n, region in pins:
    if math.hypot(x - ax, y - ay) > 3:
        d.line([(ax * S, ay * S), (x * S, y * S)], fill="#33413f", width=S)
        oval(ax, ay, 1.8, "#33413f")
for x, y, ax, ay, n, region in pins:
    badge(x, y, n, region, R)

# Key beside the map
KX = MX + MW + 8
rect(KX, MY, 1014 - KX, MH, CARD)
text(KX + 12, MY + 16, "WHERE IT HAPPENED", 14, TEAL)
counts = {}
for story in CARDS:
    counts[story[0]] = counts.get(story[0], 0) + 1
for b in BRIEFS:
    counts[b[0]] = counts.get(b[0], 0) + 1
for i, (name, colour) in enumerate(REGION.items()):
    x, y = KX + 20 + (i // 3) * 156, MY + 38 + (i % 3) * 19
    oval(x, y, 6.5, colour)
    text(x + 12, y, name, 13, INK)
    text(x + 136, y, str(counts.get(name, 0)), 13, GREY, anchor="rm")
d.line([((KX + 12) * S, (MY + 100) * S), ((1002) * S, (MY + 100) * S)], fill="#d0d8d6", width=S)
text(KX + 12, MY + 116, "THE DAY’S KEY FIGURES", 14, TEAL)
FIGURES = [("+4.2%", "China’s CSI 300 index in one day (1)"), ("155", "drones Russia fired at Ukraine (2)"),
           ("€556bn", "Germany’s 2027 budget (3)"), ("+2.3%", "Nasdaq in a half-day session (9)")]
for i, (big, label) in enumerate(FIGURES):
    y = MY + 140 + i * 21
    text(KX + 12, y, big, 17, REGION["Asia"] if i == 0 else INK, "georgiab")
    text(KX + 92, y, label, 12, GREY, "arial", fit=1002 - KX - 92)
text(KX + 12, MY + 230, "Pins show story numbers; shaded countries are in the news.", 10, GREY, "arial", fit=1002 - KX - 12)

# What was left out, and why
rect(10, 994, 1004, 24, "#fbe9e4")
text(20, 1006, "NOT INCLUDED", 12, REGION["Asia"])
text(118, 1006, "Earlier-day news: EU budget summit, Niger attack, North Korea arms-halt claim (Thu 26)  ·  Next-day news: Taiwan and Victoria votes (Sat 28)",
     12, INK, "arial", fit=886)

img.resize((1024, 1024), Image.LANCZOS).save("entry.png", optimize=True)
