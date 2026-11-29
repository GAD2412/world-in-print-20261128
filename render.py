"""Regenerate the original artwork on macOS with Pillow installed."""

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

FONTS = Path("/System/Library/Fonts/Supplemental")
INK = "#172c2a"
PAPER = "#f4f0e3"
MUTED = "#465955"
RULE = "#a5aca0"
GOLD = "#e8be74"

im = Image.new("RGB", (1024, 1024), PAPER)
d = ImageDraw.Draw(im)


def label(x, y, value, size, font="Arial Bold", fill=INK):
    face = ImageFont.truetype(str(FONTS / (font + ".ttf")), size)
    for line in value.splitlines():
        assert x + face.getlength(line) <= 980, line
    d.multiline_text((x, y), value, font=face, fill=fill, spacing=4)


def symbol(x, y, kind, color):
    scenarios = {
        "ballot": [(1, 12), (10, 21), (28, 3)],
        "health": [(14, 0), (14, 28)],
        "flight": [(2, 24), (14, 3), (26, 24), (14, 18), (2, 24)],
        "market": [(1, 28), (9, 19), (15, 23), (27, 7)],
        "flower": [(4, 4), (24, 24), (14, 14), (24, 4), (4, 24)],
        "cup": [(3, 2), (25, 2), (22, 14), (14, 19), (6, 14), (3, 2)],
    }
    d.line([(x + a, y + b) for a, b in scenarios[kind]], fill=color, width=4, joint="curve")
    if kind == "health":
        d.line((x, y + 14, x + 28, y + 14), fill=color, width=4)
    if kind == "cup":
        d.line((x + 14, y + 19, x + 14, y + 27), fill=color, width=4)
        d.line((x + 6, y + 27, x + 22, y + 27), fill=color, width=4)


def story(x, y, region, headline, body, source, icon):
    symbol(x + 414, y + 5, icon, "#3d6c5d")
    label(x, y, region, 18, fill="#31604f")
    label(x, y + 29, headline, 32, "Georgia Bold")
    label(x, y + 75, body, 22, "Arial", MUTED)
    label(x, y + 130, source, 16, fill=MUTED)


d.rectangle((0, 0, 1023, 12), fill="#31604f")
label(46, 32, "SATURDAY  /  28 NOVEMBER 2026", 23)
label(777, 34, "WORLD EDITION", 21, fill="#31604f")
label(42, 66, "The World in Print", 85, "Georgia Bold")
d.line((46, 176, 978, 176), fill=INK, width=3)

d.rectangle((46, 195, 978, 381), fill=INK)
label(66, 213, "TAIWAN  /  LOCAL ELECTIONS", 19, fill=GOLD)
label(65, 247, "Taipei stays with KMT", 48, "Georgia Bold", PAPER)
label(67, 313, "The ruling DPP retakes Taichung.", 27, "Arial", PAPER)
label(67, 351, "REUTERS  ·  CENTRAL NEWS AGENCY", 15, fill=GOLD)
d.line((648, 214, 648, 361), fill="#71877e", width=1)
label(671, 214, "SIX LARGEST CITIES", 18, fill=GOLD)
for index in range(6):
    left = 672 + 47 * index
    color = "#89b7d0" if index < 3 else "#8bc6a3"
    d.rounded_rectangle((left, 251, left + 35, 291), radius=4, fill=color)
label(674, 304, "3 KMT", 21, fill="#a5cde2")
label(815, 304, "3 DPP", 21, fill="#a0d4b4")

d.line((510, 406, 510, 900), fill=RULE, width=1)
for y in (563, 730, 900):
    d.line((46, y, 978, y), fill=RULE, width=1)

story(46, 404, "AFGHANISTAN  /  KUNAR", "Blast beside school",
      "Officials report 10 dead and 110 hurt.\nMost victims were children.", "AP  ·  PAJHWOK FOLLOW-UP", "health")
story(531, 404, "UKRAINE  /  WAR", "Drone strikes kill at least 10",
      "Ukrainian officials report civilian deaths.\nMoscow says it downed 1,246 drones.", "AP  ·  REUTERS  /  MOSCOW FIGURE IS A CLAIM", "flight")
story(46, 571, "AUSTRALIA  /  VICTORIA", "Coalition ends Labor era",
      "Jess Wilson is set to lead Victoria\nafter 12 years of Labor government.", "ABC NEWS", "ballot")
story(531, 571, "UNITED STATES  /  RETAIL", "Online sales hit $13.1bn",
      "Adobe reported Black Friday spending\nup about 11% year over year.", "ADOBE ANALYTICS VIA REUTERS  /  REPORTED NOV 28", "market")
story(46, 738, "SOUTH AFRICA  /  EASTERN CAPE", "A state funeral in eXesi",
      "South Africa honours its first woman\ndeputy president, Mlambo-Ngcuka.", "SOUTH AFRICAN PRESIDENCY", "flower")
story(531, 738, "URUGUAY  /  LIBERTADORES", "Palmeiras take fourth title",
      "The Brazilian club beats Argentina’s\nEstudiantes 1–0 in Montevideo.", "REUTERS  ·  PALMEIRAS", "cup")

label(46, 921, "GAZA CITY   /   MSF says an Israeli strike killed two of its staff.", 26)
label(46, 960, "MSF STATEMENT  ·  28 NOV  /  STRIKE ON 27 NOV LOCAL TIME", 17, fill=MUTED)
d.rectangle((0, 1005, 1023, 1023), fill="#31604f")
im.save(Path(__file__).with_name("edition.png"), optimize=True)
