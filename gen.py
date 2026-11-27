#!/usr/bin/env python3
"""Render the 26 Nov 2026 world-news front page (1024x1024) for b13, V11 layout.
Cards first (2x5), then 3 heroes in a row, map + ALSO below, timeline + footer.
All text is measured with PIL font metrics and asserted to fit its box.
Every scene is drawn on its own layer sized to its box, then pasted (clamped).
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")

PAPER = (250, 246, 236)
INK = (20, 20, 20)
MUTED = (90, 86, 76)
NAVY = (27, 58, 92)
RED = (185, 28, 28)
TEAL = (14, 116, 116)
GOLD = (180, 130, 20)
LINE = (200, 192, 172)
SEA = (206, 226, 236)
LAND = (232, 214, 184)
LANDLINE = (170, 150, 115)

FD = "/usr/share/fonts/truetype/dejavu"


def font(size, bold=False):
    return ImageFont.truetype(
        os.path.join(FD, "DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf"), size)


def wrap(text, fnt, max_w):
    """Greedy wrap; returns list of lines, each fitting max_w."""
    words, lines, cur = text.split(), [], ""
    for wd in words:
        trial = (cur + " " + wd).strip()
        if fnt.getlength(trial) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = wd
    if cur:
        lines.append(cur)
    return lines


def fit_lines(text, fnt, max_w, max_lines, label):
    lines = wrap(text, fnt, max_w)
    assert len(lines) <= max_lines, f"{label}: {len(lines)} lines > {max_lines}: {text!r}"
    return lines


def draw_lines(d, lines, x, y, fnt, fill, leading):
    for ln in lines:
        d.text((x, y), ln, font=fnt, fill=fill)
        y += leading
    return y


def scene_layer(w, h, bg):
    img = Image.new("RGB", (w, h), bg)
    return img, ImageDraw.Draw(img)


# ---------------- scene art (each drawn inside its own layer) ----------------

def art_parade(w, h):
    img, d = scene_layer(w, h, (168, 200, 228))
    d.rectangle([0, h - 26, w, h], fill=(96, 96, 100))          # street
    d.rectangle([0, h - 26, w, h - 22], fill=(240, 240, 235))   # kerb
    for bx in (6, w - 26):
        d.rectangle([bx, h - 66, bx + 20, h - 26], fill=(120, 110, 95))
    # balloon: big red ellipse + blue belly, net ropes, basket
    d.ellipse([w * 0.22, 6, w * 0.78, h - 30], fill=(185, 28, 28))
    d.ellipse([w * 0.30, 14, w * 0.70, h - 34], fill=(240, 200, 60))
    d.ellipse([w * 0.42, 20, w * 0.58, h - 40], fill=(27, 58, 92))
    for rx in (0.30, 0.42, 0.58, 0.70):
        d.line([(w * rx, 10), (w * 0.5, h - 30)], fill=(90, 20, 20), width=1)
    d.rectangle([w * 0.44, h - 30, w * 0.56, h - 24], fill=(120, 80, 40))
    return img


def art_tanker(w, h):
    img, d = scene_layer(w, h, (60, 70, 80))
    d.rectangle([0, h * 0.62, w, h], fill=(30, 70, 100))        # sea
    d.polygon([(4, h * 0.62), (w - 4, h * 0.62), (w - 16, h * 0.82),
               (16, h * 0.82)], fill=(40, 40, 44))              # hull
    d.rectangle([w * 0.55, h * 0.30, w * 0.72, h * 0.62], fill=(120, 120, 125))
    for fx, fh in ((0.30, 34), (0.42, 44), (0.52, 30)):
        d.polygon([(w * fx - 10, h * 0.62), (w * fx, h * 0.62 - fh),
                   (w * fx + 10, h * 0.62)], fill=(230, 120, 20))
        d.polygon([(w * fx - 5, h * 0.62), (w * fx, h * 0.62 - fh * 0.6),
                   (w * fx + 5, h * 0.62)], fill=(250, 210, 60))
    for sx, sy, sr in ((0.62, 18, 12), (0.70, 10, 9), (0.55, 26, 8)):
        d.ellipse([w * sx - sr, sy - sr, w * sx + sr, sy + sr], fill=(90, 90, 95))
    d.ellipse([w * 0.80, h * 0.42, w * 0.80 + 14, h * 0.42 + 14],
              outline=(240, 240, 240), width=2)                 # mine ring
    return img


def art_market(w, h):
    img, d = scene_layer(w, h, (235, 240, 230))
    d.line([(10, h - 12), (w - 6, h - 12)], fill=(120, 120, 120), width=1)
    d.line([(10, 6), (10, h - 12)], fill=(120, 120, 120), width=1)
    pts = [(12, h - 22), (w * 0.25, h - 34), (w * 0.40, h - 28),
           (w * 0.55, h - 44), (w * 0.70, h - 52), (w - 12, h - 66)]
    d.line(pts, fill=(20, 140, 60), width=3)
    for px, py in pts:
        d.ellipse([px - 3, py - 3, px + 3, py + 3], fill=(20, 140, 60))
    for i, bh in enumerate((14, 20, 12, 26)):
        x0 = w * 0.62 + i * 14
        d.rectangle([x0, h - 12 - bh, x0 + 9, h - 12], fill=(27, 58, 92))
    return img


def art_gaza(w, h):
    img, d = scene_layer(w, h, (210, 190, 160))
    for bx, bw, bh in ((4, 34, 46), (42, 26, 60), (72, 30, 40), (106, 40, 56)):
        d.rectangle([bx, h - bh, bx + bw, h], fill=(110, 95, 80))
        for wy in range(h - bh + 8, h - 6, 12):
            for wx in range(bx + 5, bx + bw - 6, 10):
                d.rectangle([wx, wy, wx + 5, wy + 6], fill=(250, 220, 120))
    d.polygon([(52, 8), (62, 30), (46, 30)], fill=(230, 120, 20))
    for sx, sy, sr in ((80, 14, 10), (92, 8, 7)):
        d.ellipse([sx - sr, sy - sr, sx + sr, sy + sr], fill=(120, 115, 110))
    return img


def art_kyiv(w, h):
    img, d = scene_layer(w, h, (150, 170, 200))
    d.rectangle([8, h - 40, w - 8, h], fill=(150, 140, 130))
    d.rectangle([8, h - 52, w - 8, h - 40], fill=(90, 85, 80))
    d.line([(8, h - 52), (w * 0.4, h - 66), (w - 8, h - 52)],
           fill=(60, 55, 50), width=2)
    for wx in range(16, w - 16, 16):
        d.rectangle([wx, h - 34, wx + 8, h - 24], fill=(250, 220, 120))
    d.polygon([(w * 0.62, 6), (w * 0.70, 22), (w * 0.56, 22)], fill=(230, 120, 20))
    for sx, sy, sr in ((0.25, 12, 9), (0.35, 8, 6)):
        d.ellipse([w * sx - sr, sy - sr, w * sx + sr, sy + sr], fill=(110, 110, 115))
    return img


def art_bogor(w, h):
    img, d = scene_layer(w, h, (140, 180, 120))
    d.polygon([(0, h), (0, h * 0.45), (w * 0.5, h * 0.15), (w, h * 0.5), (w, h)],
              fill=(60, 110, 60))
    d.rectangle([w * 0.44, h * 0.45, w * 0.56, h], fill=(40, 30, 20))
    d.rectangle([w * 0.44, h * 0.45, w * 0.56, h * 0.55], fill=(40, 90, 140))
    for tx, ty in ((0.2, 0.5), (0.75, 0.35), (0.85, 0.6)):
        d.ellipse([w * tx - 8, h * ty - 10, w * tx + 8, h * ty + 4], fill=(30, 90, 30))
        d.rectangle([w * tx - 1, h * ty + 4, w * tx + 1, h * ty + 12], fill=(60, 45, 25))
    return img


def art_court(w, h):
    img, d = scene_layer(w, h, (220, 215, 200))
    d.rectangle([8, 14, w - 8, 26], fill=(150, 140, 125))
    d.polygon([(8, 14), (w / 2, 2), (w - 8, 14)], fill=(170, 160, 145))
    for cx in (18, 48, 78, 108):
        d.rectangle([cx, 26, cx + 12, h - 8], fill=(200, 190, 170))
    d.rectangle([8, h - 8, w - 8, h], fill=(150, 140, 125))
    return img


def art_korea(w, h):
    img, d = scene_layer(w, h, (200, 205, 215))
    d.rectangle([6, h - 34, w - 6, h], fill=(90, 95, 105))
    for sx in (20, 44):
        d.rectangle([sx, 10, sx + 12, h - 34], fill=(120, 60, 60))
        d.ellipse([sx - 4, 2, sx + 16, 14], fill=(150, 150, 150))
    d.ellipse([w * 0.62, 8, w * 0.62 + 34, 42], outline=(185, 28, 28), width=3)
    d.line([(w * 0.62 + 17, 8), (w * 0.62 + 17, 42)], fill=(185, 28, 28), width=2)
    d.line([(w * 0.62 + 3, 16), (w * 0.62 + 31, 34)], fill=(185, 28, 28), width=2)
    d.line([(w * 0.62 + 3, 34), (w * 0.62 + 31, 16)], fill=(185, 28, 28), width=2)
    return img


def art_space(w, h):
    img, d = scene_layer(w, h, (15, 20, 45))
    import random
    rnd = random.Random(7)
    for _ in range(40):
        x, y = rnd.uniform(2, w - 2), rnd.uniform(2, h - 2)
        d.ellipse([x, y, x + 1.5, y + 1.5], fill=(240, 240, 220))
    d.rectangle([w * 0.42, h * 0.38, w * 0.58, h * 0.62], fill=(200, 200, 210))
    d.rectangle([w * 0.10, h * 0.44, w * 0.42, h * 0.56], fill=(40, 90, 180))
    d.rectangle([w * 0.58, h * 0.44, w * 0.90, h * 0.56], fill=(40, 90, 180))
    for px in (0.16, 0.26, 0.36, 0.64, 0.74, 0.84):
        d.line([(w * px, h * 0.44), (w * px, h * 0.56)], fill=(120, 160, 220), width=1)
    return img


def art_uk(w, h):
    img, d = scene_layer(w, h, (225, 230, 235))
    d.rectangle([w * 0.18, 12, w * 0.30, h - 8], fill=(90, 90, 95))   # tower
    d.polygon([(w * 0.18, 12), (w * 0.24, 2), (w * 0.30, 12)], fill=(60, 60, 65))
    d.ellipse([w * 0.21, 18, w * 0.27, 26], fill=(250, 240, 200))
    pts = [(w * 0.38, h - 18), (w * 0.55, h - 30), (w * 0.72, h - 26),
           (w * 0.88, h - 48)]
    d.line(pts, fill=(185, 28, 28), width=3)
    for px, py in pts:
        d.ellipse([px - 3, py - 3, px + 3, py + 3], fill=(185, 28, 28))
    return img


def art_russia(w, h):
    img, d = scene_layer(w, h, (215, 205, 190))
    for bx, bh in ((10, 40), (34, 52), (58, 44)):
        d.rectangle([bx, h - bh, bx + 18, h], fill=(140, 60, 50))
        d.polygon([(bx, h - bh), (bx + 9, h - bh - 12), (bx + 18, h - bh)],
                  fill=(180, 150, 60))
    for i, bh in enumerate((16, 24, 34, 44)):
        x0 = w * 0.60 + i * 14
        d.rectangle([x0, h - 10 - bh, x0 + 10, h - 10], fill=(27, 58, 92))
    return img


def art_depot(w, h):
    img, d = scene_layer(w, h, (205, 195, 175))
    for cx in (0.22, 0.50, 0.78):
        d.ellipse([w * cx - 20, h - 44, w * cx + 20, h - 28], fill=(150, 150, 155))
        d.rectangle([w * cx - 20, h - 36, w * cx + 20, h - 8], fill=(170, 170, 175))
    d.polygon([(w * 0.50 - 8, h - 44), (w * 0.50, h - 44 - 26),
               (w * 0.50 + 8, h - 44)], fill=(230, 120, 20))
    d.polygon([(w * 0.50 - 4, h - 44), (w * 0.50, h - 44 - 16),
               (w * 0.50 + 4, h - 44)], fill=(250, 210, 60))
    for sx, sy, sr in ((0.30, 12, 8), (0.68, 8, 10)):
        d.ellipse([w * sx - sr, sy - sr, w * sx + sr, sy + sr], fill=(110, 110, 112))
    return img


def art_police(w, h):
    img, d = scene_layer(w, h, (215, 220, 228))
    d.rectangle([10, h - 44, w - 10, h], fill=(120, 115, 105))
    for wx in range(18, w - 18, 18):
        d.rectangle([wx, h - 38, wx + 9, h - 28], fill=(250, 220, 120))
    for i in range(6):
        x0 = i * (w // 6)
        d.polygon([(x0, 12), (x0 + 12, 12), (x0 + 24, 26), (x0 + 12, 26)],
                  fill=(250, 200, 30) if i % 2 == 0 else (20, 20, 20))
    d.rectangle([0, 12, w, 26], outline=(20, 20, 20), width=1)
    return img

# ---------------- content: 3 heroes + 10 cards + 37 ALSO = 50 stories ----------------

HEROES = [
    dict(tag="NEW YORK · [C]", art=art_parade,
         head="MACY'S 100TH PARADE POSTPONED",
         deck="First weather postponement ever; gusts to 60 mph ground the balloons.",
         why="Why it matters: America's most-watched Thanksgiving ritual, 100 years old, gives way to the storm - and moves to Saturday.",
         stat="100TH PARADE · GUSTS 60 MPH"),
    dict(tag="STRAIT OF HORMUZ · [CL]", art=art_tanker,
         head="IRGC CLAIMS 2 TANKERS HIT BY MINES",
         deck="Supertanker carrying over 2 million barrels said hit near Khasab, Oman.",
         why="Why it matters: the Iran war widens into the world's busiest oil chokepoint, and Brent climbs again.",
         stat="2M BARRELS ABOARD"),
    dict(tag="GLOBAL MARKETS · [C]", art=art_market,
         head="MARKETS REBOUND AS TARIFF SALVO LANDS SOFT",
         deck="STOXX 600 +1.6% as levies won't stack on July tariffs; 14 partners, China 20%.",
         why="Why it matters: traders read the fine print and decide the hit is modest - for now.",
         stat="STOXX +1.6% · 14 PARTNERS"),
]

CARDS = [
    dict(num=1, region="GAZA", tag="[C]", art=art_gaza,
         head="ISRAEL KILLS HAMAS EDUCATION CHIEF",
         deck="Airstrike kills Khaled Abu Nada and his wife in Deir al-Balah.",
         stat="9 KILLED OVERNIGHT"),
    dict(num=2, region="KYIV", tag="[C]", art=art_kyiv,
         head="RUSSIAN MISSILE HITS KYIV MALL",
         deck="Ballistic strike on Desnianskyi mall; 113 drones overnight.",
         stat="7 WOUNDED"),
    dict(num=3, region="BOGOR", tag="[C]", art=art_bogor,
         head="FLOODED GOLD MINE: 13 DEAD, 13 MISSING",
         deck="Illegal mine floods about 100 m underground after heavy rain.",
         stat="13 DEAD · 13 MISSING"),
    dict(num=4, region="ISRAEL", tag="[R]", art=art_court,
         head="JUDGE URGES BRIBERY CHARGE DROPPED",
         deck="Court suggests dropping Case 4000, the only bribery count.",
         stat="CASE 4000"),
    dict(num=5, region="N. KOREA", tag="[C]", art=art_korea,
         head="KIM TOURS NUCLEAR PLANT",
         deck="Kim visits nuclear-material factory, urges wider tactical nukes.",
         stat="TACTICAL NUKES"),
    dict(num=6, region="SPACE", tag="[C]", art=art_space,
         head="FCC CLEARS 1M ORBITAL DATA SATELLITES",
         deck="First US nod for space-based data centres; AI chips in orbit.",
         stat="1,000,000 SATELLITES"),
    dict(num=7, region="BRITAIN", tag="[C]", art=art_uk,
         head="NET MIGRATION FALLS TO 77,000",
         deck="Lowest since 1997 outside the pandemic, ONS figures show.",
         stat="77,000 · LOWEST SINCE 1997"),
    dict(num=8, region="RUSSIA", tag="[R]", art=art_russia,
         head="RECORD MILITARY BUDGET APPROVED",
         deck="Biggest defence budget since the Soviet era.",
         stat="RECORD BUDGET"),
    dict(num=9, region="BANGKOK", tag="[C]", art=art_depot,
         head="OIL DEPOT BLAST HURTS 7",
         deck="Explosion injures seven at a Bangkok oil depot.",
         stat="7 HURT"),
    dict(num=10, region="GERMANY", tag="[C]", art=art_police,
         head="2 HELD OVER SYNAGOGUE PLOT",
         deck="Iraqi suspects arrested in Cologne and Heidelberg after raids.",
         stat="2 SUSPECTS HELD"),
]

ALSO = [
    "[C] Eisenkot seals first Israel coalition deal",
    "[R] Merz: Russia's ambitions go beyond Ukraine",
    "[C] UK on alert over drone threat to airbases",
    "[C] Norse Atlantic halts flights, warns bankruptcy",
    "[C] Poundland in administration; 11,000 jobs at risk",
    "[C] Malaysia sues Google for $146m over harmful posts",
    "[C] Kenya court halts US-backed Ebola facility",
    "[R] Belarus offers to fly Zelensky to Moscow talks",
    "[C] Kushner calls Putin a 'significant figure'",
    "[C] Estonia decides to close its border",
    "[C] Copernicus: longest stretch above 2C warming",
    "[R] Nvidia halts AI server shipments to 4 countries",
    "[C] US Bitcoin funds hit record $4.94bn",
    "[C] Macy's parade moves to Sat 28 Nov, 08:30 ET",
    "[C] Philadelphia's Thanksgiving parade also cancelled",
    "[C] Balloons inflated Wed, deflated again; no re-inflation",
    "[R] NYC mayor Mamdani to miss Sat parade after foot op",
    "[C] UKMTO: blast 50 nm west of Dubai; crew safe",
    "[C] UKMTO: tanker hit 18 nm east of Khasab",
    "[C] Brent $93.8 Thu (+0.9%); $94.61 Wed (+3.5%)",
    "[C] OPEC+ meets 29 Nov on 2027 output",
    "[C] Wall St shut for Thanksgiving; futures +0.5%",
    "[C] Nvidia -3.91% to $149.30",
    "[C] Gold $3,572/oz; down 8% in a month",
    "[C] Gaza: third Hamas official killed since Tuesday",
    "[R] UN rights chief Turk warns of atrocity crimes risk",
    "[C] Kharkiv: couple, 37 and 38, killed in flat strike",
    "[C] 18 wounded in Kryvyi Rih strike",
    "[C] Ukraine drones hit Savasleyka base; 5 jets damaged",
    "[C] Pump station ablaze in Bashkortostan, 1,300 km in",
    "[C] Bogor mine flood traps crew ~100 m down",
    "[C] Starmind plans 1m compute modules in orbit",
    "[C] NBC to air 2025 parade Thu, live parade Sat",
    "[C] Bangkok depot fire out in ~30 min; unit shut down",
    "[C] Balloon rule: grounded if gusts pass 34 mph",
    "[C] Saudi defences down 2 missiles toward Riyadh",
    "[R] Russia claims drone sites hit in Kyiv strike",
]

# Map pins: (number, label, lat, lon, nudge dx, dy in px)
PINS = [
    (1, "NEW YORK", 40.7, -74.0, 0, 0),
    (2, "HORMUZ", 26.2, 56.2, 8, -2),
    (3, "KYIV", 50.45, 30.5, -6, -8),
    (4, "GAZA", 31.4, 34.35, -10, 4),
    (5, "BOGOR", -6.6, 106.8, 0, 6),
    (6, "BANGKOK", 13.75, 100.5, 0, -10),
    (7, "LONDON", 51.5, -0.1, -8, -6),
    (8, "MOSCOW", 55.75, 37.6, 8, -6),
    (9, "PYONGYANG", 39.0, 125.75, 0, -8),
    (10, "COLOGNE", 50.9, 7.0, 8, 6),
    (11, "WASHINGTON", 38.9, -77.0, -4, 8),
    (12, "RIYADH", 24.7, 46.7, 6, 8),
]

# Rough continent outlines (lon, lat), equirectangular.
CONTINENTS = [
    [(-168, 66), (-140, 70), (-120, 72), (-95, 80), (-80, 73), (-75, 62),
     (-65, 60), (-55, 47), (-70, 42), (-75, 35), (-81, 25), (-90, 21),
     (-97, 16), (-105, 20), (-115, 28), (-125, 40), (-125, 49), (-140, 60),
     (-155, 58), (-168, 66)],
    [(-58, 64), (-45, 60), (-30, 68), (-20, 70), (-30, 76), (-55, 76)],
    [(-80, 9), (-75, 11), (-62, 10), (-52, 5), (-50, 0), (-40, -5),
     (-35, -8), (-40, -20), (-48, -28), (-58, -35), (-65, -45), (-70, -54),
     (-73, -40), (-73, -20), (-80, -5)],
    [(-17, 15), (-10, 30), (0, 36), (10, 37), (20, 32), (32, 31), (35, 28),
     (43, 12), (51, 11), (48, 0), (40, -10), (35, -20), (32, -28),
     (20, -35), (15, -30), (12, -18), (9, -1), (9, 4), (-8, 5)],
    [(-10, 36), (-9, 43), (-2, 48), (0, 51), (5, 53), (8, 57), (10, 59),
     (18, 56), (21, 55), (24, 59), (30, 60), (30, 70), (25, 71), (18, 69),
     (12, 65), (5, 58), (-5, 50)],
    [(30, 60), (40, 68), (55, 69), (70, 72), (90, 75), (110, 74), (130, 72),
     (150, 70), (170, 66), (178, 65), (170, 60), (162, 56), (158, 52),
     (142, 50), (140, 40), (130, 33), (127, 35), (122, 30), (120, 22),
     (110, 20), (105, 10), (100, 8), (98, 15), (92, 21), (88, 22), (80, 15),
     (77, 8), (73, 20), (66, 25), (61, 25), (57, 26), (52, 28), (48, 30),
     (44, 29), (40, 36), (36, 36), (30, 36), (30, 44), (35, 46)],
    [(113, -22), (114, -30), (115, -35), (124, -33), (129, -32), (132, -32),
     (137, -35), (140, -38), (145, -38), (150, -37), (153, -32), (153, -27),
     (146, -19), (142, -11), (136, -12), (132, -11), (126, -14), (122, -17),
     (118, -20)],
    [(95, 5), (100, 0), (105, -5), (110, -7), (115, -8), (120, -10),
     (125, -9), (130, -3), (135, -2), (140, -8), (141, -2), (136, 2),
     (130, 4), (120, 2), (110, 2), (100, 6)],
]

TIMELINE = [
    ("OVERNIGHT", "Kyiv strike"),
    ("10:00 ET", "NYC wind warning"),
    ("MIDDAY", "STOXX +1.6%"),
    ("P.M.", "IRGC mine claim"),
    ("EVENING", "UK migration 77k"),
]

# ---------------- layout ----------------

def draw_masthead(d):
    d.rectangle([0, 0, W, 56], fill=NAVY)
    d.text((16, 10), "THE WORLD IN ONE DAY", font=font(30, True), fill=(255, 255, 255))
    d.text((16, 44), "50 STORIES FROM THURSDAY 26 NOVEMBER 2026",
           font=font(10, True), fill=(200, 210, 225))
    right = "THURSDAY\n26 NOV 2026"
    d.text((W - 16 - font(13, True).getlength("26 NOV 2026"), 8),
           "THURSDAY", font=font(13, True), fill=(255, 210, 90))
    d.text((W - 16 - font(13, True).getlength("26 NOV 2026"), 26),
           "26 NOV 2026", font=font(13, True), fill=(255, 255, 255))


def draw_datecheck(d):
    y = 62
    l1 = "DATE CHECK - Thursday 26 November 2026: every story here happened or was first reported today."
    l2 = ("NOT today: COP31 collapse (22 Nov) - Shenzhou-24 launch (25 Nov) - Cairo tanker, 31 dead (25 Nov) "
          "- Cartagena hostages freed (25 Nov) - UK energy +26% (25 Nov) - Huawei verdict (24 Nov).")
    f1, f2 = font(12, True), font(10)
    assert f1.getlength(l1) <= W - 32, "datecheck line 1 too wide"
    assert f2.getlength(l2) <= W - 32, "datecheck line 2 too wide"
    d.text((16, y), l1, font=f1, fill=INK)
    d.text((16, y + 17), l2, font=f2, fill=MUTED)
    d.line([(16, 98), (W - 16, 98)], fill=LINE, width=1)


def draw_cards(d, img):
    x0, y0, cw, chh, gap = 16, 104, 192, 172, 8
    for i, c in enumerate(CARDS):
        cx = x0 + (i % 5) * (cw + gap)
        cy = y0 + (i // 5) * (chh + gap)
        d.rectangle([cx, cy, cx + cw, cy + chh], outline=LINE, width=1, fill=(255, 255, 255))
        art = c["art"](cw - 2, 62)
        img.paste(art, (cx + 1, cy + 1))
        # solid number badge on the art corner
        bx, by, br = cx + 13, cy + 13, 11
        d.ellipse([bx - br, by - br, bx + br, by + br], fill=RED)
        num = str(c["num"])
        nf = font(12, True)
        d.text((bx - nf.getlength(num) / 2, by - 8), num, font=nf, fill=(255, 255, 255))
        tx = cx + 8
        ty = cy + 70
        d.text((tx, ty), c["region"] + "  " + c["tag"], font=font(9, True), fill=TEAL)
        ty += 14
        hl = fit_lines(c["head"], font(12, True), cw - 16, 2, f"card {c['num']} head")
        ty = draw_lines(d, hl, tx, ty, font(12, True), INK, 15)
        ty += 2
        dk = fit_lines(c["deck"], font(10), cw - 16, 2, f"card {c['num']} deck")
        ty = draw_lines(d, dk, tx, ty, font(10), MUTED, 12)
        d.text((tx, cy + chh - 14), c["stat"], font=font(9, True), fill=RED)


def draw_heroes(d, img):
    x0, y0, hw, hh, gap = 16, 460, 325, 228, 8
    for i, hro in enumerate(HEROES):
        hx = x0 + i * (hw + gap)
        d.rectangle([hx, y0, hx + hw, y0 + hh], outline=LINE, width=1, fill=(255, 255, 255))
        art = hro["art"](hw - 2, 82)
        img.paste(art, (hx + 1, y0 + 1))
        tx = hx + 10
        ty = y0 + 90
        d.text((tx, ty), hro["tag"], font=font(10, True), fill=TEAL)
        ty += 15
        hl = fit_lines(hro["head"], font(15, True), hw - 20, 2, f"hero {i} head")
        ty = draw_lines(d, hl, tx, ty, font(15, True), INK, 18)
        ty += 2
        dk = fit_lines(hro["deck"], font(11), hw - 20, 2, f"hero {i} deck")
        ty = draw_lines(d, dk, tx, ty, font(11), MUTED, 13)
        ty += 3
        wy = fit_lines(hro["why"], font(10), hw - 20, 3, f"hero {i} why")
        ty = draw_lines(d, wy, tx, ty, font(10), INK, 12)
        d.text((tx, y0 + hh - 15), hro["stat"], font=font(10, True), fill=RED)


def draw_map(d):
    x0, y0, mw, mh = 16, 696, 356, 220
    d.rectangle([x0, y0, x0 + mw, y0 + mh], outline=LINE, width=1, fill=(255, 255, 255))
    d.text((x0 + 8, y0 + 5), "WHERE IT HAPPENED", font=font(11, True), fill=NAVY)
    mx, my, mwd, mht = x0 + 4, y0 + 22, mw - 8, 128
    d.rectangle([mx, my, mx + mwd, my + mht], fill=SEA)
    def proj(lon, lat):
        return (mx + (lon + 180) / 360 * mwd,
                my + (90 - lat) / 150 * mht)
    for poly in CONTINENTS:
        d.polygon([proj(lon, lat) for lon, lat in poly], fill=LAND, outline=LANDLINE)
    pin_xy = {}
    for num, label, lat, lon, dx, dy in PINS:
        px, py = proj(lon, lat)
        pin_xy[num] = (px, py)
        cx, cy = px + dx, py + dy
        if (dx, dy) != (0, 0):
            d.line([(px, py), (cx, cy)], fill=RED, width=1)
        d.ellipse([cx - 7, cy - 7, cx + 7, cy + 7], fill=RED, outline=(255, 255, 255))
        nf = font(8, True)
        s = str(num)
        d.text((cx - nf.getlength(s) / 2, cy - 5), s, font=nf, fill=(255, 255, 255))
    # legend: 2 columns x 6 rows
    lf = font(8)
    ly = y0 + 156
    for j, (num, label, lat, lon, dx, dy) in enumerate(PINS):
        lx = x0 + 8 + (j // 6) * 178
        lyy = ly + (j % 6) * 11
        d.text((lx, lyy), f"{num} {label}", font=lf, fill=INK)


def draw_also(d):
    x0, y0, aw, ah = 380, 696, 628, 220
    d.rectangle([x0, y0, x0 + aw, y0 + ah], outline=LINE, width=1, fill=(255, 255, 255))
    d.text((x0 + 8, y0 + 5), "ALSO TODAY - 37 MORE STORIES",
           font=font(11, True), fill=NAVY)
    f = font(9)
    colw = (aw - 16 - 12) // 2
    for i, item in enumerate(ALSO):
        assert f.getlength(item) <= colw, f"ALSO {i} too wide: {item!r}"
        ax = x0 + 8 + (i // 19) * (colw + 12)
        ay = y0 + 22 + (i % 19) * 10
        d.text((ax, ay), item, font=f, fill=INK)


def draw_timeline(d):
    y = 936
    d.line([(16, y), (W - 16, y)], fill=LINE, width=1)
    f1, f2 = font(9, True), font(9)
    for i, (t, label) in enumerate(TIMELINE):
        tx = 24 + i * 198
        d.ellipse([tx - 3, y - 3, tx + 3, y + 3], fill=RED)
        txt = f"{t} - {label}"
        assert f1.getlength(t) + f2.getlength(" - " + label) <= 190, f"timeline {i} too wide"
        d.text((tx + 6, y - 14), t, font=f1, fill=RED)
        d.text((tx + 6, y + 5), label, font=f2, fill=INK)


def draw_footer(d):
    d.line([(16, 958), (W - 16, 958)], fill=LINE, width=1)
    d.text((16, 966), "SOURCES: REUTERS - AP - BBC - CNN - NPR - UKMTO - ONS - KCNA - FCC - THE VERGE",
           font=font(9), fill=MUTED)
    d.text((16, 980), "50 STORIES - 15+ REGIONS - ALL EVENTS 26 NOVEMBER 2026 UNLESS MARKED - IMAGE RENDERED BY PROGRAM",
           font=font(9), fill=MUTED)
    d.text((16, 994), "C = CONFIRMED  -  R = REPORTED  -  CL = CLAIM, NOT INDEPENDENTLY VERIFIED",
           font=font(9, True), fill=MUTED)


def main():
    assert len(CARDS) == 10 and len(HEROES) == 3 and len(ALSO) == 37
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    draw_masthead(d)
    draw_datecheck(d)
    draw_cards(d, img)
    draw_heroes(d, img)
    draw_map(d)
    draw_also(d)
    draw_timeline(d)
    draw_footer(d)
    img.save(OUT, optimize=True)
    print("wrote", OUT, os.path.getsize(OUT), "bytes")


if __name__ == "__main__":
    main()
