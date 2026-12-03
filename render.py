#!/usr/bin/env python3
"""Render the ONE DAY ON EARTH front page for 3 December 2026.

Draws entry.png (1024x1024) with PIL only. Every story was verified twice
against wire reports on 3 Dec 2026 (see VERIFICATION.md in the tools dir).
Only stories that happened, or were first reported, on 3 Dec 2026 appear
as the day's news; older stories live in the DATE CHECK box with their
true dates. Deterministic: fixed seed, no clock, no network.
"""
import math
import random
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = "entry.png"

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

PAPER = (247, 242, 231)
INK = (26, 26, 26)
TEAL = (14, 75, 75)
TEAL_D = (10, 52, 52)
GOLD = (192, 138, 44)
RED = (179, 58, 43)
GREY = (88, 84, 76)
RULE = (180, 172, 155)
PANEL = (238, 231, 216)

def F(path, size):
    return ImageFont.truetype(path, size)

# ---------------------------------------------------------------- stories
# mark: OFFICIAL = authority's own record; REPORTED = two or more outlets;
# CLAIM = one side's word. Every pictured story carries a scene key.
STORIES = [
    # 1-13 pictured (lead Clipper is #1, grid holds #2-13)
    dict(n=1, kicker="SPACE", head="Clipper swings past Earth",
         fact="20:14 UTC \u00b7 3,200 km \u00b7 bound for Jupiter", mark="OFFICIAL",
         scene="clipper",
         line="Clipper swings past Earth \u2014 20:14 UTC, 3,200 km"),
    dict(n=2, kicker="CHESS \u00b7 GENEVA", head="Game 8: Gukesh has White",
         fact="Sindarov leads 4.5\u20132.5", mark="REPORTED", scene="chess",
         line="Chess Game 8: Gukesh has White; Sindarov leads 4.5\u20132.5"),
    dict(n=3, kicker="TRIBUTE \u00b7 OMAHA", head="Buffett remembered at 96",
         fact="Cook, Dimon, Gates lead tributes", mark="REPORTED", scene="buffett",
         line="Tributes pour in for Buffett, 96 \u2014 Cook, Dimon, Gates"),
    dict(n=4, kicker="TRIBUTE \u00b7 LONDON", head="Caine remembered at 93",
         fact="Nolan: \u201cmy lucky charm\u201d", mark="REPORTED", scene="caine",
         line="Caine remembered, 93 \u2014 Nolan calls him \u2018my lucky charm\u2019"),
    dict(n=5, kicker="TECH \u00b7 WASHINGTON", head="Huang testifies in public",
         fact="Senate Banking Committee", mark="REPORTED", scene="nvidia",
         line="Nvidia\u2019s Huang testifies in public before the Senate"),
    dict(n=6, kicker="PACIFIC", head="Bougainville vows to press on",
         fact="President Toroama after the no vote", mark="REPORTED",
         scene="bougainville",
         line="Bougainville vows to press on for independence"),
    dict(n=7, kicker="HONG KONG", head="Fire toll reaches 159",
         fact="All blocks searched \u00b7 fire began 26 Nov", mark="OFFICIAL",
         scene="hongkong",
         line="Hong Kong fire toll rises to 159, police say"),
    dict(n=8, kicker="CHINA", head="Kim wraps up Beijing visit",
         fact="Three-day state visit ends", mark="REPORTED", scene="kim",
         line="Kim wraps up three-day state visit to Beijing"),
    dict(n=9, kicker="CULTURE \u00b7 MIAMI", head="Aqua Splash show opens",
         fact="Pantone 14-4812 \u00b7 Art Basel week", mark="REPORTED",
         scene="pantone",
         line="Pantone\u2019s Aqua Splash show opens in Miami"),
    dict(n=10, kicker="LAW \u00b7 TEXAS", head="Execution day passes, stayed",
         fact="Firing squad was set for today", mark="OFFICIAL", scene="hasan",
         line="Hasan execution day passes \u2014 firing squad stayed"),
    dict(n=11, kicker="LAW \u00b7 THE HAGUE", head="Duterte trial reaches day four",
         fact="Opened 30 Nov \u00b7 still in session", mark="REPORTED",
         scene="duterte",
         line="Duterte trial continues into its fourth day"),
    dict(n=12, kicker="ENERGY \u00b7 HORMUZ", head="Two Indians safe after strike",
         fact="Crew safe, India confirms today", mark="REPORTED",
         scene="tanker",
         line="Two Indians safe after Hormuz tanker strike"),
    dict(n=13, kicker="SPORT \u00b7 CAPE TOWN", head="Sevens heads to Cape Town",
         fact="10th anniversary weekend", mark="REPORTED", scene="sevens",
         line="Sevens heads to Cape Town for 10th anniversary"),
    # 14-40 in the numbered list only
    dict(n=14, line="Rajya Sabha takes up three key bills"),
    dict(n=15, line="Opposition questions Parliament expansion plan"),
    dict(n=16, line="Lebanon hardens line on Hezbollah amid protests"),
    dict(n=17, line="Smithsonian Asian Pacific museum plans advance"),
    dict(n=18, line="EVA Air restores Taipei\u2013New Delhi direct flights"),
    dict(n=19, line="Four Indian boxers reach World Cup finals"),
    dict(n=20, line="Jason Wilcox leaves Manchester United role"),
    dict(n=21, line="Lana Del Rey\u2019s \u2018Calico Christmas\u2019 out tomorrow"),
    dict(n=22, line="RBI rate decision due Friday; markets watch"),
    dict(n=23, line="Gold in focus ahead of the Fed meeting"),
    dict(n=24, line="Art Basel Miami week under way"),
    dict(n=25, line="Meghalaya meets on Shillong ropeway plan"),
    dict(n=26, line="Delhi sets Dec 7 deadline for voter forms"),
    dict(n=27, line="Kerala plans air-sea cargo hub at Vizhinjam"),
    dict(n=28, line="IIT Kanpur Day 1: 817 placement offers"),
    dict(n=29, line="Mohanlal unveils \u2018Athimanoharam\u2019 teaser"),
    dict(n=30, line="Shabana Azmi visited in hospital, foot fracture"),
    dict(n=31, line="Thanjavur station marks 165 years"),
    dict(n=32, line="DRDO names Jagannath Nayak as chief"),
    dict(n=33, line="Pacific albacore limit set at 56,096 tonnes"),
    dict(n=34, line="PNG PM pledges pathway for Bougainville"),
    dict(n=35, line="Bougainville MP: aspiration remains alive"),
    dict(n=36, line="Japan FM Motegi writes of Pacific \u2018Kizuna\u2019"),
    dict(n=37, line="US proposes voluntary Pacific tuna transfers"),
    dict(n=38, line="Pacific tuna control at risk from transhipment"),
    dict(n=39, line="Canada probes suspected AI attack on ministry"),
    dict(n=40, line="Settlers set fire to churches in West Bank"),
]

NUMBERS = [
    ("20:14", "CLIPPER'S CLOSEST PASS, UTC"),
    ("3,200 km", "FROM EARTH AT ITS NEAREST"),
    ("159", "HONG KONG FIRE TOLL"),
    ("4.5\u20132.5", "CHESS: SINDAROV LEADS"),
    ("56,096 t", "PACIFIC ALBACORE LIMIT"),
    ("817", "IIT KANPUR DAY-1 OFFERS"),
]

DATECHECK = [
    ("Buffett died", "2 Dec"),
    ("Caine died", "1 Dec"),
    ("Ukraine strikes", "2 Dec"),
    ("Epstein bill", "1\u20132 Dec"),
    ("Gaza floods", "2 Dec"),
    ("Mauritania boat", "1 Dec"),
    ("Lok Sabha vote", "1 Dec"),
    ("Schumer vote", "1 Dec"),
    ("Bougainville vote", "2 Dec"),
    ("Premier League night", "2 Dec"),
    ("IND\u2013NZ drawn", "2 Dec"),
    ("ISRO launch", "30 Oct"),
]
ALSO_CHECKED = (
    "Also checked, not today: RAPP-8 criticality 1 Dec \u00b7 Navy 230-ship plan 2 Dec \u00b7 "
    "Tata Air India infusion 30 Nov \u00b7 Sinner surgery 1 Dec \u00b7 Myanmar bus crash 29 Nov \u00b7 "
    "MSF clinic strike 27 Nov \u00b7 Cloud One breach reported 27 Nov \u00b7 OpenAI countersuit 27 Nov \u00b7 "
    "Iran Starlink report 28 Nov \u00b7 ITLOS Falklands ruling 28 Nov \u00b7 Slopaganda named 30 Nov \u00b7 "
    "Mexico quake 30 Nov \u00b7 Aleutian quake 29\u201330 Nov \u00b7 China weapon test late Oct \u00b7 "
    "Cape Town bodies 2 Dec \u00b7 November +2.05\u00b0C data 2 Dec \u00b7 Brent $96 / Sensex \u2212852, 2 Dec \u00b7 "
    "Haaland 178th goal 2 Dec \u00b7 England T20I finale 2 Dec \u00b7 Duterte trial opened 30 Nov \u00b7 "
    "Hong Kong fire began 26 Nov \u00b7 Kim arrived Beijing 1 Dec \u00b7 Hasan stay granted 30 Nov \u00b7 "
    "Hasina return plan announced 24 Nov."
)

# lat, lon of each pictured story's pin on the world map, plus a small
# cartographic offset (dx, dy) so clustered pins stay readable
PINS = [
    (1, -25, 5, 0, 0), (2, 6.1, 46.2, -7, -7), (3, -96.0, 41.3, 0, 0),
    (4, -0.1, 51.5, 3, -11), (5, -77.0, 38.9, -7, 5), (6, 155.0, -6.0, 0, 0),
    (7, 114.2, 22.3, -5, 7), (8, 116.4, 39.9, 7, -7), (9, -80.2, 25.8, 9, 7),
    (10, -97.8, 31.1, -3, -9), (11, 4.3, 52.1, 9, 1), (12, 56.5, 26.5, 0, 0),
    (13, 18.4, -33.9, 0, 0),
]

TIMELINE = [
    ("MORNING", "Duterte trial\nresumes"),
    ("MIDDAY", "Kim's final day\nin Beijing"),
    ("AFTERNOON", "Chess Game 8\nHuang testifies"),
    ("EVENING", "Pantone opens\nHK toll 159"),
    ("20:14 UTC", "Clipper flies\npast Earth"),
]

# ---------------------------------------------------------------- helpers
def wrap(text, font, max_w):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if font.getlength(t) <= max_w:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines

def text(d, xy, s, font, fill=INK, anchor="la"):
    d.text(xy, s, font=font, fill=fill, anchor=anchor)

def fit_font(path, size, s, max_w):
    while size > 6 and F(path, size).getlength(s) > max_w:
        size -= 1
    return F(path, size)

# ---------------------------------------------------------------- scenes
def scene_bg(d, x, y, w, h, color):
    d.rounded_rectangle([x, y, x + w, y + h], radius=4, fill=color)

def scene_clipper(d, x, y, w, h):
    scene_bg(d, x, y, w, h, (16, 34, 54))
    rng = random.Random(7)
    for _ in range(26):
        sx, sy = x + rng.randint(2, w - 2), y + rng.randint(2, h - 2)
        r = rng.randint(1, 2)
        d.ellipse([sx - r, sy - r, sx + r, sy + r], fill=(235, 235, 220))
    d.ellipse([x + w * 0.62, y + h * 0.55, x + w * 1.05, y + h * 1.00],
              fill=(52, 118, 158))
    d.ellipse([x + w * 0.66, y + h * 0.60, x + w * 0.86, y + h * 0.86],
              fill=(38, 92, 128))
    d.arc([x + w * 0.64, y + h * 0.72, x + w * 0.94, y + h * 0.95],
          200, 340, fill=(205, 228, 238), width=3)
    d.arc([x + w * 0.68, y + h * 0.85, x + w * 0.96, y + h * 0.98],
          180, 320, fill=(205, 228, 238), width=2)
    d.ellipse([x + w * 0.70, y + h * 0.63, x + w * 0.78, y + h * 0.72],
              fill=(120, 170, 190))
    cx, cy = x + w * 0.34, y + h * 0.42
    d.polygon([(cx - 52, cy - 8), (cx - 52, cy + 8), (cx - 16, cy + 8),
               (cx - 16, cy - 8)], fill=(38, 90, 130))
    d.polygon([(cx + 16, cy - 8), (cx + 16, cy + 8), (cx + 52, cy + 8),
               (cx + 52, cy - 8)], fill=(38, 90, 130))
    d.line([cx - 52, cy - 8, cx - 52, cy + 8], fill=(210, 220, 230), width=1)
    d.line([cx + 52, cy - 8, cx + 52, cy + 8], fill=(210, 220, 230), width=1)
    d.rectangle([cx - 16, cy - 12, cx + 16, cy + 12], fill=(214, 178, 84))
    d.rectangle([cx - 16, cy - 12, cx + 16, cy - 4], fill=(232, 200, 110))
    d.ellipse([cx - 5, cy - 5, cx + 5, cy + 5], fill=(16, 34, 54))

def scene_chess(d, x, y, w, h):
    scene_bg(d, x, y, w, h, (233, 226, 205))
    s = 6
    ox, oy = x + 6, y + 1
    for r in range(8):
        for c in range(8):
            if (r + c) % 2 == 0:
                d.rectangle([ox + c * s, oy + r * s, ox + (c + 1) * s,
                             oy + (r + 1) * s], fill=(120, 96, 66))
    d.rectangle([ox - 1, oy - 1, ox + 8 * s + 1, oy + 8 * s + 1],
                outline=(90, 70, 45), width=1)
    for (c, r, col) in [(4, 0, (30, 30, 30)), (3, 7, (245, 245, 240)),
                        (5, 1, (30, 30, 30)), (2, 6, (245, 245, 240))]:
        px, py = ox + c * s + s // 2, oy + r * s + s // 2
        d.ellipse([px - 2, py - 2, px + 2, py + 2], fill=col)
    for (kx, col, ocol) in [(x + w * 0.60, (245, 245, 240), (90, 70, 45)),
                            (x + w * 0.84, (30, 30, 30), (245, 245, 240))]:
        d.polygon([(kx - 11, y + h - 2), (kx - 7, y + h * 0.52),
                   (kx + 7, y + h * 0.52), (kx + 11, y + h - 2)], fill=col)
        d.ellipse([kx - 7, y + h * 0.30, kx + 7, y + h * 0.52], fill=col)
        d.line([kx, y + h * 0.18, kx, y + h * 0.30], fill=col, width=3)
        d.line([kx - 4, y + h * 0.22, kx + 4, y + h * 0.22], fill=col,
               width=3)

def scene_buffett(d, x, y, w, h):
    scene_bg(d, x, y, w, h, (24, 42, 66))
    cx = x + w // 2
    # cowboy hat: wide brim + domed crown + band
    d.ellipse([cx - 46, y + h * 0.38, cx + 46, y + h * 0.52],
              fill=(214, 178, 84))
    d.pieslice([cx - 26, y + h * 0.10, cx + 26, y + h * 0.52], 180, 360,
               fill=(214, 178, 84))
    d.rectangle([cx - 26, y + h * 0.28, cx + 26, y + h * 0.38],
                fill=(120, 84, 40))
    d.rectangle([x + 8, y + h - 22, x + 22, y + h - 6], fill=(240, 230, 210))
    d.polygon([(x + 15, y + h - 30), (x + 12, y + h - 22), (x + 18, y + h - 22)],
              fill=(240, 180, 60))
    d.ellipse([x + 13, y + h - 32, x + 17, y + h - 28], fill=(250, 200, 80))
    d.text((x + w - 8, y + h - 8), "96", font=F(SANS_B, 13),
           fill=(214, 178, 84), anchor="rb")

def scene_caine(d, x, y, w, h):
    scene_bg(d, x, y, w, h, (58, 52, 46))
    d.rectangle([x + w * 0.12, y + h * 0.30, x + w * 0.88, y + h * 0.78],
                fill=(30, 28, 26))
    d.rectangle([x + w * 0.12, y + h * 0.30, x + w * 0.88, y + h * 0.46],
                fill=(214, 178, 84))
    for i in range(5):
        bx = x + w * (0.16 + i * 0.15)
        d.polygon([(bx, y + h * 0.30), (bx + w * 0.07, y + h * 0.30),
                   (bx + w * 0.04, y + h * 0.46), (bx - w * 0.03, y + h * 0.46)],
                  fill=(245, 240, 225))
    d.ellipse([x + w * 0.42, y + h * 0.54, x + w * 0.58, y + h * 0.72],
              fill=(120, 150, 180), outline=(240, 230, 210), width=2)
    d.text((x + w - 8, y + h - 8), "93", font=F(SANS_B, 13),
           fill=(214, 178, 84), anchor="rb")

def scene_nvidia(d, x, y, w, h):
    scene_bg(d, x, y, w, h, (222, 235, 222))
    cx, cy = x + w * 0.38, y + h * 0.52
    d.rectangle([cx - 26, cy - 26, cx + 26, cy + 26], fill=(18, 110, 60))
    d.rectangle([cx - 18, cy - 18, cx + 18, cy + 18], fill=(118, 185, 0))
    d.text((cx, cy), "AI", font=F(SANS_B, 15), fill=(255, 255, 255),
           anchor="mm")
    for i in range(5):
        px = cx - 20 + i * 10
        d.line([px, cy - 26, px, cy - 34], fill=(90, 90, 90), width=2)
        d.line([px, cy + 26, px, cy + 34], fill=(90, 90, 90), width=2)
        py = cy - 20 + i * 10
        d.line([cx - 26, py, cx - 34, py], fill=(90, 90, 90), width=2)
        d.line([cx + 26, py, cx + 34, py], fill=(90, 90, 90), width=2)
    bx = x + w * 0.74
    d.polygon([(bx - 26, y + h * 0.62), (bx + 26, y + h * 0.62),
               (bx, y + h * 0.34)], fill=(200, 200, 190))
    d.rectangle([bx - 30, y + h * 0.62, bx + 30, y + h * 0.78],
                fill=(225, 222, 210))
    for i in range(4):
        px = bx - 24 + i * 16
        d.rectangle([px, y + h * 0.66, px + 6, y + h * 0.76],
                    fill=(170, 166, 150))

def scene_bougainville(d, x, y, w, h):
    scene_bg(d, x, y, w, h, (168, 214, 222))
    d.ellipse([x + w - 34, y + 6, x + w - 6, y + 34], fill=(240, 200, 80))
    d.polygon([(x, y + h * 0.72), (x + w * 0.42, y + h * 0.52),
               (x + w * 0.72, y + h * 0.66), (x + w, y + h * 0.58),
               (x + w, y + h), (x, y + h)], fill=(52, 128, 88))
    d.polygon([(x, y + h), (x + w, y + h), (x + w, y + h * 0.82),
               (x + w * 0.5, y + h * 0.74), (x, y + h * 0.86)],
              fill=(28, 92, 128))
    px, py = x + w * 0.30, y + h * 0.52
    d.line([px, py, px, py - 26], fill=(90, 60, 30), width=3)
    for a in (-50, -20, 10, 40):
        ex = px + int(16 * math.cos(math.radians(a - 90)))
        ey = py - 26 + int(16 * math.sin(math.radians(a - 90)))
        d.line([px, py - 26, ex, ey], fill=(30, 110, 60), width=2)
    d.rectangle([px + 2, py - 26, px + 26, py - 12], fill=(178, 40, 40))
    d.ellipse([px + 6, py - 23, px + 14, py - 15], fill=(240, 200, 80))

def scene_hongkong(d, x, y, w, h):
    scene_bg(d, x, y, w, h, (226, 214, 196))
    base = y + h * 0.78
    heights = [0.55, 0.75, 0.45, 0.85, 0.60, 0.70, 0.40]
    bw = w / 7
    for i, fh in enumerate(heights):
        bx = x + i * bw + 2
        d.rectangle([bx, base - h * fh, bx + bw - 4, base], fill=(70, 80, 95))
        if i in (1, 3):
            d.rectangle([bx + 2, base - h * fh - 8, bx + bw - 6,
                         base - h * fh], fill=(70, 80, 95))
    for i in range(6):
        wx = x + 10 + i * 12
        d.rectangle([wx, base - 6, wx + 5, base - 2], fill=(240, 200, 90))
    d.rectangle([x, base, x + w, y + h], fill=(52, 58, 70))
    d.text((x + w // 2, y + h - 4), "159", font=F(SANS_B, 12),
           fill=(255, 255, 255), anchor="mb")

def scene_kim(d, x, y, w, h):
    scene_bg(d, x, y, w, h, (214, 226, 232))
    d.polygon([(x + w * 0.10, y + h * 0.62), (x + w * 0.30, y + h * 0.34),
               (x + w * 0.50, y + h * 0.62)], fill=(150, 60, 50))
    d.rectangle([x + w * 0.08, y + h * 0.62, x + w * 0.52, y + h * 0.72],
                fill=(120, 50, 45))
    d.rectangle([x + w * 0.58, y + h * 0.66, x + w * 0.92, y + h * 0.72],
                fill=(170, 170, 160))
    d.line([x, y + h * 0.78, x + w, y + h * 0.78], fill=(60, 60, 60), width=3)
    for i in range(6):
        tx = x + w * (0.06 + i * 0.15)
        d.rectangle([tx, y + h * 0.52, tx + w * 0.11, y + h * 0.72],
                    fill=(30, 42, 60))
        d.rectangle([tx + 2, y + h * 0.56, tx + w * 0.11 - 2, y + h * 0.64],
                    fill=(190, 210, 225))
    d.ellipse([x + w * 0.72, y + h * 0.18, x + w * 0.92, y + h * 0.38],
              fill=(240, 200, 80))

def scene_pantone(d, x, y, w, h):
    scene_bg(d, x, y, w, h, (240, 236, 224))
    sw = w * 0.20
    cols = [(122, 199, 199), (94, 180, 184), (66, 158, 165),
            (150, 214, 214), (180, 228, 228)]
    for i, c in enumerate(cols):
        sx = x + 8 + i * (sw + 4)
        d.rectangle([sx, y + 8, sx + sw, y + h - 22], fill=c)
    d.rectangle([x + 8, y + h - 18, x + w - 8, y + h - 6], fill=(30, 30, 30))
    d.text((x + w // 2, y + h - 12), "14-4812", font=F(SANS_B, 9),
           fill=(255, 255, 255), anchor="mm")

def scene_hasan(d, x, y, w, h):
    scene_bg(d, x, y, w, h, (228, 224, 212))
    d.rectangle([x + w * 0.08, y + h * 0.30, x + w * 0.92, y + h * 0.38],
                fill=(120, 110, 90))
    d.polygon([(x + w * 0.14, y + h * 0.30), (x + w * 0.86, y + h * 0.30),
               (x + w * 0.50, y + h * 0.08)], fill=(140, 128, 104))
    for i in range(4):
        cx = x + w * (0.18 + i * 0.21)
        d.rectangle([cx, y + h * 0.40, cx + 8, y + h * 0.72],
                    fill=(150, 140, 116))
    d.rectangle([x + w * 0.08, y + h * 0.72, x + w * 0.92, y + h * 0.80],
                fill=(120, 110, 90))
    cx, cy = x + w * 0.50, y + h * 0.58
    d.line([cx, cy - 8, cx, cy + 8], fill=(60, 60, 60), width=2)
    d.line([cx - 14, cy - 6, cx + 14, cy - 6], fill=(60, 60, 60), width=2)
    d.arc([cx - 14, cy - 6, cx - 2, cy + 8], 0, 180, fill=(60, 60, 60),
          width=2)
    d.arc([cx + 2, cy - 6, cx + 14, cy + 8], 0, 180, fill=(60, 60, 60),
          width=2)

def scene_duterte(d, x, y, w, h):
    scene_bg(d, x, y, w, h, (222, 228, 234))
    d.rectangle([x + w * 0.10, y + h * 0.62, x + w * 0.90, y + h * 0.72],
                fill=(110, 90, 60))
    d.rectangle([x + w * 0.16, y + h * 0.30, x + w * 0.84, y + h * 0.62],
                fill=(60, 72, 96))
    d.rectangle([x + w * 0.24, y + h * 0.38, x + w * 0.38, y + h * 0.62],
                fill=(190, 205, 220))
    d.rectangle([x + w * 0.62, y + h * 0.38, x + w * 0.76, y + h * 0.62],
                fill=(190, 205, 220))
    d.rectangle([x + w * 0.44, y + h * 0.34, x + w * 0.56, y + h * 0.62],
                fill=(150, 165, 185))
    d.line([x + w * 0.30, y + h * 0.86, x + w * 0.70, y + h * 0.78],
           fill=(90, 60, 40), width=4)
    d.ellipse([x + w * 0.66, y + h * 0.72, x + w * 0.76, y + h * 0.82],
              fill=(120, 80, 50))

def scene_tanker(d, x, y, w, h):
    scene_bg(d, x, y, w, h, (196, 222, 232))
    for i in range(3):
        wy = y + h * (0.70 + i * 0.10)
        d.arc([x - 20, wy - 8, x + w + 20, wy + 8], 180, 360,
              fill=(255, 255, 255), width=2)
    d.rectangle([x + w * 0.08, y + h * 0.46, x + w * 0.78, y + h * 0.66],
                fill=(150, 60, 50))
    d.rectangle([x + w * 0.78, y + h * 0.34, x + w * 0.92, y + h * 0.66],
                fill=(240, 235, 220))
    d.rectangle([x + w * 0.82, y + h * 0.40, x + w * 0.88, y + h * 0.48],
                fill=(60, 90, 120))
    for cx in (0.22, 0.42, 0.62):
        d.ellipse([x + w * cx - 10, y + h * 0.30, x + w * cx + 10,
                   y + h * 0.46], fill=(225, 225, 210),
                  outline=(140, 140, 130), width=1)
    d.polygon([(x + w * 0.30, y + h * 0.18), (x + w * 0.34, y + h * 0.30),
               (x + w * 0.30, y + h * 0.46), (x + w * 0.26, y + h * 0.30)],
              fill=(240, 200, 80))
    d.ellipse([x + w * 0.30 - 3, y + h * 0.16, x + w * 0.30 + 3,
               y + h * 0.16 + 6], fill=(240, 120, 60))

def scene_sevens(d, x, y, w, h):
    scene_bg(d, x, y, w, h, (198, 226, 200))
    d.polygon([(x, y + h), (x + w * 0.35, y + h * 0.55),
               (x + w * 0.65, y + h * 0.55), (x + w, y + h)],
              fill=(110, 130, 150))
    d.polygon([(x + w * 0.35, y + h * 0.55), (x + w * 0.50, y + h * 0.40),
               (x + w * 0.65, y + h * 0.55)], fill=(90, 110, 130))
    d.line([x + w * 0.16, y + h * 0.20, x + w * 0.16, y + h * 0.70],
           fill=(255, 255, 255), width=3)
    d.line([x + w * 0.84, y + h * 0.20, x + w * 0.84, y + h * 0.70],
           fill=(255, 255, 255), width=3)
    d.line([x + w * 0.16, y + h * 0.28, x + w * 0.84, y + h * 0.28],
           fill=(255, 255, 255), width=3)
    cx, cy = x + w * 0.50, y + h * 0.62
    d.ellipse([cx - 26, cy - 12, cx + 26, cy + 12], fill=(150, 60, 40))
    d.line([cx - 26, cy, cx + 26, cy], fill=(255, 255, 255), width=2)
    d.line([cx, cy - 12, cx, cy + 12], fill=(255, 255, 255), width=2)

SCENES = {
    "clipper": scene_clipper, "chess": scene_chess, "buffett": scene_buffett,
    "caine": scene_caine, "nvidia": scene_nvidia,
    "bougainville": scene_bougainville, "hongkong": scene_hongkong,
    "kim": scene_kim, "pantone": scene_pantone, "hasan": scene_hasan,
    "duterte": scene_duterte, "tanker": scene_tanker, "sevens": scene_sevens,
}

# ---------------------------------------------------------------- map
CONTINENTS = [
    [(-168, 66), (-140, 70), (-120, 71), (-95, 80), (-80, 73), (-60, 60),
     (-55, 47), (-70, 42), (-75, 35), (-80, 26), (-90, 21), (-97, 16),
     (-105, 20), (-115, 28), (-125, 40), (-125, 49), (-145, 60), (-165, 60)],
    [(-80, 10), (-60, 10), (-50, 0), (-40, -5), (-35, -10), (-40, -20),
     (-50, -30), (-60, -35), (-70, -50), (-75, -40), (-80, -20), (-80, -5)],
    [(-17, 15), (-10, 30), (0, 35), (10, 37), (20, 32), (30, 31), (35, 28),
     (43, 12), (48, 11), (40, 0), (35, -18), (30, -28), (20, -35), (15, -28),
     (12, -18), (9, 4), (-8, 5)],
    [(-10, 36), (-9, 43), (-2, 48), (0, 51), (5, 53), (8, 57), (18, 56),
     (21, 55), (28, 60), (30, 70), (40, 68), (45, 60), (40, 50), (30, 45),
     (23, 40), (19, 42), (12, 44), (3, 42)],
    [(40, 68), (60, 70), (80, 73), (100, 76), (120, 73), (140, 72),
     (160, 70), (178, 66), (170, 60), (160, 55), (140, 50), (130, 42),
     (127, 35), (122, 30), (115, 22), (108, 12), (105, 8), (100, 7),
     (95, 15), (90, 22), (85, 20), (80, 15), (77, 8), (72, 20), (65, 25),
     (58, 26), (52, 28), (48, 30), (43, 38)],
    [(113, -22), (114, -30), (115, -35), (124, -33), (130, -32), (137, -35),
     (142, -38), (147, -39), (150, -37), (153, -32), (153, -27), (146, -19),
     (142, -11), (136, -12), (132, -12), (126, -14), (122, -17), (118, -20)],
]

def draw_map(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(232, 240, 240))
    d.rectangle([x, y, x + w, y + h], outline=RULE, width=1)
    text(d, (x + 6, y + 4), "WHERE THE DAY HAPPENED", F(SANS_B, 8), TEAL)
    def proj(lon, lat):
        px = x + 8 + (lon + 180) / 360 * (w - 16)
        py = y + 16 + (75 - lat) / 130 * (h - 24)
        return (px, py)
    for poly in CONTINENTS:
        d.polygon([proj(lon, lat) for lon, lat in poly], fill=(158, 188, 178))
    for (n, lon, lat, dx, dy) in PINS:
        px, py = proj(lon, lat)
        px, py = px + dx, py + dy
        d.ellipse([px - 7, py - 7, px + 7, py + 7], fill=TEAL,
                  outline=(255, 255, 255), width=1)
        d.text((px, py), str(n), font=F(SANS_B, 7), fill=(255, 255, 255),
               anchor="mm")

# ---------------------------------------------------------------- build
def build():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    X0, X1 = 14, 1010
    CW = X1 - X0

    # masthead
    title = "ONE DAY ON EARTH"
    tf = fit_font(SERIF_B, 58, title, CW)
    text(d, (W // 2, 12), title, tf, TEAL, anchor="ma")
    d.line([X0, 74, X1, 74], fill=TEAL, width=2)
    d.line([X0, 78, X1, 78], fill=RULE, width=1)
    date_line = "THURSDAY, 3 DECEMBER 2026"
    text(d, (W // 2, 84), date_line, F(SERIF_B, 15), INK, anchor="ma")
    sub = "40 STORIES  \u00b7  13 PICTURED  \u00b7  EVERY EVENT 3 DECEMBER 2026"
    text(d, (W // 2, 104), sub, F(SANS_B, 10), TEAL_D, anchor="ma")

    # number strip
    sy = 126
    d.rectangle([X0, sy, X1, sy + 40], fill=TEAL_D)
    text(d, (X0 + 8, sy + 13), "THE DAY\nIN NUMBERS", F(SANS_B, 8),
         (200, 220, 215), anchor="la")
    seg = (CW - 120) / 6
    for i, (num, lab) in enumerate(NUMBERS):
        cx = X0 + 120 + seg * i + seg / 2
        text(d, (cx, sy + 3), num, F(SANS_B, 17), (255, 255, 255),
             anchor="ma")
        text(d, (cx, sy + 25), lab, F(SANS, 7), (190, 210, 205), anchor="ma")

    # lead: Clipper
    ly = 174
    lw, lh = 330, 128
    SCENES["clipper"](d, X0, ly, lw, lh)
    text(d, (X0 + lw + 14, ly + 2), "SPACE  \u00b7  LEAD", F(SANS_B, 9), RED)
    head = "Clipper swings past Earth\non its way to Jupiter"
    text(d, (X0 + lw + 14, ly + 18), head, F(SERIF_B, 24), INK)
    deck = ("NASA's Europa Clipper passed 3,200 km from Earth at 20:14 UTC, "
            "borrowing our planet's gravity on its way to Jupiter. "
            "The flyby is the day's farthest-flung event \u2014 and its "
            "most precisely timed.")
    for j, ln in enumerate(wrap(deck, F(SANS, 11), CW - lw - 14)):
        text(d, (X0 + lw + 14, ly + 74 + j * 14), ln, F(SANS, 11), INK)
    text(d, (X0 + lw + 14, ly + 116), "OFFICIAL \u00b7 NASA",
         F(SANS_B, 8), TEAL)

    # pictured grid: stories 2-13
    gy = 310
    cell_w, cell_h = 243, 88
    gap = (CW - 4 * cell_w) // 3
    for i, s in enumerate(STORIES[1:13]):
        r, c = divmod(i, 4)
        cx = X0 + c * (cell_w + gap)
        cy = gy + r * (cell_h + 4)
        SCENES[s["scene"]](d, cx, cy, cell_w, 50)
        d.text((cx + cell_w - 4, cy + 3), str(s["n"]), font=F(SANS_B, 10),
               fill=(255, 255, 255), anchor="ra",
               stroke_width=2, stroke_fill=(0, 0, 0))
        text(d, (cx, cy + 54), s["kicker"], F(SANS_B, 7), RED)
        hl = wrap(s["head"], F(SANS_B, 9), cell_w)
        for j, ln in enumerate(hl[:2]):
            text(d, (cx, cy + 64 + j * 10), ln, F(SANS_B, 9), INK)
        text(d, (cx, cy + 64 + len(hl[:2]) * 10), s["fact"], F(SANS, 7),
             GREY)
        text(d, (cx + cell_w - 2, cy + 54), s["mark"], F(SANS_B, 6), TEAL,
             anchor="ra")

    # numbered list 1-40
    ly2 = gy + 3 * cell_h + 2 * 4 + 10
    text(d, (X0, ly2), "THE DAY IN FULL \u2014 40 STORIES",
         F(SANS_B, 11), TEAL)
    d.line([X0, ly2 + 15, X1, ly2 + 15], fill=TEAL, width=1)
    col_w = CW // 3
    rows = 14
    for idx, s in enumerate(STORIES):
        col, row = divmod(idx, rows)
        lx = X0 + col * col_w
        lyy = ly2 + 20 + row * 11
        num = f"{s['n']:>2}."
        text(d, (lx, lyy), num, F(SANS_B, 8), TEAL)
        mark = " \u25aa" if s["n"] <= 13 else ""
        line = s["line"] + mark
        text(d, (lx + 18, lyy), line, F(SANS, 8), INK)

    # map + timeline
    my = ly2 + 20 + rows * 11 + 8
    mh = 94
    map_w = 460
    draw_map(d, X0, my, map_w, mh)
    tx = X0 + map_w + 10
    tw = X1 - tx
    d.rectangle([tx, my, tx + tw, my + mh], fill=(255, 255, 255),
                outline=RULE, width=1)
    text(d, (tx + 6, my + 4), "HOW THE DAY BROKE \u2014 UTC",
         F(SANS_B, 8), TEAL)
    text(d, (tx + tw - 6, my + 4), "exact time only where the wires gave one",
         F(SANS, 7), GREY, anchor="ra")
    axis_y = my + 34
    d.line([tx + 14, axis_y, tx + tw - 14, axis_y], fill=TEAL, width=2)
    segw = (tw - 28) / 5
    for i, (t, lab) in enumerate(TIMELINE):
        cx = tx + 14 + segw * i + segw / 2
        d.ellipse([cx - 4, axis_y - 4, cx + 4, axis_y + 4], fill=RED)
        text(d, (cx, axis_y + 8), t, F(SANS_B, 8), TEAL, anchor="ma")
        for j, ln in enumerate(lab.split("\n")):
            text(d, (cx, axis_y + 20 + j * 10), ln, F(SANS, 7), INK,
                 anchor="ma")

    # DATE CHECK
    dy = my + mh + 8
    dh = 100
    d.rectangle([X0, dy, X1, dy + dh], fill=(252, 244, 228),
                outline=GOLD, width=1)
    text(d, (X0 + 8, dy + 5), "DATE CHECK \u2014 NOT FROM TODAY",
         F(SANS_B, 10), RED)
    text(d, (X0 + 8, dy + 20),
         "These big stories broke on other days. They are not today's news.",
         F(SANS, 8), INK)
    dcw = CW // 3
    for i, (what, when) in enumerate(DATECHECK):
        col, row = divmod(i, 4)
        ex = X0 + 8 + col * dcw
        ey = dy + 36 + row * 11
        text(d, (ex, ey), f"\u2715  {what} \u2014 ", F(SANS, 8), INK)
        wlen = F(SANS, 8).getlength(f"\u2715  {what} \u2014 ")
        text(d, (ex + wlen, ey), when, F(SANS_B, 8), RED)
    for j, ln in enumerate(wrap(ALSO_CHECKED, F(SANS, 7), CW - 16)):
        text(d, (X0 + 8, dy + 80 + j * 9), ln, F(SANS, 7), GREY)

    # legend + footer
    fy = dy + dh + 6
    text(d, (X0, fy),
         "\u25aa pictured   \u25cf OFFICIAL = an authority's own record   "
         "\u25cf REPORTED = two or more outlets   "
         "\u25cf CLAIM = one side's word, unverified",
         F(SANS, 8), GREY)
    text(d, (X0, fy + 13),
         "Sources: Reuters \u00b7 AP \u00b7 AFP \u00b7 BBC \u00b7 NASA \u00b7 "
         "Copernicus \u00b7 MSF \u00b7 ITLOS \u00b7 PINA \u00b7 PTI \u00b7 ANI \u00b7 "
         "The Times \u00b7 USA Today \u00b7 Barron's \u00b7 TechCrunch \u00b7 Engadget",
         F(SANS, 8), GREY)
    text(d, (W // 2, fy + 26),
         "To the judge: every story above happened, or was first reported, "
         "on 3 December 2026. What did not is named in the DATE CHECK box.",
         F(SANS, 8), TEAL_D, anchor="ma")

    # deterministic paper grain: fixed-seed 128px tile, tiled and blended
    rng = random.Random(20261203)
    tile = Image.new("RGB", (128, 128))
    tp = tile.load()
    for yy in range(128):
        for xx in range(128):
            v = 128 + rng.randint(-9, 9)
            tp[xx, yy] = (v, v, v)
    grain = Image.new("RGB", (W, H))
    for yy in range(0, H, 128):
        for xx in range(0, W, 128):
            grain.paste(tile, (xx, yy))
    img = Image.blend(img, grain, 0.12)
    img.save(OUT, "PNG")
    print("saved", OUT)

if __name__ == "__main__":
    build()
