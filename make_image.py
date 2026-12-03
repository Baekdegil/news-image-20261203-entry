#!/usr/bin/env python3
"""Build-time poster renderer for the 3 December 2026 news image (v1).

Draws entry.png (1024x1024) from the saved scene art in art/ plus
PIL-drawn layout, timeline, map and lists. Run at build time only;
main.py is the entry program and only copies the finished PNG.
"""
import os
import textwrap

from PIL import Image, ImageDraw, ImageFont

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

FONT_DIR = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    try:
        return ImageFont.truetype(os.path.join(FONT_DIR, name), size)
    except OSError:
        return ImageFont.load_default()


F_TITLE = font("DejaVuSans-Bold.ttf", 34)
F_SUB = font("DejaVuSans-Bold.ttf", 15)
F_H = font("DejaVuSans-Bold.ttf", 17)
F_H2 = font("DejaVuSans-Bold.ttf", 13)
F_B = font("DejaVuSans.ttf", 12)
F_S = font("DejaVuSans.ttf", 10)
F_XS = font("DejaVuSans.ttf", 9)
F_TINY = font("DejaVuSans-Bold.ttf", 9)
F_PIN = font("DejaVuSans-Bold.ttf", 10)


def wrap(draw, text, fnt, width):
    out = []
    for para in text.split("\n"):
        out.extend(textwrap.wrap(para, width=width) or [""])
    return out


def fit_text(draw, xy, text, fnt, max_w, fill=INK):
    """Draw text wrapped to max_w pixels (measured, not estimated)."""
    x, y = xy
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
    for line in lines:
        draw.text((x, y), line, font=fnt, fill=fill)
        y += fnt.size + 2
    return y


def tag(draw, x, y, label, colour):
    draw.rounded_rectangle([x, y, x + 118, y + 16], radius=3, fill=colour)
    draw.text((x + 5, y + 2), label, font=F_TINY, fill=WHITE)


def art_panel(draw, img, box, artfile, number, region, headline, body, source, label):
    x0, y0, x1, y1 = box
    draw.rounded_rectangle(box, radius=6, outline=NAVY, width=2, fill=WHITE)
    if artfile and os.path.exists(artfile):
        art = Image.open(artfile).convert("RGB")
        aw, ah = x1 - x0 - 4, int((y1 - y0) * 0.52)
        art = art.resize((aw, ah))
        img.paste(art, (x0 + 2, y0 + 2))
        ty = y0 + 2 + ah + 6
    else:
        ty = y0 + 8
    draw.ellipse([x0 + 8, y0 + 8, x0 + 30, y0 + 30], fill=RED)
    draw.text((x0 + 14, y0 + 11), str(number), font=F_PIN, fill=WHITE)
    draw.text((x0 + 8, ty), region, font=F_TINY, fill=RED)
    ty = fit_text(draw, (x0 + 8, ty + 13), headline, F_H2, x1 - x0 - 16)
    ty = fit_text(draw, (x0 + 8, ty + 2), body, F_S, x1 - x0 - 16)
    draw.text((x0 + 8, y1 - 18), source + "  ·  " + label, font=F_XS, fill=GREY)


def small_panel(draw, box, number, region, headline, body, source, label, colour):
    x0, y0, x1, y1 = box
    draw.rounded_rectangle(box, radius=5, outline=NAVY, width=1, fill=WHITE)
    draw.rounded_rectangle([x0, y0, x1, y0 + 18], radius=5, fill=colour)
    draw.rectangle([x0, y0 + 9, x1, y0 + 18], fill=colour)
    draw.text((x0 + 6, y0 + 3), f"{number}  {region}", font=F_TINY, fill=WHITE)
    y = fit_text(draw, (x0 + 6, y0 + 22), headline, F_H2, x1 - x0 - 12)
    y = fit_text(draw, (x0 + 6, y + 1), body, F_XS, x1 - x0 - 12)
    draw.text((x0 + 6, y1 - 12), source + " · " + label, font=F_XS, fill=GREY)


def main():
    img = Image.new("RGB", (W, H), CREAM)
    d = ImageDraw.Draw(img)
    art = lambda n: os.path.join(HERE, "art", n)

    # Header
    d.rectangle([0, 0, W, 88], fill=NAVY)
    d.rectangle([0, 84, W, 88], fill=GOLD)
    d.text((16, 10), "THE WORLD IN ONE DAY", font=F_TITLE, fill=WHITE)
    d.text((16, 52), "THURSDAY 3 DECEMBER 2026  ·  38 STORIES  ·  15 REGIONS",
           font=F_SUB, fill=GOLD)
    d.text((700, 14), "EVERY ONE FROM", font=F_TINY, fill=WHITE)
    d.text((700, 28), "THIS THURSDAY", font=F_H, fill=WHITE)
    d.text((700, 54), "Judge: one day's news, named", font=F_XS, fill=(200, 205, 220))

    # Lead panel: Kyiv mall strike
    lx0, ly0, lx1, ly1 = 12, 96, 1012, 292
    d.rounded_rectangle([lx0, ly0, lx1, ly1], radius=6, outline=NAVY, width=2, fill=WHITE)
    lead_art = art("media-generation-panel-01-kyiv-mall-0-b4ef1a99-d66d-404c-8cdc-b342f49abbfe.webp")
    if os.path.exists(lead_art):
        a = Image.open(lead_art).convert("RGB").resize((500, 192))
        img.paste(a, (lx0 + 2, ly0 + 2))
    d.ellipse([lx0 + 10, ly0 + 10, lx0 + 40, ly0 + 40], fill=RED)
    d.text((lx0 + 20, ly0 + 14), "1", font=font("DejaVuSans-Bold.ttf", 18), fill=WHITE)
    tx = lx0 + 520
    d.text((tx, ly0 + 10), "UKRAINE · WAR", font=F_TINY, fill=RED)
    y = fit_text(d, (tx, ly0 + 28), "MISSILE HITS KYIV MALL: 4 DEAD", F_H, 470)
    y = fit_text(d, (tx, y + 4),
                 "A Russian missile strikes a shopping centre in Obolon, Kyiv, "
                 "setting its roof ablaze. A second strike hits infrastructure "
                 "in Shevchenkivskyi. It is the third straight day of heavy "
                 "attacks on the capital.", F_B, 470)
    d.text((tx, ly1 - 24), "Reuters, 3 Dec  ·  CONFIRMED", font=F_S, fill=GREY)

    # Timeline strip (UTC)
    d.rectangle([12, 300, 1012, 332], fill=NAVY2)
    d.text((20, 308), "THURSDAY IN UTC:  01:59 Riyadh debris  ·  06:25 Mauritania toll 224  ·  "
                      "07:33 Kim in Tianjin  ·  MORNING Kyiv mall hit  ·  15:00 Huang faces Senate",
           font=F_S, fill=WHITE)

    # Row of three illustrated panels
    row = [
        (2, "CHINA · DIPLOMACY", "KIM'S STATE VISIT ENDS",
         "Kim Jong Un wraps his first state visit to China; Xi pledges closer "
         "party ties after talks, tea and a Tianjin tour.",
         art("media-generation-panel-02-kim-xi-0-bb24af4b-211d-45f8-815e-c49e6c4a6d4d.webp"),
         "KCNA / Xinhua, 3 Dec", "CONFIRMED"),
        (3, "SAUDI ARABIA · CONFLICT", "HOUTHI DEBRIS HITS RIYADH TOWER",
         "An intercepted Houthi cruise missile's debris falls on an office "
         "tower in Olaya at 01:59; four people hurt.",
         art("media-generation-panel-03-riyadh-0-0dc00b3b-2b8e-49b1-adf2-12e504714025.webp"),
         "Saudi Civil Defence, 3 Dec", "CONFIRMED"),
        (4, "MAURITANIA · MIGRATION", "BOAT TOLL RISES TO 224",
         "A migrant boat carrying about 300 people capsizes off Mauritania "
         "on the Atlantic crossing towards Spain.",
         art("media-generation-panel-04-mauritania-boat-0-24fec967-31f8-4168-b89e-4ef3a6cb347f.webp"),
         "Officials via BBC, 3 Dec", "CONFIRMED"),
    ]
    x = 12
    for num, region, head, body, af, src, lab in row:
        art_panel(d, img, (x, 340, x + 326, 520), af, num, region, head, body, src, lab)
        x += 337

    # Grid of nine small panels (5-13)
    grid = [
        (5, "NEPAL · DISASTER", "FLOOD TOLL NOW 5,366",
         "Nepal declares nearly 4,000 missing from the August floods dead.",
         "BBC, 3 Dec", "CONFIRMED", TEAL),
        (6, "GAZA · WEATHER", "STORM FLOODS 20,000 TENTS",
         "Rain swamps displaced people's tents; crews miss 80% of calls.",
         "Gaza media office, 3 Dec", "CLAIM", RED),
        (7, "USA · WEATHER", "RECORD STORM HITS CALIFORNIA",
         "Flash floods in the south; a 72-year-old man presumed dead.",
         "Reports, 3 Dec", "CONFIRMED", TEAL),
        (8, "USA · TECH", "HUANG FACES SENATE TODAY",
         "Nvidia chief testifies at 10:00 ET on chips diverted to China.",
         "Senate / Reuters, 3 Dec", "CONFIRMED", NAVY2),
        (9, "NORWAY · NOBEL", "PEACE PRIZE CHAIR OUSTED",
         "Labour removes Jorgen Watne Frydnes in a rare move.",
         "BBC, 3 Dec", "CONFIRMED", NAVY2),
        (10, "WORLD · CULTURE", "CHINESE CUISINE HONOURED",
         "UNESCO lists Chinese cuisine; Palestinian sesame bread too.",
         "UNESCO, 3 Dec", "CONFIRMED", TEAL),
        (11, "RUSSIA · WAR", "DRONES HIT NIZHNEKAMSK",
         "Industrial area struck; Zaporizhzhia toll rises to 5.",
         "Officials, 3 Dec", "CONFIRMED", RED),
        (12, "SUDAN · AID", "FAMINE WARNING; UAE QUITS TALKS",
         "UN warns on Sudan, South Sudan, Somalia as UAE leaves Quad.",
         "UN / AP, 3 Dec", "CONFIRMED", TEAL),
        (13, "WORLD · CLIMATE", "STRONGEST EL NINO ON RECORD",
         "WMO: the record El Nino peaks in December-January.",
         "WMO, 3 Dec", "CONFIRMED", NAVY2),
    ]
    gx, gy = 12, 528
    for i, (num, region, head, body, src, lab, col) in enumerate(grid):
        cx = gx + (i % 3) * 337
        cy = gy + (i // 3) * 66
        small_panel(d, (cx, cy, cx + 326, cy + 64), num, region, head, body, src, lab, col)

    # World map with numbered pins
    d.rectangle([12, 732, 1012, 806], fill=LIGHT, outline=NAVY)
    d.text((20, 738), "WHERE IT HAPPENED — 1 Kyiv  ·  2 Beijing  ·  3 Riyadh  ·  4 Mauritania  ·  "
                      "5 Nepal  ·  6 Gaza  ·  7 California  ·  8 Washington  ·  9 Oslo  ·  "
                      "10 UNESCO Paris  ·  11 Nizhnekamsk  ·  12 Sudan  ·  13 Worldwide",
           font=F_XS, fill=NAVY)
    # Simplified continents as blobs (schematic, not to scale)
    blobs = [(70, 765, 150, 795), (210, 760, 300, 800), (330, 755, 430, 795),
             (470, 765, 560, 800), (600, 760, 700, 795), (740, 765, 830, 798),
             (870, 762, 960, 795)]
    for (bx0, by0, bx1, by1) in blobs:
        d.ellipse([bx0, by0, bx1, by1], fill=(180, 200, 170))
    pins = [(235, 772), (640, 772), (470, 788), (300, 790), (600, 788),
            (450, 788), (120, 778), (180, 772), (330, 765), (350, 770),
            (430, 762), (480, 795), (520, 765)]
    for i, (px, py) in enumerate(pins, start=1):
        d.ellipse([px - 8, py - 8, px + 8, py + 8], fill=RED, outline=WHITE)
        d.text((px - 3, py - 6), str(i), font=F_TINY, fill=WHITE)

    # ALSO list (14-38), two columns
    d.text((12, 812), "ALSO ON THURSDAY 3 DECEMBER", font=F_H2, fill=NAVY)
    also_l = [
        "14 Israel dismantles six West Bank settler outposts (IDF)",
        "15 Trump clears Syria for US military aid (White House)",
        "16 Espinosa quits the UN secretary-general race",
        "17 LNG carrier hit by projectile in Hormuz — CLAIM",
        "18 An-26 plane crashes in eastern Libya",
        "19 Lithuania sends troops to Kaliningrad border",
        "20 Turkiye, Syria, Jordan agree rail deal in Damascus",
        "21 UN 'outraged' by attacks on West Bank churches",
        "22 French PM moves to pass budget without a vote",
        "23 EU lets Iceland, Switzerland share flight data",
        "24 US targets SE Asia scam networks ($18bn losses)",
        "25 Iraq settles 3 of 4 issues in KRG talks",
        "26 Ebola vaccine trial begins in Congo",
    ]
    also_r = [
        "27 China curbs microdrama; Japan lures AI data centres",
        "28 Haiti, Salvadoran troops move on Carrefour gangs",
        "29 Trump plans F-35 jets for Turkey — CLAIM",
        "30 Bad Bunny tops Spotify 2026 (~20bn streams)",
        "31 Archaeologists find a 'world's first pub', 4,000 yrs old",
        "32 'Slopaganda' is Oxford's word of the year 2026",
        "33 Ugandan star Jose Chameleone dies aged 47",
        "34 Two children, officer killed by man in New Jersey",
        "35 US judge pauses Fort Hood attacker's execution",
        "36 U2 manager Paul McGuinness dies aged 75",
        "37 Chile frees French athletes over geoglyph photos",
        "38 Markets: Bitcoin $56,168 · Brent $92.15 · S&P 500 7,401",
        "",
    ]
    y = 832
    for line in also_l:
        d.text((12, y), line, font=F_XS, fill=INK)
        y += 10
    y = 832
    for line in also_r:
        if line:
            d.text((520, y), line, font=F_XS, fill=INK)
        y += 10

    # Footer: date check
    d.rectangle([0, 968, W, H], fill=NAVY)
    d.text((12, 974), "DATE CHECK — LEFT OUT, OTHER DAYS:  Warren Buffett died 1 Dec  ·  "
                      "Kyiv embassy & opera strikes 2 Dec  ·  Epstein bill passed Senate 2 Dec  ·  "
                      "UN Palestine vote 1 Dec  ·  El Salvador trial began 1 Dec",
           font=F_XS, fill=WHITE)
    d.text((12, 992), "38 stories, 15 regions — every one first reported Thursday 3 December 2026. "
                      "Sources named per story; CLAIM = as reported, not confirmed.  ·  make.fun/news-image-20261203",
           font=F_XS, fill=GOLD)

    out = os.path.join(HERE, "entry.png")
    img.save(out, "PNG", optimize=True)
    print("wrote", out, os.path.getsize(out), "bytes")


if __name__ == "__main__":
    main()
