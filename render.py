"""Draw the 28 November editorial plate using original vector-style scenes."""

from functools import lru_cache
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

WIDTH = 1024
FONTS = Path("/System/Library/Fonts/Supplemental")
INK = "#142c2c"
PAPER = "#f5eee0"
CREAM = "#fff9ed"
GREEN = "#225c53"
RED = "#a33626"
GOLD = "#ffd681"
RULE = "#b3b4a1"

im = Image.new("RGB", (WIDTH, WIDTH), PAPER)
d = ImageDraw.Draw(im)


@lru_cache
def font(family, size):
    return ImageFont.truetype(str(FONTS / (family + ".ttf")), size)


def title(x, y, text, size, family="Arial Bold", fill=INK, limit=996):
    face = font(family, size)
    assert all(x + face.getlength(line) <= limit for line in text.splitlines()), text
    d.multiline_text((x, y), text, font=face, fill=fill, spacing=1)


def scene(index):
    """Create each conceptual illustration independently of the article type."""
    palettes = [
        ("#286459", "#87b69c"), ("#99604b", "#e7b37e"),
        ("#263951", "#7798a1"), ("#713d56", "#cc8792"),
        ("#345f76", "#86b8c0"), ("#225751", "#79aa82"),
    ]
    dark, light = palettes[index]
    panel = Image.new("RGB", (312, 104), dark)
    art = ImageDraw.Draw(panel)
    art.ellipse((217, -45, 355, 93), fill=light)
    art.ellipse((229, -33, 343, 81), outline=CREAM, width=1)
    for step in range(5):
        y = 74 + 7 * step
        art.line((0, y, 312, y), fill=light, width=1)

    if index == 0:  # Ballot dropping into a ballot box
        art.polygon([(94, 53), (224, 53), (244, 68), (72, 68)], fill=CREAM)
        art.rectangle((72, 68, 244, 104), fill="#193a38")
        art.line((118, 60, 197, 60), fill=INK, width=4)
        art.polygon([(119, 26), (163, 5), (188, 46), (145, 64)], fill=GOLD)
        art.line([(141, 36), (150, 39), (160, 23)], fill=GREEN, width=4)
        art.arc((26, 17, 90, 90), 210, 355, fill=CREAM, width=2)
    elif index == 1:  # Hills and school windows, no reconstruction of the blast
        art.polygon([(0, 59), (67, 23), (129, 65), (196, 29), (312, 67), (312, 104), (0, 104)], fill="#70483a")
        art.rectangle((102, 52, 232, 104), fill=CREAM)
        art.polygon([(88, 54), (167, 21), (244, 54)], fill="#522e2d")
        for x in (114, 141, 192, 216):
            art.rectangle((x, 65, x + 12, 81), fill="#99604b")
        art.rectangle((158, 65, 180, 104), fill="#674a41")
        art.line((37, 85, 81, 85), fill=GOLD, width=3)
    elif index == 2:  # Night skyline and an abstract flight trace
        for x, w, h in ((2, 36, 23), (44, 43, 39), (92, 30, 28), (128, 53, 44),
                        (185, 30, 28), (220, 31, 37), (257, 51, 25)):
            art.rectangle((x, 104-h, x+w, 104), fill="#14283a")
            for window in range(x + 7, x + w - 3, 10):
                art.rectangle((window, 112-h, window+3, 115-h), fill=GOLD)
        art.arc((28, 1, 265, 110), 188, 313, fill=CREAM, width=2)
        art.polygon([(181, 23), (216, 12), (204, 37), (200, 26)], fill=GOLD)
    elif index == 3:  # Wedding canopy and lanterns
        art.line((32, 19, 258, 42), fill=CREAM, width=2)
        for x, y in ((44, 21), (68, 24), (221, 37), (245, 40)):
            art.ellipse((x, y, x+10, y+14), fill=GOLD)
        art.polygon([(75, 53), (153, 15), (235, 53)], fill=CREAM)
        art.polygon([(75, 53), (113, 53), (94, 104), (75, 104)], fill="#d49eaa")
        art.polygon([(197, 53), (235, 53), (235, 104), (215, 104)], fill="#d49eaa")
        art.line((116, 91, 191, 91), fill=GOLD, width=4)
        art.ellipse((141, 67, 153, 79), fill=CREAM)
        art.ellipse((159, 67, 171, 79), fill=CREAM)
    elif index == 4:  # Parliament silhouette and electoral shift
        art.rectangle((60, 83, 252, 104), fill="#223c56")
        art.polygon([(62, 83), (153, 44), (251, 83)], fill=CREAM)
        art.rectangle((141, 31, 168, 51), fill=CREAM)
        art.polygon([(140, 33), (155, 13), (170, 33)], fill=GOLD)
        for x in (79, 113, 146, 181, 216):
            art.rectangle((x, 82, x+7, 103), fill=CREAM)
        art.line([(28, 59), (49, 47), (69, 51), (92, 31)], fill=GOLD, width=3)
    else:  # Abstract stadium seen from above
        art.rounded_rectangle((50, 10, 259, 104), 37, fill="#1d3933", outline=CREAM, width=3)
        art.rounded_rectangle((65, 21, 244, 95), 25, outline="#c5cc9d", width=2)
        art.rectangle((108, 30, 203, 87), fill="#71a26d", outline=CREAM, width=2)
        art.line((155, 30, 155, 87), fill=CREAM, width=2)
        art.ellipse((144, 48, 166, 70), outline=CREAM, width=2)
        art.ellipse((166, 62, 178, 74), fill=GOLD)
    return panel


def small_scene(index):
    colors = ["#4c766a", "#345b74", "#936747", "#725b79", "#345a80", "#527962", "#886048"]
    tile = Image.new("RGB", (130, 55), colors[index])
    art = ImageDraw.Draw(tile)
    art.ellipse((93, -19, 143, 31), fill="#c6aa78")
    art.line((0, 46, 130, 46), fill=CREAM)
    if index == 0:  # Retail parcel
        art.polygon([(36, 20), (65, 10), (94, 20), (94, 42), (64, 50), (36, 40)], fill=GOLD)
        art.line([(36, 20), (64, 29), (94, 20)], fill=INK, width=2)
        art.line((64, 29, 64, 48), fill=INK, width=2)
    elif index == 1:  # Offshore earthquake
        for y in (22, 33, 43):
            art.arc((14, y-9, 103, y+8), 0, 180, fill=CREAM, width=2)
        art.line([(16, 19), (41, 19), (48, 9), (54, 30), (64, 14), (71, 19), (103, 19)], fill=GOLD, width=2)
    elif index == 2:  # Scales for the tribunal
        art.line((65, 9, 65, 45), fill=CREAM, width=3)
        art.line((36, 17, 94, 17), fill=CREAM, width=2)
        art.line((52, 45, 78, 45), fill=GOLD, width=5)
        for x in (36, 94):
            art.line([(x-10, 34), (x, 17), (x+10, 34)], fill=CREAM, width=2)
            art.pieslice((x-11, 26, x+11, 44), 0, 180, fill=GOLD)
    elif index == 3:  # Parade balloons above the avenue
        for x, y, radius in ((30, 21, 13), (63, 16, 15), (89, 26, 10)):
            art.ellipse((x-radius, y-radius, x+radius, y+radius), fill=GOLD if x == 63 else CREAM)
            art.line((x, y+radius, x-3, 51), fill=CREAM)
    elif index == 4:  # Orbiting spacecraft
        art.arc((13, 1, 117, 50), 20, 340, fill=CREAM)
        for x in (29, 77):
            art.rectangle((x, 20, x+24, 34), fill="#84accc", outline=CREAM)
            art.line((x+12, 20, x+12, 34), fill=CREAM)
        art.rectangle((52, 23, 78, 31), fill=GOLD)
        art.line((65, 15, 65, 39), fill=CREAM, width=2)
    elif index == 5:  # Funeral wreath
        art.ellipse((48, 10, 82, 44), outline=CREAM, width=3)
        for x, y in ((49, 16), (55, 10), (73, 10), (80, 17), (78, 35), (52, 35)):
            art.ellipse((x-3, y-3, x+4, y+4), fill=GOLD)
        art.polygon([(62, 37), (70, 38), (75, 51), (64, 46), (55, 51)], fill=GOLD)
    else:  # Rally placards
        for x, y in ((28, 16), (58, 8), (90, 20)):
            art.line((x+10, y+10, x+10, 51), fill=CREAM, width=2)
            art.rectangle((x, y, x+21, y+13), fill=GOLD)
            art.line((x+3, y+5, x+17, y+5), fill=INK)
    return tile


featured = [
    ("US / REUTERS", "Online retail\nhits $13.1bn"),
    ("CALIFORNIA / USGS", "M5 quake off\nLos Angeles"),
    ("FALKLANDS / ITLOS", "Tribunal rejects\noil halt bid"),
    ("NEW YORK / AP", "100th Macy’s\nparade goes ahead"),
    ("CHINA / XINHUA", "Tiangong crews\nhand over"),
    ("S. AFRICA / GOVZA", "State funeral for\nMlambo-Ngcuka"),
    ("ALBANIA / AP", "Police clash with\nTirana protesters"),
]


cards = [
    ("TAIWAN / ELECTIONS", "KMT keeps Taipei", "DPP wins back Taichung.\nThe six biggest cities split 3–3.", "REUTERS / CNA"),
    ("AFGHANISTAN / KUNAR", "Blast beside school", "Officials report 10 dead and 110\nhurt, most of them children.", "AP / PAJHWOK"),
    ("UKRAINE / WAR", "Drones kill civilians", "Officials report at least 10 dead.\nMoscow claims 1,246 interceptions.", "AP / REUTERS"),
    ("MYANMAR / CIVIL WAR", "Airstrike hits wedding", "A wedding venue in Moe Bye\nwas hit amid deadly military raids.", "AFP / AP"),
    ("AUSTRALIA / VICTORIA", "Labor loses Victoria", "Coalition ends 12 years of Labor\nrule. Jess Wilson is set to lead.", "ABC NEWS"),
    ("URUGUAY / FOOTBALL", "Palmeiras win No. 4", "The Brazilian club beats Estudiantes\n1–0 in the Libertadores final.", "REUTERS / PALMEIRAS"),
]

briefs = [
    ("AMERICAS & WORLD", [
        ("MEXICO", "UN rapporteur reaches Mexico", "Reuters"),
        ("PERU & ECUADOR", "Floods displace families", "Euronews"),
        ("US TECH", "OpenAI countersues Apple", "Euronews"),
        ("GLOBAL", "Amazon workers stage protests", "Euronews"),
        ("MOTOGP", "Bezzecchi wins Valencia sprint", "MotoGP"),
        ("CANADA", "Women win Shanghai relay", "SSC"),
    ]),
    ("EUROPE", [
        ("UK", "Pensions office confirms cyberattack", "Sky"),
        ("EUROPE", "Marches oppose gender violence", "Euronews"),
        ("SPAIN", "Campaigns pause before vote", "Euronews"),
        ("FRANCE", "S&P outlook turns negative", "Euronews"),
        ("GREECE", "Two die on migrant route", "Euronews"),
        ("IBIZA", "Spain orders diesel tanker tow", "Euronews"),
        ("GERMANY", "Black ice warning for Sunday", "Euronews"),
            ]),
    ("AFRICA, MIDEAST & WORLD", [
        ("GAZA", "MSF says strike killed two staff", "MSF"),
        ("SAUDI ARABIA", "Officials report intercepts", "Reuters"),
        ("ISRAEL", "Netanyahu offers rival first PM turn", "Reuters"),
        ("DUBAI", "Argentina beat Blitzboks in opener", "IOL"),
        ("LONDON", "Wales beat Japan 40–10", "AP"),
        ("FRANCE", "Police search Le Pen aide’s home", "Euronews"),
    ]),
    ("ASIA, OCEANIA & SPORT", [
        ("JAPAN", "Malinin wins NHK Trophy", "ISU"),
        ("KAMCHATKA", "Deep offshore quake", "NWS"),
        ("CANBERRA", "Matildas beat Colombia 3–1", "FA"),
        ("RUSSIA", "Putin unveils Perm submarine", "Euronews"),
        ("RUSSIA", "Air force deputy faces bribery charge", "Euronews"),
        ("ART", "Saatchi turns tables into art", "Euronews"),
    ]),
]

d.rectangle((0, 0, 1023, 122), fill=INK)
title(34, 17, "THE WORLD IN PRINT", 27, fill=GOLD)
story_count = len(cards) + len(featured) + sum(len(items) for _, items in briefs)
title(699, 20, f"WORLD NEWS  /  {story_count} STORIES", 20, fill=CREAM)
title(32, 46, "Saturday, 28 November 2026", 60, "Georgia Bold", CREAM)

for index, (value, caption) in enumerate([
    ("3–3", "TAIWAN'S SIX BIGGEST CITIES"),
    ("10 / 110", "KUNAR DEAD / INJURED"),
    ("$13.1bn", "US ONLINE RETAIL"),
    ("12 YEARS", "LABOR'S RUN IN VICTORIA"),
]):
    x = 34 + 245 * index
    title(x, 133, value, 35, "Georgia Bold", RED)
    title(x, 175, caption, 14)
    if index:
        d.line((x-13, 137, x-13, 191), fill=RULE, width=1)

for index, (region, headline, body, source) in enumerate(cards):
    x = 34 + index % 3 * 322
    y = 199 + index // 3 * 190
    d.rectangle((x, y, x+311, y+183), fill=CREAM)
    im.paste(scene(index).resize((312, 79), Image.Resampling.LANCZOS), (x, y))
    title(x+10, y+83, region, 14, fill=GREEN, limit=x+304)
    title(x+9, y+100, headline, 24, "Georgia Bold", limit=x+304)
    title(x+10, y+128, body, 17, "Arial", limit=x+304)
    title(x+10, y+168, source, 12, fill=RED, limit=x+304)

d.rectangle((34, 579, 989, 603), fill=GREEN)
title(44, 582, "SEVEN MORE STORIES IN PICTURES", 15, fill=CREAM)

for index, (source, headline) in enumerate(featured):
    x = 34 + index * 137
    d.rectangle((x, 609, x+129, 716), fill=CREAM)
    im.paste(small_scene(index), (x, 609))
    title(x+4, 669, source, 10, fill=RED, limit=x+129)
    title(x+4, 684, headline, 13, limit=x+129)

d.rectangle((34, 722, 989, 746), fill=GREEN)
title(44, 725, "AROUND THE WORLD", 15, fill=CREAM)
title(764, 725, "25 REPORTS & RESULTS", 15, fill=CREAM)

for index, (region, items) in enumerate(briefs):
    x = 34 + index * 240
    title(x+4, 748, region, 16, fill=GREEN, limit=x+233)
    if index:
        d.line((x-4, 750, x-4, 955), fill=RULE, width=1)
    for row, (place, headline, source) in enumerate(items):
        y = 767 + row * 27
        title(x+4, y, f"{place}  /  {source}", 11, fill=RED, limit=x+233)
        title(x+4, y+10, headline, 13, limit=x+233)
        d.line((x+4, y+25, x+230, y+25), fill=RULE)

d.rectangle((0, 966, 1023, 1023), fill=INK)
title(34, 976, "Illustrations are conceptual. Reports and results are dated 28 Nov unless noted in the source notes.", 16, fill=CREAM)
title(34, 997, "Gaza strike: 27 Nov local. Black Friday: 27 Nov US local. Sources are listed with each item.", 14, fill=GOLD)

im.save(Path(__file__).with_name("edition.png"), optimize=True)
