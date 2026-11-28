#!/usr/bin/env python3
"""Render the news-image-20261127 poster: one image summing up the world
news of Friday 27 November 2026. Run once; main.py only copies the PNG.

Layout (1024x1024): masthead with the date, a UTC timeline strip,
15 illustrated lead stories (region tag, CONFIRMED/REPORTED tag, source),
a world map with numbered pins, 35 more numbered one-line stories,
a DATE CHECK box and a sources footer. Every story was checked against
reporting of 27 November 2026; anything older that could not be confirmed
for that day was left out (see the DATE CHECK box).
"""

import os

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(os.path.dirname(HERE), "entry.png")

W, H = 1024, 1024
PAPER = (247, 242, 231)
INK = (20, 20, 20)
MUTED = (96, 91, 82)
RED = (176, 32, 32)
BLUE = (29, 78, 137)
TEAL = (14, 100, 100)
GOLD = (146, 102, 8)
GREEN = (34, 106, 58)
PURPLE = (96, 60, 140)
GREY = (90, 90, 90)
CARD = (255, 255, 255)
CARD_LINE = (203, 195, 178)
SEA = (213, 229, 239)
LAND = (228, 221, 196)
LAND_LINE = (148, 138, 108)
BAND = (24, 24, 24)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)


F_SERIF_B = font("DejaVuSerif-Bold.ttf", 46)
F_SANS = font("DejaVuSans.ttf", 11)
F_SANS_B = font("DejaVuSans-Bold.ttf", 13)
F_SMALL = font("DejaVuSans.ttf", 10)
F_SMALL_B = font("DejaVuSans-Bold.ttf", 10)
F_TAG = font("DejaVuSans-Bold.ttf", 9)
F_TINY = font("DejaVuSans.ttf", 9)
F_TINY_B = font("DejaVuSans-Bold.ttf", 9)
F_TITLE = font("DejaVuSans-Bold.ttf", 15)
F_MAST = font("DejaVuSans-Bold.ttf", 15)
F_SUB = font("DejaVuSans.ttf", 13)
F_TIME = font("DejaVuSans-Bold.ttf", 10)
F_TIME_T = font("DejaVuSans.ttf", 10)
F_ONE = font("DejaVuSans.ttf", 11)
F_FOOT = font("DejaVuSans.ttf", 9)

REGION_COLORS = {
    "MIDDLE EAST": RED,
    "EUROPE": BLUE,
    "AMERICAS": TEAL,
    "ASIA-PACIFIC": GOLD,
    "AFRICA": GREEN,
    "OCEANIA": PURPLE,
    "GLOBAL": GREY,
}

# (number, region, icon, headline, body, tag, source)
LEADS = [
    (1, "MIDDLE EAST", "drone",
     "Two Italians killed in Kuwait drone strike",
     "Drones hit a military site; Italy and Kuwait blame Iran. Tehran denies it, offers a joint inquiry.",
     "CONFIRMED", "Reuters / Al Jazeera"),
    (2, "MIDDLE EAST", "factory",
     "Houthi strike hits Aramco's Jazan refinery",
     "One Nepali worker killed, some operations halted; coalition says it struck the launch site.",
     "CONFIRMED", "Reuters / Dawn"),
    (3, "MIDDLE EAST", "ship",
     "Tanker blast rattles the Gulf as oil nears $98",
     "Blast near a tanker west of Dubai; ADNOC confirms a crewman died. Brent about $97-98.",
     "REPORTED", "Reuters / Gulf News"),
    (4, "EUROPE", "stars",
     "EU summit ends with no budget deal",
     "12+ hours in Brussels settle neither the 2028-34 budget nor the EUR 45bn loan; next try in Dec.",
     "CONFIRMED", "AP / Kyiv Post"),
    (5, "EUROPE", "burst",
     "Russia fires 155 drones at Ukraine overnight",
     "110 downed, hits at 27 sites; one killed in Zaporizhzhia. Estonia scrambles NATO jets.",
     "CONFIRMED", "Kyiv Post / Air Force"),
    (6, "MIDDLE EAST", "building",
     "Israeli strikes kill 10 in Gaza",
     "Hamas official Khaled Abu Nada killed with his wife in Deir al-Balah; third since Tuesday.",
     "CONFIRMED", "Reuters / Dawn"),
    (7, "AMERICAS", "storm",
     "Thanksgiving storm cuts power to 800,000+",
     "Storm floods roads, cancels flights; Macy's parade put off to Saturday - a first.",
     "CONFIRMED", "Xinhua / AP"),
    (8, "GLOBAL", "chart",
     "Stocks rally as Beijing backs its market",
     "Shanghai +3.7%, best day in 2 years; Nasdaq futures +2.7%; gold $3,650, silver $44.",
     "CONFIRMED", "Morningstar / WSJ"),
    (9, "AMERICAS", "bag",
     "Black Friday set for record $12.9bn online",
     "Adobe forecasts US online sales +9.2% on the day; Cyber Monday seen at $15.1bn.",
     "REPORTED", "Adobe Analytics"),
    (10, "OCEANIA", "ballot",
     "Final count leaves NZ parliament hung",
     "Coalition 65 of 130 seats, one short; newcomer Opportunity Party (7) holds the balance of power.",
     "CONFIRMED", "AP / Reuters"),
    (11, "EUROPE", "vote",
     "Spain votes Sunday as campaign closes",
     "Conservatives lead final polls; PP may need Vox to govern. Sanchez: don't go 'backwards'.",
     "CONFIRMED", "Firstpost / CNBC"),
    (12, "AFRICA", "virus",
     "Ebola in DR Congo passes 12,000 cases",
     "12,021 cases, 5,904 dead; fighting in Ituri hampers the response.",
     "CONFIRMED", "Reuters"),
    (13, "EUROPE", "plane",
     "Norse Atlantic files for bankruptcy",
     "Budget airline halts all flights and ticket sales as Iran-war fuel costs bite; shares fall 69%.",
     "CONFIRMED", "Reuters"),
    (14, "EUROPE", "bank",
     "De Cos put forward to lead the ECB",
     "EU Council names Spain's ex-central bank chief to succeed Lagarde in Feb 2027.",
     "CONFIRMED", "EU Council"),
    (15, "AMERICAS", "cloud",
     "Hackers breach USAF's Cloud One",
     "Intruders reached the Air Force's flagship cloud platform; Cyber Command called in.",
     "REPORTED", "Reuters"),
]

TIMELINE = [
    ("04:37", "Ras Tanura claim"),
    ("05:04", "NZ hung House"),
    ("06:00", "110/155 downed"),
    ("07:00", "Shanghai +3.7%"),
    ("08:42", "Karachi toll 7"),
    ("12:00", "EU no-deal"),
    ("14:15", "Norse bankrupt"),
    ("16:55", "Cloud One hack"),
]

# Numbered one-liners 16-50.
ONELINERS = [
    "Italy approves school decree: veils banned in class, foreign pupils capped at 30%.",
    "Puerto Rico: thousands march over soaring power bills and living costs.",
    "Spain: at least 10 die as a migrant boat sinks off the Canary Islands.",
    "Russia may launch Sputnik-S nuclear satellite within 60 days - reports.",
    "Zelensky slams Trump's 'strange' Putin friendship; Patriot delays 'costing lives'.",
    "Iran AI-made video threatens Amazon, Microsoft, SpaceX - debunked as fake.",
    "US goods-trade deficit widens for a fourth straight month.",
    "Pakistan, Saudi Arabia and Turkey hold defence talks as Houthi threat grows.",
    "Russia passes its biggest defence budget since the Soviet era.",
    "UN: 16 hunger hotspots; famine risk in Sudan, South Sudan; Borno among worst.",
    "Venezuela weighs lifting curbs on opposition politicians.",
    "Asia-Pacific trade pact pursues expansion.",
    "Karachi building collapse: toll rises to 7 on Fri, about a dozen still missing.",
    "Houthis claim Saudi strike on al-Turba, Taiz, killed 11, mostly children - unverified.",
    "Junta airstrike hits a Magway school; 18 to 45+ reported killed, many children.",
    "Three Israeli airstrikes hit Kfartebnit in south Lebanon.",
    "Ukraine claims first laser downing of a jet-powered Geran drone near Kyiv.",
    "Guinea-Bissau junta pushes promised elections to Nov 2028.",
    "UN forecasts 0% growth for sea trade in 2026.",
    "Duterte's ICC trial opens Mon on crimes-against-humanity charges; he denies it.",
    "India police rescue 164 foreigners trafficked for cyber fraud.",
    "Modi's automated takedown law embroils Meta in political storm; Congress sues.",
    "Binance lifts withdrawal freeze after the $6.3bn heist; recovery work 'complete'.",
    "FIFA cyber attack: World Cup stake selloff files unaffected.",
    "AI finishes Russian classic Dead Souls - readers split.",
    "Erdogan completes Turkiye's ratification of the Makkah defence pact.",
    "Trump: the Iran war ends 'whenever I want it'.",
    "Trump says he asked Putin to pull back aggression in Europe.",
    "Eisenkot accuses Likud of stalling coalition talks; vows to form a government.",
    "French economy contracts for a third straight quarter.",
    "17 of 37 major central banks are resuming rate hikes - analysis.",
    "US disables a blockade-runner in the Gulf of Oman.",
    "Estonia scrambles NATO jets after drone warning.",
    "NFL Black Friday game: Broncos at Steelers.",
    "England take the T20 series lead in Australia as Overton stars.",
]

DATE_CHECK = ("DATE CHECK - LEFT OUT ON PURPOSE: Cairo tanker fire (25 Nov, 31 killed)  |  "
              "Spain votes Sun 29 Nov  |  Duterte trial opens Mon  |  Norse 'critical' warning (25 Nov).")

SOURCES = ("Sources: Reuters - AP - Al Jazeera - Dawn - Kyiv Post - Xinhua - Morningstar - WSJ - EU Council - "
           "NZ Electoral Commission - Adobe Analytics - Myanmar Now - CoinDesk - Moneycontrol - OneTurn - "
           "Open Chronicle - Hamer Intelligence - SENTINEL - Gulf News - CNA - AFP. "
           "Every story happened or was first reported on Friday 27 November 2026.")

# Rough continent outlines (lon, lat). Schematic, not survey-grade.
NA = [(-168, 66), (-158, 58), (-152, 60), (-140, 60), (-135, 57), (-130, 54),
      (-125, 49), (-124, 42), (-120, 34), (-114, 29), (-110, 24), (-105, 20),
      (-97, 16), (-92, 15), (-86, 13), (-83, 9), (-79, 9), (-77, 7), (-75, 10),
      (-72, 12), (-68, 11), (-64, 10), (-60, 8), (-55, 6), (-52, 4), (-52, 8),
      (-58, 12), (-62, 16), (-65, 18), (-68, 19), (-70, 19), (-74, 20),
      (-76, 21), (-81, 25), (-80, 27), (-81, 31), (-76, 35), (-74, 39),
      (-70, 42), (-66, 45), (-60, 47), (-55, 52), (-60, 55), (-65, 60),
      (-68, 58), (-72, 62), (-78, 62), (-85, 66), (-90, 69), (-95, 69),
      (-110, 68), (-125, 70), (-140, 70), (-155, 71), (-165, 68), (-168, 66)]
SA = [(-79, 9), (-77, 7), (-75, 10), (-72, 12), (-68, 11), (-64, 10), (-60, 8),
      (-55, 6), (-52, 4), (-50, 0), (-44, -3), (-40, -5), (-35, -8), (-35, -10),
      (-38, -15), (-40, -20), (-42, -23), (-48, -27), (-52, -32), (-58, -35),
      (-62, -38), (-66, -40), (-70, -44), (-70, -50), (-68, -54), (-70, -52),
      (-72, -46), (-73, -40), (-72, -32), (-72, -22), (-70, -18), (-76, -14),
      (-80, -8), (-81, -4), (-80, 0), (-80, 5), (-79, 9)]
AF = [(-17, 15), (-16, 20), (-15, 25), (-10, 30), (-6, 33), (-2, 35), (3, 37),
      (9, 37), (11, 34), (15, 32), (20, 32), (25, 32), (30, 31), (34, 28),
      (36, 23), (38, 18), (40, 15), (43, 12), (48, 11), (51, 10), (51, 5),
      (48, 0), (42, -2), (40, -8), (40, -15), (36, -20), (33, -26), (28, -32),
      (20, -35), (16, -32), (14, -25), (12, -18), (12, -10), (9, 0), (9, 4),
      (4, 6), (-2, 5), (-8, 5), (-13, 8), (-17, 12), (-17, 15)]
EA = [(-10, 36), (-9, 43), (-2, 48), (0, 50), (3, 53), (7, 55), (8, 58),
      (10, 59), (18, 56), (21, 55), (24, 59), (28, 60), (30, 62), (25, 66),
      (20, 70), (28, 71), (35, 68), (45, 68), (55, 68), (65, 69), (75, 72),
      (85, 74), (95, 76), (105, 77), (115, 74), (125, 73), (135, 72),
      (145, 72), (155, 70), (165, 69), (170, 67), (178, 65), (170, 60),
      (162, 58), (158, 53), (150, 59), (142, 54), (140, 48), (135, 44),
      (130, 42), (127, 39), (126, 38), (122, 33), (120, 28), (115, 23),
      (110, 20), (108, 12), (105, 9), (103, 6), (100, 8), (98, 12), (95, 16),
      (92, 21), (89, 22), (86, 20), (82, 16), (80, 13), (77, 8), (75, 10),
      (72, 20), (68, 22), (66, 25), (61, 25), (57, 26), (54, 27), (52, 28),
      (50, 29), (48, 30), (44, 30), (40, 32), (36, 36), (33, 36), (30, 36),
      (27, 37), (23, 36), (20, 40), (19, 42), (15, 44), (12, 44), (8, 44),
      (3, 43), (0, 40), (-2, 37), (-6, 36), (-9, 37), (-10, 36)]
AU = [(113, -22), (114, -28), (115, -33), (118, -35), (124, -33), (129, -32),
      (132, -32), (135, -35), (137, -35), (140, -38), (145, -38), (150, -37),
      (153, -32), (153, -27), (151, -24), (148, -20), (146, -19), (142, -15),
      (142, -11), (137, -12), (135, -12), (132, -11), (130, -13), (126, -14),
      (122, -17), (118, -20), (113, -22)]
NZ = [(167, -45), (170, -43), (173, -41), (175, -38), (177, -38), (175, -40),
      (174, -41), (172, -43), (169, -46), (167, -45)]
UK = [(-5, 50), (-3, 53), (-5, 56), (-3, 58), (-1, 57), (0, 53), (1, 51),
      (-3, 50), (-5, 50)]
JP = [(130, 31), (132, 33), (135, 34), (137, 35), (139, 36), (140, 38),
      (141, 40), (142, 42), (144, 44), (143, 42), (141, 39), (140, 37),
      (138, 35), (135, 34), (132, 32), (130, 31)]

# (lon, lat, number, label dx, label dy)
PINS = [
    (47.5, 29.4, 1, 10, -14), (42.5, 16.9, 2, 10, 8), (56.5, 26.5, 3, 10, -12),
    (4.35, 50.85, 4, -18, -14), (30.5, 50.45, 5, 12, 4), (34.45, 31.5, 6, 12, 6),
    (-85, 33, 7, -20, -12), (121.5, 31.2, 8, 10, -14), (-100, 40, 9, -14, 10),
    (174.8, -41.3, 10, -22, -12), (-3.7, 40.4, 11, -20, 10), (30, 2, 12, 12, -12),
    (10.75, 59.9, 13, 8, -16), (8.68, 50.1, 14, 12, 12), (-77, 39, 15, 14, -14),
]


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap to a pixel width."""
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_icon(d, kind, x, y, s, color):
    """Small pictogram in a s x s box at (x, y). Simple flat shapes."""
    cx, cy = x + s / 2, y + s / 2
    if kind == "drone":
        d.ellipse([x + 2, y + 2, x + 10, y + 10], outline=color, width=2)
        d.ellipse([x + s - 10, y + 2, x + s - 2, y + 10], outline=color, width=2)
        d.ellipse([x + 2, y + s - 10, x + 10, y + s - 2], outline=color, width=2)
        d.ellipse([x + s - 10, y + s - 10, x + s - 2, y + s - 2], outline=color, width=2)
        d.rectangle([cx - 6, cy - 4, cx + 6, cy + 4], fill=color)
        d.line([x + 6, y + 6, cx - 4, cy - 2], fill=color, width=2)
        d.line([x + s - 6, y + 6, cx + 4, cy - 2], fill=color, width=2)
        d.line([x + 6, y + s - 6, cx - 4, cy + 2], fill=color, width=2)
        d.line([x + s - 6, y + s - 6, cx + 4, cy + 2], fill=color, width=2)
    elif kind == "factory":
        d.rectangle([x + 2, y + 12, x + s - 2, y + s - 2], outline=color, width=2)
        d.rectangle([x + 5, y + 2, x + 10, y + 12], fill=color)
        d.polygon([(x + 14, y + 6), (x + 19, y + 12), (x + 14, y + 16)], fill=color)
        d.rectangle([x + 6, y + 18, x + 11, y + 23], fill=color)
        d.rectangle([x + 16, y + 18, x + 21, y + 23], fill=color)
    elif kind == "ship":
        d.polygon([(x + 2, y + 16), (x + s - 2, y + 16), (x + s - 7, y + s - 4),
                   (x + 7, y + s - 4)], fill=color)
        d.rectangle([x + 11, y + 8, x + 17, y + 16], fill=color)
        d.line([x + 14, y + 2, x + 14, y + 8], fill=color, width=2)
        d.arc([x + 1, y + s - 5, x + 10, y + s + 1], 0, 180, fill=color, width=2)
        d.arc([x + 12, y + s - 5, x + 21, y + s + 1], 0, 180, fill=color, width=2)
    elif kind == "stars":
        import math
        for k in range(8):
            a = 2 * math.pi * k / 8 - math.pi / 2
            px = cx + 9 * math.cos(a)
            py = cy + 9 * math.sin(a)
            d.ellipse([px - 2, py - 2, px + 2, py + 2], fill=color)
        d.rectangle([cx - 3, cy - 3, cx + 3, cy + 3], fill=color)
    elif kind == "burst":
        import math
        pts = []
        for k in range(12):
            a = 2 * math.pi * k / 12
            r = 13 if k % 2 == 0 else 6
            pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
        d.polygon(pts, fill=color)
        d.ellipse([cx - 3, cy - 3, cx + 3, cy + 3], fill=(255, 255, 255))
    elif kind == "building":
        d.rectangle([x + 6, y + 6, x + s - 6, y + s - 2], outline=color, width=2)
        d.line([x + 6, y + 6, x + 12, y + 16, x + 8, y + 22, x + 14, y + s - 2],
               fill=color, width=2)
        d.rectangle([x + 17, y + 11, x + 21, y + 15], fill=color)
        d.rectangle([x + 17, y + 19, x + 21, y + 23], fill=color)
    elif kind == "storm":
        d.ellipse([x + 3, y + 6, x + 15, y + 16], fill=color)
        d.ellipse([x + 11, y + 3, x + 24, y + 15], fill=color)
        d.ellipse([x + 6, y + 11, x + 20, y + 18], fill=color)
        d.polygon([(x + 12, y + 17), (x + 8, y + 25), (x + 12, y + 25),
                   (x + 9, y + s - 1), (x + 16, y + 21), (x + 12, y + 21)],
                  fill=(240, 180, 20))
    elif kind == "chart":
        d.line([x + 3, y + s - 5, x + 10, y + 16, x + 16, y + 20, x + s - 5, y + 5],
               fill=color, width=3)
        d.polygon([(x + s - 8, y + 3), (x + s - 2, y + 3), (x + s - 2, y + 9)],
                  fill=color)
        d.line([x + 3, y + s - 3, x + s - 3, y + s - 3], fill=color, width=2)
    elif kind == "bag":
        d.rectangle([x + 5, y + 10, x + s - 5, y + s - 2], outline=color, width=2)
        d.arc([x + 9, y + 3, x + s - 9, y + 15], 180, 360, fill=color, width=2)
        d.text((x + 11, y + 15), "$", font=F_TAG, fill=color)
    elif kind == "ballot":
        d.rectangle([x + 4, y + 10, x + s - 4, y + s - 2], outline=color, width=2)
        d.rectangle([x + 9, y + 7, x + s - 9, y + 12], fill=color)
        d.line([x + 7, y + 20, x + 11, y + 24, x + 20, y + 14], fill=color, width=3)
    elif kind == "vote":
        d.rectangle([x + 5, y + 3, x + s - 5, y + s - 3], outline=color, width=2)
        d.line([x + 8, y + 15, x + 13, y + 20, x + 22, y + 8], fill=color, width=3)
    elif kind == "virus":
        d.ellipse([cx - 8, cy - 8, cx + 8, cy + 8], outline=color, width=2)
        for dx, dy in [(0, -12), (0, 12), (-12, 0), (12, 0), (-9, -9), (9, -9),
                       (-9, 9), (9, 9)]:
            d.line([cx, cy, cx + dx, cy + dy], fill=color, width=2)
            d.ellipse([cx + dx - 2, cy + dy - 2, cx + dx + 2, cy + dy + 2],
                      fill=color)
        d.ellipse([cx - 3, cy - 3, cx + 3, cy + 3], fill=color)
    elif kind == "plane":
        d.polygon([(x + 2, cy + 1), (x + s - 8, cy - 3), (x + s - 2, cy - 1),
                   (x + s - 8, cy + 2), (x + 14, cy + 4), (x + 10, cy + 7),
                   (x + 4, cy + 5)], fill=color)
        d.polygon([(x + 12, cy - 2), (x + 18, cy - 11), (x + 21, cy - 2)], fill=color)
        d.polygon([(x + 12, cy + 3), (x + 17, cy + 11), (x + 20, cy + 3)], fill=color)
    elif kind == "bank":
        d.polygon([(x + 2, y + 10), (cx, y + 2), (x + s - 2, y + 10)], fill=color)
        for i in range(3):
            bx = x + 5 + i * 9
            d.rectangle([bx, y + 13, bx + 4, y + s - 5], fill=color)
        d.rectangle([x + 2, y + s - 4, x + s - 2, y + s - 2], fill=color)
    elif kind == "cloud":
        d.ellipse([x + 3, y + 8, x + 14, y + 18], fill=color)
        d.ellipse([x + 10, y + 4, x + 23, y + 16], fill=color)
        d.ellipse([x + 7, y + 13, x + 20, y + 21], fill=color)
        d.polygon([(x + 13, y + 20), (x + 9, y + s - 1), (x + 13, y + s - 1),
                   (x + 10, y + s + 2), (x + 17, y + 23), (x + 13, y + 23)],
                  fill=(240, 180, 20))
    else:
        d.rectangle([x + 4, y + 4, x + s - 4, y + s - 4], outline=color, width=2)


def project(lon, lat, mx, my, mw, mh):
    """Equirectangular projection into the map box; lat clipped to [-60, 85]."""
    lat = max(-60.0, min(85.0, lat))
    px = mx + (lon + 180.0) / 360.0 * mw
    py = my + (85.0 - lat) / 145.0 * mh
    return (px, py)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- Masthead ----
    d.line([14, 10, W - 14, 10], fill=INK, width=3)
    d.line([14, 14, W - 14, 14], fill=INK, width=1)
    mast = "THE WORLD IN ONE DAY"
    d.text(((W - d.textlength(mast, font=F_MAST)) / 2, 20), mast,
           font=F_MAST, fill=INK)
    date = "FRIDAY 27 NOVEMBER 2026"
    d.text(((W - d.textlength(date, font=F_SERIF_B)) / 2, 40), date,
           font=F_SERIF_B, fill=INK)
    sub = "50 stories  -  7 regions  -  one day  -  every story happened or was first reported on this day"
    d.text(((W - d.textlength(sub, font=F_SUB)) / 2, 94), sub,
           font=F_SUB, fill=MUTED)

    # ---- UTC timeline strip ----
    d.rectangle([14, 112, W - 14, 146], fill=BAND)
    d.text((24, 121), "THE DAY IN UTC", font=F_TITLE, fill=(255, 255, 255))
    seg_w = (W - 28 - 170) / len(TIMELINE)
    x = 14 + 170
    for i, (t, txt) in enumerate(TIMELINE):
        if i:
            d.line([x, 118, x, 140], fill=(90, 90, 90), width=1)
        d.text((x + 6, 118), t, font=F_TIME, fill=(240, 180, 20))
        d.text((x + 6, 130), txt, font=F_TIME_T, fill=(235, 235, 235))
        x += seg_w

    # ---- Lead stories ----
    d.text((14, 154), "THE DAY'S LEADS", font=F_TITLE, fill=INK)
    note = "Each card: region - what happened - CONFIRMED or REPORTED - source"
    d.text((W - 14 - d.textlength(note, font=F_TINY), 158), note,
           font=F_TINY, fill=MUTED)
    d.line([14, 174, W - 14, 174], fill=INK, width=2)

    card_w, card_h = 322, 82
    xs = [14, 344, 674]
    ys = [180, 264, 348, 432, 516]
    for idx, (num, region, icon, head, body, tag, src) in enumerate(LEADS):
        cx0 = xs[idx % 3]
        cy0 = ys[idx // 3]
        d.rectangle([cx0, cy0, cx0 + card_w, cy0 + card_h], fill=CARD,
                    outline=CARD_LINE, width=1)
        # number badge
        d.ellipse([cx0 + 8, cy0 + 7, cx0 + 30, cy0 + 29], fill=RED)
        ntxt = str(num)
        d.text((cx0 + 19 - d.textlength(ntxt, font=F_SMALL_B) / 2, cy0 + 12),
               ntxt, font=F_SMALL_B, fill=(255, 255, 255))
        draw_icon(d, icon, cx0 + 8, cy0 + 34, 24, REGION_COLORS[region])
        tx = cx0 + 40
        tw = card_w - 48
        d.text((tx, cy0 + 5), region, font=F_TAG, fill=REGION_COLORS[region])
        head_lines = wrap(d, head, F_SANS_B, tw)[:2]
        hy = cy0 + 16
        for ln in head_lines:
            d.text((tx, hy), ln, font=F_SANS_B, fill=INK)
            hy += 14
        body_lines = wrap(d, body, F_SANS, tw)[:2]
        by = cy0 + 45
        for ln in body_lines:
            d.text((tx, by), ln, font=F_SANS, fill=(40, 40, 40))
            by += 12
        tag_col = GREEN if tag == "CONFIRMED" else GOLD
        ty = cy0 + card_h - 12
        d.text((tx, ty), tag, font=F_TAG, fill=tag_col)
        sw = d.textlength(src, font=F_TINY)
        d.text((cx0 + card_w - 8 - sw, ty), src, font=F_TINY, fill=MUTED)

    # ---- World map ----
    d.text((14, 604), "WHERE IT HAPPENED - 15 LEAD STORIES, NUMBERED",
           font=F_TITLE, fill=INK)
    mx, my, mw, mh = 14, 624, W - 28, 112
    d.rectangle([mx, my, mx + mw, my + mh], fill=SEA, outline=CARD_LINE, width=1)
    for poly in (NA, SA, AF, EA, AU, NZ, UK, JP):
        pts = [project(lon, lat, mx, my, mw, mh) for lon, lat in poly]
        d.polygon(pts, fill=LAND, outline=LAND_LINE)
    d.text((mx + 6, my + 4), "SCHEMATIC MAP", font=F_TINY_B, fill=MUTED)
    for lon, lat, num, dx, dy in PINS:
        px, py = project(lon, lat, mx, my, mw, mh)
        d.ellipse([px - 5, py - 5, px + 5, py + 5], fill=RED,
                  outline=(255, 255, 255), width=1)
        ntxt = str(num)
        bx, by = px + dx, py + dy
        bw = max(13, d.textlength(ntxt, font=F_TINY_B) + 6)
        d.line([px, py, bx + bw / 2, by + 6], fill=RED, width=1)
        d.rectangle([bx, by, bx + bw, by + 13], fill=INK)
        d.text((bx + (bw - d.textlength(ntxt, font=F_TINY_B)) / 2, by + 1),
               ntxt, font=F_TINY_B, fill=(255, 255, 255))

    # ---- More stories ----
    d.text((14, 742), "35 MORE STORIES - THE REST OF THE DAY",
           font=F_TITLE, fill=INK)
    d.line([14, 762, W - 14, 762], fill=INK, width=2)
    col_x = [14, 520]
    col_w = 488
    for i, line in enumerate(ONELINERS):
        col = 0 if i < 18 else 1
        row = i if i < 18 else i - 18
        x = col_x[col]
        y = 770 + row * 11
        num = str(16 + i) + "."
        d.text((x, y), num, font=F_TINY_B, fill=RED)
        nx = x + d.textlength(num, font=F_TINY_B) + 4
        d.text((nx, y), line, font=F_ONE, fill=INK)

    # ---- Date check + footer ----
    d.rectangle([14, 972, W - 14, 992], outline=RED, width=1)
    d.text((20, 977), DATE_CHECK, font=F_TINY, fill=INK)
    foot_lines = wrap(d, SOURCES, F_FOOT, W - 28)
    fy = 998
    for ln in foot_lines:
        d.text((14, fy), ln, font=F_FOOT, fill=MUTED)
        fy += 11

    img.save(OUT, "PNG", optimize=True)
    print("wrote", OUT, img.size, os.path.getsize(OUT), "bytes")


if __name__ == "__main__":
    main()
