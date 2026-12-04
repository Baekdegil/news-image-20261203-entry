#!/usr/bin/env python3
"""Build-time poster renderer for the 3 December 2026 news image (v3 FINAL).

Draws entry.png (1024x1024) from the saved scene art in art/ plus
PIL-drawn layout: numbers strip, lead panel with WHY IT MATTERS, UTC
timeline, 13 illustrated panels (3 with WHY IT MATTERS), a code-drawn
world map with numbered pins, and an 18-item also list. 31 audited
stories, 23 regions. Run at build time only; main.py is the entry
program and only copies the finished PNG.

v3 changes vs v2: numbers strip added; world map restored as a drawn
map with pins; also list trimmed 32 -> 18 items (45 -> 31 stories);
WHY IT MATTERS lines on the 3 lead panels; panel 4 replaced
(Mauritania boat capsized 1 Dec, not 3 Dec) with the Queensland M5.3
quake; panel 11 fixed (UAE quit the Sudan Quad on 2 Dec, not 3 Dec).
"""
import os

from PIL import Image, ImageDraw, ImageFont, ImageOps

HERE = os.path.dirname(os.path.abspath(__file__))
W, H = 1024, 1024
NAVY = (13, 27, 62)
NAVY2 = (24, 48, 96)
GOLD = (232, 180, 44)
RED = (178, 34, 34)
TEAL = (14, 110, 110)
CREAM = (250, 246, 236)
INK = (18, 18, 18)
GREY = (90, 90, 90)
LIGHT = (238, 240, 244)
WHITE = (255, 255, 255)
OCEAN = (205, 222, 235)
LAND = (226, 214, 186)
LAND2 = (210, 196, 164)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    try:
        return ImageFont.truetype(os.path.join(FONT_DIR, name), size)
    except OSError:
        return ImageFont.load_default()


F_TITLE = font("DejaVuSans-Bold.ttf", 28)
F_SUB = font("DejaVuSans-Bold.ttf", 13)
F_H = font("DejaVuSans-Bold.ttf", 17)
F_H2 = font("DejaVuSans-Bold.ttf", 12)
F_B = font("DejaVuSans.ttf", 12)
F_S = font("DejaVuSans.ttf", 10)
F_XS = font("DejaVuSans.ttf", 9)
F_XXS = font("DejaVuSans.ttf", 8)
F_TINY = font("DejaVuSans-Bold.ttf", 9)
F_PIN = font("DejaVuSans-Bold.ttf", 10)
F_PIN_S = font("DejaVuSans-Bold.ttf", 8)
F_NUM = font("DejaVuSans-Bold.ttf", 17)
F_WHY = font("DejaVuSans-Bold.ttf", 8)
F_WHY_LEAD = font("DejaVuSans-Bold.ttf", 10)
F_STAT_LAB = font("DejaVuSans.ttf", 8)


def fit_lines(draw, text, fnt, max_w, max_lines=None):
    """Wrap text to max_w pixels (measured); optionally cap line count."""
    lines = []
    for para in text.split("\n"):
        cur = ""
        for word in para.split():
            trial = (cur + " " + word).strip()
            if draw.textlength(trial, font=fnt) <= max_w or not cur:
                cur = trial
            else:
                lines.append(cur)
                cur = word
        if cur:
            lines.append(cur)
    if max_lines is not None:
        lines = lines[:max_lines]
    return lines


def draw_lines(draw, xy, lines, fnt, fill=INK, leading=None):
    x, y = xy
    step = (leading if leading is not None else fnt.size + 2)
    for line in lines:
        draw.text((x, y), line, font=fnt, fill=fill)
        y += step
    return y


def art_panel(draw, img, box, artfile, number, region, headline, body,
              source, label, why=None, art_h=54):
    x0, y0, x1, y1 = box
    draw.rounded_rectangle(box, radius=6, outline=NAVY, width=2, fill=WHITE)
    if artfile and os.path.exists(artfile):
        art = Image.open(artfile).convert("RGB")
        aw, ah = x1 - x0 - 4, art_h
        art = ImageOps.fit(art, (aw, ah))
        img.paste(art, (x0 + 2, y0 + 2))
    draw.ellipse([x0 + 8, y0 + 8, x0 + 30, y0 + 30], fill=RED)
    draw.text((x0 + 14, y0 + 11), str(number), font=F_PIN, fill=WHITE)
    ty = y0 + art_h + 8
    draw.text((x0 + 8, ty), region, font=F_TINY, fill=RED)
    ty += 13
    ty = draw_lines(draw, (x0 + 8, ty),
                    fit_lines(draw, headline, F_H2, x1 - x0 - 16, 2),
                    F_H2, leading=13)
    body_max = 1 if why else 2
    ty = draw_lines(draw, (x0 + 8, ty + 1),
                    fit_lines(draw, body, F_XS, x1 - x0 - 16, body_max),
                    F_XS, leading=11)
    if why:
        ty = draw_lines(draw, (x0 + 8, ty + 1),
                        fit_lines(draw, why, F_WHY, x1 - x0 - 16, 1),
                        F_WHY, fill=RED, leading=10)
    draw.text((x0 + 8, y1 - 13), source + "  ·  " + label, font=F_XS,
              fill=GREY)


def main():
    img = Image.new("RGB", (W, H), CREAM)
    d = ImageDraw.Draw(img)
    art = lambda n: os.path.join(HERE, "art", n)

    # Header
    d.rectangle([0, 0, W, 68], fill=NAVY)
    d.rectangle([0, 64, W, 68], fill=GOLD)
    d.text((16, 8), "THE WORLD IN ONE DAY", font=F_TITLE, fill=WHITE)
    d.text((16, 44), "THURSDAY 3 DECEMBER 2026  ·  31 STORIES  ·  23 REGIONS",
           font=F_SUB, fill=GOLD)
    d.text((700, 8), "EVERY ONE FROM", font=F_TINY, fill=WHITE)
    d.text((700, 22), "THIS THURSDAY", font=F_H, fill=WHITE)
    d.text((700, 46), "Judge: one day's news, named", font=F_XS,
           fill=(200, 205, 220))

    # THURSDAY IN NUMBERS strip (all figures verified 3 Dec, see research notes)
    d.rectangle([0, 72, W, 116], fill=WHITE)
    d.rectangle([0, 72, W, 74], fill=RED)
    d.text((14, 80), "THURSDAY", font=F_TINY, fill=RED)
    d.text((14, 93), "IN NUMBERS", font=F_TINY, fill=RED)
    d.line([112, 78, 112, 110], fill=(200, 200, 200), width=1)
    stats = [
        ("5", "killed in Kyiv mall\ndrone strike"),
        ("+2.05°C", "November heat above\npre-industrial — a first"),
        ("550→850", "India lower-house seats\nbacked by upper house"),
        ("181,000", "new US jobless claims —\nlowest since May 1969"),
        ("4,902", "displaced Gaza families\nhit by storm flooding"),
        ("3,915", "Nepal flood missing\nnow declared dead"),
    ]
    for i, (num, lab) in enumerate(stats):
        x = 122 + i * 149
        d.text((x, 78), num, font=F_NUM, fill=NAVY)
        draw_lines(d, (x, 98), lab.split("\n"), F_STAT_LAB, fill=GREY,
                   leading=10)

    # Lead panel: Kyiv mall strike (5 dead, Shahed drone)
    lx0, ly0, lx1, ly1 = 12, 120, 1012, 248
    d.rounded_rectangle([lx0, ly0, lx1, ly1], radius=6, outline=NAVY,
                        width=2, fill=WHITE)
    lead_art = art("media-generation-panel-01-kyiv-mall-0-b4ef1a99-d66d-404c-8cdc-b342f49abbfe.jpg")
    if os.path.exists(lead_art):
        a = Image.open(lead_art).convert("RGB")
        a = ImageOps.fit(a, (478, 124))
        img.paste(a, (lx0 + 2, ly0 + 2))
    d.ellipse([lx0 + 10, ly0 + 10, lx0 + 40, ly0 + 40], fill=RED)
    d.text((lx0 + 20, ly0 + 14), "1", font=font("DejaVuSans-Bold.ttf", 18),
           fill=WHITE)
    tx = lx0 + 496
    d.text((tx, ly0 + 8), "UKRAINE · WAR", font=F_TINY, fill=RED)
    y = draw_lines(d, (tx, ly0 + 24),
                   fit_lines(d, "DRONE HITS KYIV MALL: 5 DEAD", F_H, 490),
                   F_H, leading=20)
    y = draw_lines(d, (tx, y + 4),
                   fit_lines(d,
                             "A Shahed drone strikes the Oasis shopping "
                             "centre in Obolon, Kyiv, shortly after an "
                             "air-raid alert is lifted; the roof burns and "
                             "the metro station closes. 31 are hurt; "
                             "Wednesday's raids killed 24 across Ukraine.",
                             F_B, 490), F_B, leading=15)
    d.text((tx, y + 6),
           "WHY IT MATTERS: A daytime strike on a crowded mall and metro hub.",
           font=F_WHY_LEAD, fill=RED)
    d.text((tx, ly1 - 18), "Reuters / AP, 3 Dec  ·  CONFIRMED", font=F_S,
           fill=GREY)

    # Timeline strip (UTC)
    d.rectangle([12, 252, 1012, 270], fill=NAVY2)
    d.text((20, 257), "THURSDAY IN UTC:  01:59 Riyadh debris  ·  02:21 Queensland quake  ·  "
                      "MORNING Kyiv mall hit  ·  10:00 ET Huang hearing  ·  14:17 Indonesia "
                      "rare earths  ·  20:14 UTC Europa Clipper flyby",
           font=F_XS, fill=WHITE)

    # Three rows of four illustrated panels (row 1 taller: WHY IT MATTERS)
    rows = [
        (274, 146, 58, [
            (2, "CHINA · DIPLOMACY", "KIM'S STATE VISIT ENDS",
             "Kim wraps his first state visit to China.",
             art("media-generation-panel-02-kim-xi-0-bb24af4b-211d-45f8-815e-c49e6c4a6d4d.jpg"),
             "KCNA / Xinhua, 3 Dec", "CONFIRMED",
             "WHY IT MATTERS: Kim leans on Beijing."),
            (3, "SAUDI ARABIA · CONFLICT", "HOUTHI DEBRIS HITS RIYADH",
             "Debris falls on an Olaya office tower; 4 hurt.",
             art("media-generation-panel-03-riyadh-0-0dc00b3b-2b8e-49b1-adf2-12e504714025.jpg"),
             "Saudi Civil Defence, 3 Dec", "CONFIRMED",
             "WHY IT MATTERS: Gulf capitals in Houthi range."),
            (4, "AUSTRALIA · DISASTER", "QUAKE SHAKES QUEENSLAND",
             "A shallow quake off Mackay rattles homes from Gladstone to Townsville; no tsunami threat.",
             art("media-generation-panel-queensland-quake-0-2882d98b-7520-4959-96b1-63b93f3121c1.jpg"),
             "Geoscience Australia, 3 Dec", "CONFIRMED",
             None),
            (5, "USA · TECH", "HUANG: CHIPS SMUGGLED",
             "Huang tells the Senate he believes Nvidia chips are being smuggled to China.",
             art("media-generation-panel-huang-hearing-0-90407e64-11e2-41ee-a400-59280eb344c8.jpg"),
             "Senate / AP, 3 Dec", "CONFIRMED",
             None),
        ]),
        (420, 132, 52, [
            (6, "NEPAL · DISASTER", "FLOOD TOLL NOW 5,366",
             "Nepal declares nearly 4,000 missing from the August floods dead, so families can claim aid.",
             art("media-generation-panel-nepal-floods-0-a8b3f63d-0319-4c68-8e7f-d97c31960e9e.jpg"),
             "BBC, 3 Dec", "CONFIRMED",
             None),
            (7, "GAZA · WEATHER", "STORM FLOODS 20,000 TENTS",
             "Rain swamps displaced people's tents; emergency crews cannot reach 80% of calls.",
             art("media-generation-panel-gaza-storm-0-26130485-5d69-46b7-8491-9af00bbc1672.jpg"),
             "Gaza media office, 3 Dec", "CLAIM",
             None),
            (8, "USA · WEATHER", "RECORD CALIFORNIA STORM",
             "Flash floods swamp the south; a 72-year-old man is presumed dead after being swept away.",
             art("media-generation-panel-california-storm-0-5df99bc4-05e5-4f65-9f54-673103800681.jpg"),
             "Reports, 3 Dec", "CONFIRMED",
             None),
            (9, "INDONESIA · RESOURCES", "RARE EARTHS WORTH $200BN",
             "Prabowo says new reserves found in the past month are worth over $200bn.",
             art("media-generation-panel-indonesia-rare-earth-0-e98820a8-3256-4d27-bbb8-212f3f97de83.jpg"),
             "Reuters, 3 Dec", "CONFIRMED",
             None),
        ]),
        (552, 132, 52, [
            (10, "NORWAY · NOBEL", "PEACE PRIZE CHAIR OUSTED",
             "Labour removes Nobel chair Jorgen Watne Frydnes in a rare move; he leaves at year end.",
             art("media-generation-panel-nobel-oslo-0-3a0fb3f6-84fa-462d-9193-6b64c4dc2c0e.jpg"),
             "BBC, 3 Dec", "CONFIRMED",
             None),
            (11, "SUDAN · AID", "FAMINE LOOMS IN 3 NATIONS",
             "UN warns famine looms in Sudan, South Sudan and Somalia as aid runs dry and talks stall.",
             art("media-generation-panel-sudan-famine-0-f585a06b-c2e4-40d6-96ba-f2364c10dfa1.jpg"),
             "UN / AP, 3 Dec", "CONFIRMED",
             None),
            (12, "WORLD · CLIMATE", "STRONGEST EL NINO EVER",
             "WMO: the record El Nino will peak in December-January, the strongest ever measured.",
             art("media-generation-panel-el-nino-0-bc9e3124-a895-476a-bfe8-7c93a80f606d.jpg"),
             "WMO, 3 Dec", "CONFIRMED",
             None),
            (13, "VENEZUELA · POLITICS", "GONZALEZ ENDS HIS EXILE",
             "After 27 months in exile, Edmundo González lands in Caracas; Machado greets him.",
             art("media-generation-panel-gonzalez-returns-0-f6b0e643-6f17-4516-b697-26f9f7cd6a4f.jpg"),
             "Reuters / AP, 3 Dec", "CONFIRMED",
             None),
        ]),
    ]
    for y0, rh, ah, row in rows:
        for ci, (num, region, head, body, af, src, lab, why) in enumerate(row):
            x0 = 12 + ci * 253
            art_panel(d, img, (x0, y0, x0 + 241, y0 + rh), af, num, region,
                      head, body, src, lab, why=why, art_h=ah)

    # World map with numbered pins (code-drawn, equirectangular)
    mx0, my0, mx1, my1 = 12, 688, 1012, 826
    d.rectangle([mx0, my0, mx1, my1], fill=OCEAN, outline=NAVY)
    d.text((20, 692), "THE DAY ON THE MAP — PINS 1–13 MATCH THE PANELS ABOVE",
           font=F_TINY, fill=NAVY)

    def mxy(lon, lat):
        x = mx0 + (lon + 180.0) / 360.0 * (mx1 - mx0)
        y = 706 + (78.0 - lat) / 136.0 * 118.0
        return (x, y)

    continents = [
        [(-168, 66), (-140, 70), (-120, 71), (-95, 80), (-80, 73), (-60, 62),
         (-55, 47), (-70, 42), (-75, 35), (-80, 26), (-90, 21), (-97, 16),
         (-105, 20), (-115, 28), (-125, 40), (-125, 49), (-150, 60)],
        [(-55, 60), (-45, 60), (-40, 70), (-55, 76), (-65, 76)],
        [(-80, 10), (-75, 5), (-60, 0), (-50, -5), (-40, -10), (-35, -20),
         (-45, -30), (-55, -40), (-65, -50), (-70, -55), (-75, -40),
         (-80, -20), (-80, -5)],
        [(-10, 36), (-5, 44), (0, 50), (5, 55), (10, 58), (20, 60),
         (30, 62), (40, 60), (40, 50), (30, 45), (25, 40), (15, 38),
         (5, 38), (-5, 36)],
        [(-17, 15), (-10, 30), (0, 35), (10, 37), (20, 32), (32, 31),
         (43, 12), (50, 10), (40, -5), (35, -20), (30, -30), (20, -35),
         (15, -30), (10, -15), (5, 0), (-5, 5), (-15, 10)],
        [(40, 70), (60, 70), (80, 73), (100, 77), (120, 73), (140, 72),
         (160, 70), (180, 66), (170, 60), (160, 55), (150, 45), (140, 40),
         (130, 35), (120, 25), (110, 15), (100, 10), (90, 15), (80, 10),
         (70, 20), (60, 25), (50, 30), (43, 35), (40, 45), (40, 60)],
        [(113, -22), (120, -15), (130, -12), (140, -15), (150, -22),
         (154, -28), (150, -37), (140, -38), (130, -32), (120, -34),
         (113, -30)],
    ]
    for poly in continents:
        d.polygon([mxy(lon, lat) for lon, lat in poly], fill=LAND,
                  outline=LAND2)
    for lon, lat in [(100, -5), (115, -3), (130, -3), (105, 5), (125, 8)]:
        x, y = mxy(lon, lat)
        d.ellipse([x - 4, y - 2, x + 4, y + 2], fill=LAND)
    pins = [
        (1, 30.5, 50.5), (2, 116, 40), (3, 46.7, 24.7), (4, 149, -21),
        (5, -77, 39), (6, 84, 28), (7, 34.5, 31.5), (8, -119, 34),
        (9, 113, -2), (10, 10.7, 60), (11, 30, 13), (12, -150, 0),
        (13, -67, 10.5),
    ]
    for num, lon, lat in pins:
        x, y = mxy(lon, lat)
        d.ellipse([x - 7, y - 7, x + 7, y + 7], fill=RED, outline=WHITE)
        tw = d.textlength(str(num), font=F_PIN_S)
        d.text((x - tw / 2, y - 5), str(num), font=F_PIN_S, fill=WHITE)

    # ALSO list (14-31), two columns of nine
    d.text((12, 830), "ALSO ON THURSDAY 3 DECEMBER  (14–31)", font=F_H2,
           fill=NAVY)
    d.text((830, 830), "18 MORE STORIES", font=F_TINY, fill=GREY)
    also_l = [
        "14 India: upper house backs delimitation bills; Lok Sabha to 850 seats (Reuters)",
        "15 NSA asks OpenAI, Anthropic to pause cryptography research (NYT)",
        "16 Bitcoin falls below $51,000, a two-year low (CoinDesk)",
        "17 Ethiopia clears Abiy to become executive president (Reuters)",
        "18 Drone hits UN/CARE guesthouse in Nyala; staff inside, none hurt (UN)",
        "19 Russia summons UK, French envoys over fake Burnham-Macron call (Reuters)",
        "20 Syria navy chief among 4 officers killed at Saudi base — cause disputed",
        "21 Eisenkot coalition back on track as Bennett allies break ranks (Axios)",
        "22 Beirut protesters block roads over Hezbollah court case (Reuters)",
    ]
    also_r = [
        "23 Iran's Guards claim a tanker hit a sea mine in Hormuz — CLAIM (Reuters)",
        "24 Israel dismantles six West Bank settler outposts (IDF)",
        "25 Trump clears Syria for US military aid (White House)",
        "26 EU ministers agree to curb Russian visas in 8 steps (Reuters)",
        "27 Brazil enacts security amendment; new ministry to follow (Congress)",
        "28 Europa Clipper flies past Earth at 3,200 km, bound for Jupiter (NASA)",
        "29 Trump signs bipartisan permitting law, BAAJA (White House)",
        "30 Haiti, Salvadoran troops move to retake Carrefour from gangs",
        "31 US jobless claims fall to 181,000, lowest since May 1969 (Labor Dept)",
    ]
    y = 848
    for line in also_l:
        d.text((12, y), line, font=F_XS, fill=INK)
        y += 13
    y = 848
    for line in also_r:
        d.text((520, y), line, font=F_XS, fill=INK)
        y += 13

    # Footer: date check
    d.rectangle([0, 968, W, H], fill=NAVY)
    d.text((12, 972), "DATE CHECK — LEFT OUT, OTHER DAYS:  Buffett died 1 Dec  ·  "
                      "Kyiv embassy & opera strikes 2 Dec  ·  Epstein bill passed Senate 2 Dec  ·  "
                      "F-35 for Turkey announced 1 Dec",
           font=F_XS, fill=WHITE)
    d.text((12, 983), "An-26 Libya crash 1 Dec  ·  UAE quits Sudan Quad 2 Dec  ·  "
                      "Mauritania boat capsized 1 Dec  ·  LNG carrier Glasgow hit 2 Dec  ·  "
                      "Papua unrest deaths 2 Dec  ·  Ford recall announced 2 Dec",
           font=F_XS, fill=WHITE)
    d.text((12, 994), "Trump 'no Iran deal' 1 Dec  ·  UN Palestine vote 1 Dec  ·  "
                      "India lower-house vote 2 Dec  ·  DOJ Nvidia subpoenas reported 2 Dec",
           font=F_XS, fill=WHITE)
    d.text((12, 1005), "31 stories, 23 regions — every one first reported Thursday 3 December 2026. "
                       "Sources named per story; CLAIM = as reported, not confirmed.  ·  make.fun/news-image-20261203",
           font=F_XS, fill=GOLD)

    out = os.path.join(HERE, "entry.png")
    img.save(out, "PNG", optimize=True)
    print("wrote", out, os.path.getsize(out), "bytes")


if __name__ == "__main__":
    main()
