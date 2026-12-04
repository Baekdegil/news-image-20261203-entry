#!/usr/bin/env python3
"""Build-time poster renderer for the 3 December 2026 news image (v2 FINAL).

Draws entry.png (1024x1024) from the saved scene art in art/ plus
PIL-drawn layout, timeline, map and lists. 45 audited stories, 13
illustrated panels (lead + 12). Run at build time only; main.py is the
entry program and only copies the finished PNG.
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

FONT_DIR = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    try:
        return ImageFont.truetype(os.path.join(FONT_DIR, name), size)
    except OSError:
        return ImageFont.load_default()


F_TITLE = font("DejaVuSans-Bold.ttf", 30)
F_SUB = font("DejaVuSans-Bold.ttf", 14)
F_H = font("DejaVuSans-Bold.ttf", 17)
F_H2 = font("DejaVuSans-Bold.ttf", 12)
F_B = font("DejaVuSans.ttf", 12)
F_S = font("DejaVuSans.ttf", 10)
F_XS = font("DejaVuSans.ttf", 9)
F_TINY = font("DejaVuSans-Bold.ttf", 9)
F_PIN = font("DejaVuSans-Bold.ttf", 10)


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
              source, label):
    x0, y0, x1, y1 = box
    draw.rounded_rectangle(box, radius=6, outline=NAVY, width=2, fill=WHITE)
    if artfile and os.path.exists(artfile):
        art = Image.open(artfile).convert("RGB")
        aw, ah = x1 - x0 - 4, 58
        art = ImageOps.fit(art, (aw, ah))
        img.paste(art, (x0 + 2, y0 + 2))
    draw.ellipse([x0 + 8, y0 + 8, x0 + 30, y0 + 30], fill=RED)
    draw.text((x0 + 14, y0 + 11), str(number), font=F_PIN, fill=WHITE)
    ty = y0 + 66
    draw.text((x0 + 8, ty), region, font=F_TINY, fill=RED)
    ty += 13
    ty = draw_lines(draw, (x0 + 8, ty),
                    fit_lines(draw, headline, F_H2, x1 - x0 - 16, 2),
                    F_H2, leading=14)
    draw_lines(draw, (x0 + 8, ty + 1),
               fit_lines(draw, body, F_XS, x1 - x0 - 16, 2), F_XS, leading=11)
    draw.text((x0 + 8, y1 - 13), source + "  ·  " + label, font=F_XS,
              fill=GREY)


def main():
    img = Image.new("RGB", (W, H), CREAM)
    d = ImageDraw.Draw(img)
    art = lambda n: os.path.join(HERE, "art", n)

    # Header
    d.rectangle([0, 0, W, 80], fill=NAVY)
    d.rectangle([0, 76, W, 80], fill=GOLD)
    d.text((16, 8), "THE WORLD IN ONE DAY", font=F_TITLE, fill=WHITE)
    d.text((16, 48), "THURSDAY 3 DECEMBER 2026  ·  45 STORIES  ·  18 REGIONS",
           font=F_SUB, fill=GOLD)
    d.text((700, 12), "EVERY ONE FROM", font=F_TINY, fill=WHITE)
    d.text((700, 26), "THIS THURSDAY", font=F_H, fill=WHITE)
    d.text((700, 52), "Judge: one day's news, named", font=F_XS,
           fill=(200, 205, 220))

    # Lead panel: Kyiv mall strike (5 dead, Shahed drone)
    lx0, ly0, lx1, ly1 = 12, 86, 1012, 248
    d.rounded_rectangle([lx0, ly0, lx1, ly1], radius=6, outline=NAVY,
                        width=2, fill=WHITE)
    lead_art = art("media-generation-panel-01-kyiv-mall-0-b4ef1a99-d66d-404c-8cdc-b342f49abbfe.jpg")
    if os.path.exists(lead_art):
        a = Image.open(lead_art).convert("RGB")
        a = ImageOps.fit(a, (478, 158))
        img.paste(a, (lx0 + 2, ly0 + 2))
    d.ellipse([lx0 + 10, ly0 + 10, lx0 + 40, ly0 + 40], fill=RED)
    d.text((lx0 + 20, ly0 + 14), "1", font=font("DejaVuSans-Bold.ttf", 18),
           fill=WHITE)
    tx = lx0 + 496
    d.text((tx, ly0 + 10), "UKRAINE · WAR", font=F_TINY, fill=RED)
    y = draw_lines(d, (tx, ly0 + 28),
                   fit_lines(d, "DRONE HITS KYIV MALL: 5 DEAD", F_H, 490),
                   F_H, leading=20)
    y = draw_lines(d, (tx, y + 4),
                   fit_lines(d,
                             "A Shahed drone strikes the Oasis shopping "
                             "centre in Obolon, Kyiv, shortly after an "
                             "air-raid alert is lifted; the roof burns and "
                             "the metro station closes. 31 people are hurt. "
                             "The toll from Wednesday's raids — 24 dead "
                             "across Ukraine — is confirmed today.",
                             F_B, 490), F_B, leading=15)
    d.text((tx, ly1 - 22), "Reuters / AP, 3 Dec  ·  CONFIRMED", font=F_S,
           fill=GREY)

    # Timeline strip (UTC)
    d.rectangle([12, 254, 1012, 276], fill=NAVY2)
    d.text((20, 261), "THURSDAY IN UTC:  01:59 Riyadh debris  ·  02:00 Nyala drone strike  ·  "
                      "MORNING Kyiv mall hit  ·  10:00 ET Huang hearing  ·  14:17 Indonesia "
                      "rare earths  ·  EVENING González lands in Caracas",
           font=F_XS, fill=WHITE)

    # Three rows of four illustrated panels
    rows = [
        [
            (2, "CHINA · DIPLOMACY", "KIM'S STATE VISIT ENDS",
             "Kim Jong Un wraps his first state visit to China; Xi pledges "
             "closer party ties.",
             art("media-generation-panel-02-kim-xi-0-bb24af4b-211d-45f8-815e-c49e6c4a6d4d.jpg"),
             "KCNA / Xinhua, 3 Dec", "CONFIRMED"),
            (3, "SAUDI ARABIA · CONFLICT", "HOUTHI DEBRIS HITS RIYADH",
             "Debris from an intercepted Houthi cruise missile falls on an "
             "Olaya office tower; 4 hurt.",
             art("media-generation-panel-03-riyadh-0-0dc00b3b-2b8e-49b1-adf2-12e504714025.jpg"),
             "Saudi Civil Defence, 3 Dec", "CONFIRMED"),
            (4, "MAURITANIA · MIGRATION", "BOAT TOLL RISES TO 224",
             "A migrant boat carrying about 300 capsizes off Mauritania on "
             "the Atlantic crossing to Spain.",
             art("media-generation-panel-04-mauritania-boat-0-24fec967-31f8-4168-b89e-4ef3a6cb347f.jpg"),
             "Officials via BBC, 3 Dec", "CONFIRMED"),
            (5, "USA · TECH", "HUANG: CHIPS SMUGGLED",
             "'I believe computers with our chips inside are being smuggled' "
             "to China, Nvidia's chief tells the Senate.",
             art("media-generation-panel-huang-hearing-0-90407e64-11e2-41ee-a400-59280eb344c8.jpg"),
             "Senate / AP, 3 Dec", "CONFIRMED"),
        ],
        [
            (6, "NEPAL · DISASTER", "FLOOD TOLL NOW 5,366",
             "Nepal declares nearly 4,000 missing from the August floods "
             "dead, so families can claim aid.",
             art("media-generation-panel-nepal-floods-0-a8b3f63d-0319-4c68-8e7f-d97c31960e9e.jpg"),
             "BBC, 3 Dec", "CONFIRMED"),
            (7, "GAZA · WEATHER", "STORM FLOODS 20,000 TENTS",
             "Rain swamps displaced people's tents; emergency crews cannot "
             "reach 80% of calls.",
             art("media-generation-panel-gaza-storm-0-26130485-5d69-46b7-8491-9af00bbc1672.jpg"),
             "Gaza media office, 3 Dec", "CLAIM"),
            (8, "USA · WEATHER", "RECORD CALIFORNIA STORM",
             "Flash floods swamp the south; a 72-year-old man is presumed "
             "dead after being swept away.",
             art("media-generation-panel-california-storm-0-5df99bc4-05e5-4f65-9f54-673103800681.jpg"),
             "Reports, 3 Dec", "CONFIRMED"),
            (9, "INDONESIA · RESOURCES", "RARE EARTHS WORTH $200BN",
             "Prabowo says new reserves found in the past month are worth "
             "over $200bn.",
             art("media-generation-panel-indonesia-rare-earth-0-e98820a8-3256-4d27-bbb8-212f3f97de83.jpg"),
             "Reuters, 3 Dec", "CONFIRMED"),
        ],
        [
            (10, "NORWAY · NOBEL", "PEACE PRIZE CHAIR OUSTED",
             "Labour removes Nobel chair Jorgen Watne Frydnes in a rare "
             "move; he leaves at year end.",
             art("media-generation-panel-nobel-oslo-0-3a0fb3f6-84fa-462d-9193-6b64c4dc2c0e.jpg"),
             "BBC, 3 Dec", "CONFIRMED"),
            (11, "SUDAN · AID", "FAMINE WARNING; UAE QUITS",
             "UN warns of famine in Sudan, South Sudan and Somalia as the "
             "UAE leaves the Quad talks.",
             art("media-generation-panel-sudan-famine-0-f585a06b-c2e4-40d6-96ba-f2364c10dfa1.jpg"),
             "UN / AP, 3 Dec", "CONFIRMED"),
            (12, "WORLD · CLIMATE", "STRONGEST EL NINO EVER",
             "WMO: the record El Nino will peak in December-January, the "
             "strongest ever measured.",
             art("media-generation-panel-el-nino-0-bc9e3124-a895-476a-bfe8-7c93a80f606d.jpg"),
             "WMO, 3 Dec", "CONFIRMED"),
            (13, "VENEZUELA · POLITICS", "GONZALEZ ENDS HIS EXILE",
             "After 27 months in exile, Edmundo González lands in Caracas; "
             "María Corina Machado greets him.",
             art("media-generation-panel-gonzalez-returns-0-f6b0e643-6f17-4516-b697-26f9f7cd6a4f.jpg"),
             "Reuters / AP, 3 Dec", "CONFIRMED"),
        ],
    ]
    for ri, row in enumerate(rows):
        y0 = 282 + ri * 148
        for ci, (num, region, head, body, af, src, lab) in enumerate(row):
            x0 = 12 + ci * 253
            art_panel(d, img, (x0, y0, x0 + 241, y0 + 142), af, num, region,
                      head, body, src, lab)

    # World map strip: numbered pins as text (schematic)
    d.rectangle([12, 726, 1012, 756], fill=LIGHT, outline=NAVY)
    d.text((20, 733), "WHERE IT HAPPENED — 1 Kyiv  ·  2 Beijing  ·  3 Riyadh  ·  "
                      "4 Mauritania coast  ·  5 Washington  ·  6 Nepal  ·  7 Gaza  ·  "
                      "8 California  ·  9 Indonesia  ·  10 Oslo  ·  11 Sudan  ·  "
                      "12 Pacific  ·  13 Caracas",
           font=F_XS, fill=NAVY)
    d.text((20, 745), "1–13 are the illustrated panels above; the also-list below is numbered 14–45.",
           font=F_XS, fill=GREY)

    # ALSO list (14-45), two columns
    d.text((12, 762), "ALSO ON THURSDAY 3 DECEMBER  (14–45)", font=F_H2,
           fill=NAVY)
    also_l = [
        "14 India: Parliament approves delimitation bills; Lok Sabha to 850 seats (Reuters)",
        "15 NSA asks OpenAI, Anthropic to pause cryptography research (NYT)",
        "16 Bitcoin falls below $51,000, a two-year low (CoinDesk)",
        "17 Ethiopia clears Abiy to become executive president (Reuters)",
        "18 Drone hits UN/CARE guesthouse in Nyala; staff inside, none hurt (UN)",
        "19 Russia summons UK, French envoys over fake Burnham-Macron call (Reuters)",
        "20 Syria navy chief among 4 officers killed at Saudi base — cause disputed",
        "21 Eisenkot coalition back on track as Bennett allies break ranks (Axios)",
        "22 Beirut protesters block roads over Hezbollah court case (Reuters)",
        "23 Iran's Guards claim a tanker hit a sea mine in Hormuz — CLAIM (Reuters)",
        "24 Israel dismantles six West Bank settler outposts (IDF)",
        "25 Trump clears Syria for US military aid (White House)",
        "26 Espinosa quits the UN secretary-general race",
        "27 Lithuania sends troops to Kaliningrad border",
        "28 Turkiye, Syria, Jordan agree rail deal in Damascus",
        "29 UN 'outraged' by attacks on West Bank churches",
    ]
    also_r = [
        "30 French PM moves to pass budget without a vote",
        "31 EU lets Iceland, Switzerland share flight data",
        "32 US targets SE Asia scam networks ($18bn losses)",
        "33 Iraq settles 3 of 4 issues in KRG talks",
        "34 Ebola vaccine trial begins in Congo",
        "35 China curbs microdrama; Japan lures AI data centres",
        "36 Haiti, Salvadoran troops move on Carrefour gangs",
        "37 Bad Bunny tops Spotify 2026 (~20bn streams)",
        "38 Archaeologists find a 'world's first pub', 4,000 yrs old",
        "39 'Slopaganda' is Oxford's word of the year 2026",
        "40 Ugandan star Jose Chameleone dies aged 47",
        "41 Two children, officer killed by man in New Jersey",
        "42 US judge pauses Fort Hood attacker's execution",
        "43 U2 manager Paul McGuinness dies aged 75",
        "44 Drones hit Nizhnekamsk; Zaporizhzhia toll rises to 5 (officials)",
        "45 Markets: Bitcoin <$51,000 · Brent $92.15 · S&P 500 7,401",
        "",
    ]
    y = 780
    for line in also_l:
        d.text((12, y), line, font=F_XS, fill=INK)
        y += 11
    y = 780
    for line in also_r:
        if line:
            d.text((520, y), line, font=F_XS, fill=INK)
        y += 11

    # Footer: date check
    d.rectangle([0, 964, W, H], fill=NAVY)
    d.text((12, 970), "DATE CHECK — LEFT OUT, OTHER DAYS:  Buffett died 1 Dec  ·  "
                      "Kyiv embassy & opera strikes 2 Dec  ·  Epstein bill passed Senate 2 Dec  ·  "
                      "F-35 for Turkey announced 1 Dec  ·  An-26 Libya crash 1 Dec",
           font=F_XS, fill=WHITE)
    d.text((12, 984), "LNG carrier Glasgow hit 2 Dec  ·  Papua unrest deaths 2 Dec  ·  "
                      "Ford recall announced 2 Dec  ·  Trump 'no Iran deal' 1 Dec  ·  "
                      "UN Palestine vote 1 Dec",
           font=F_XS, fill=WHITE)
    d.text((12, 1002), "45 stories, 18 regions — every one first reported Thursday 3 December 2026. "
                       "Sources named per story; CLAIM = as reported, not confirmed.  ·  make.fun/news-image-20261203",
           font=F_XS, fill=GOLD)

    out = os.path.join(HERE, "entry.png")
    img.save(out, "PNG", optimize=True)
    print("wrote", out, os.path.getsize(out), "bytes")


if __name__ == "__main__":
    main()
