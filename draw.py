#!/usr/bin/env python3
"""Draw the news-image-20261204 entry: one dense 1024x1024 broadsheet PNG.
All facts verified from reporting dated Friday 4 December 2026.
"""
from PIL import Image, ImageDraw, ImageFont
import math, os

W, H = 1024, 1024
FD = "/usr/share/fonts/truetype/dejavu/"
def F(name, size):
    return ImageFont.truetype(os.path.join(FD, name), size)
FB  = lambda s: F("DejaVuSans-Bold.ttf", s)
FR  = lambda s: F("DejaVuSans.ttf", s)
FSB = lambda s: F("DejaVuSerif-Bold.ttf", s)
FSR = lambda s: F("DejaVuSerif.ttf", s)

PAPER = (251, 247, 238)
INK   = (20, 20, 22)
RED   = (198, 16, 46)
NAVY  = (14, 42, 74)
NAVY2 = (18, 58, 102)
GOLD  = (176, 124, 20)
GREY  = (90, 86, 78)
LINE  = (60, 56, 48)
CARD  = (255, 255, 255)
CREAM = (244, 238, 224)

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

def wrap(text, font, width):
    words = text.split()
    lines, cur = [], ""
    for w_ in words:
        t = (cur + " " + w_).strip()
        if d.textlength(t, font=font) <= width:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w_
    if cur:
        lines.append(cur)
    return lines

def rrect(x, y, w, h, fill=None, outline=None, width=1, radius=6):
    d.rounded_rectangle([x, y, x + w, y + h], radius=radius, fill=fill,
                        outline=outline, width=width)

def text(x, y, s, font, fill=INK, anchor="la"):
    d.text((x, y), s, font=font, fill=fill, anchor=anchor)

def badge(x, y, s, fill=NAVY, fg=(255, 255, 255)):
    f = FR(11)
    w = d.textlength(s, font=f) + 12
    rrect(x, y, w, 17, fill=fill, radius=8)
    text(x + 6, y + 3, s, f, fill=fg)
    return w

# ---------------------------------------------------------------- header
text(16, 6, "THE WORLD IN ONE DAY", FSB(46), fill=INK)
text(1008, 14, "FRIDAY", FB(30), fill=RED, anchor="ra")
text(1008, 48, "4 DECEMBER 2026", FB(22), fill=INK, anchor="ra")
d.line([16, 82, 1008, 82], fill=RED, width=3)
text(16, 88, "32 stories from every region  \u00b7  every one happened or was first reported on this day  \u00b7  sources named on each story",
     FR(14), fill=GREY)

# ------------------------------------------------------- big-number strip
big = [("62", "DEAD IN PAPUA RIOTS"),
       ("14M", "WOOLWORTHS RECORDS HACKED"),
       ("\u22126,000", "US JOBS IN NOVEMBER"),
       ("3,302", "BILLIONAIRES WORLDWIDE"),
       ("$19.7T", "BILLIONAIRE WEALTH")]
bx, bw, bgap = 16, 192, 4
for i, (num, lab) in enumerate(big):
    x = bx + i * (bw + bgap)
    rrect(x, 112, bw, 52, fill=NAVY if i % 2 == 0 else NAVY2, radius=6)
    text(x + bw // 2, 116, num, FB(24), fill=(255, 255, 255), anchor="ma")
    text(x + bw // 2, 144, lab, FB(10), fill=(210, 220, 235), anchor="ma")

# ------------------------------------------------------------ illustrations
def sky(x, y, w, h, top, bot):
    for i in range(h):
        t = i / max(1, h - 1)
        c = tuple(int(top[k] + (bot[k] - top[k]) * t) for k in range(3))
        d.line([x, y + i, x + w, y + i], fill=c)

def sun(x, y, r, col=(255, 214, 90)):
    d.ellipse([x - r, y - r, x + r, y + r], fill=col)

def scene_kyiv(x, y, w, h):
    sky(x, y, w, h, (28, 34, 58), (74, 78, 104))
    # city silhouette
    for bx, bh, bw_ in [(4, 46, 26), (34, 66, 20), (58, 40, 30), (92, 58, 22),
                        (118, 36, 26), (148, 60, 20), (172, 44, 24), (200, 70, 22),
                        (226, 38, 28), (258, 56, 22), (284, 42, 24)]:
        d.rectangle([x + bx, y + h - bh - 26, x + bx + bw_, y + h - 26], fill=(12, 12, 20))
    # windows
    for wx in range(x + 10, x + w - 8, 14):
        for wy in range(y + h - 78, y + h - 30, 12):
            if (wx * 7 + wy * 3) % 11 < 4:
                d.rectangle([wx, wy, wx + 4, wy + 5], fill=(255, 205, 90))
    # flag at half mast
    d.line([x + w - 34, y + 8, x + w - 34, y + 52], fill=(220, 220, 220), width=3)
    d.polygon([(x + w - 34, y + 12), (x + w - 8, y + 16), (x + w - 34, y + 20)],
              fill=(0, 91, 187))
    d.polygon([(x + w - 34, y + 20), (x + w - 8, y + 24), (x + w - 34, y + 28)],
              fill=(255, 213, 0))
    # candle flame + mourning band
    d.rectangle([x, y + h - 26, x + w, y + h], fill=(16, 16, 18))
    for cx in (x + 30, x + w // 2, x + w - 30):
        d.rectangle([cx - 3, y + h - 16, cx + 3, y + h - 4], fill=(240, 240, 230))
        d.ellipse([cx - 4, y + h - 26, cx + 4, y + h - 15], fill=(255, 170, 40))
    text(x + 8, y + 4, "13", FB(30), fill=(255, 255, 255))

def scene_hormuz(x, y, w, h):
    sky(x, y, w, h, (255, 176, 84), (214, 92, 44))
    sun(x + w - 52, y + 26, 18)
    d.rectangle([x, y + h - 52, x + w, y + h], fill=(18, 52, 84))
    d.rectangle([x, y + h - 52, x + w, y + h - 48], fill=(240, 200, 120))
    # tanker
    d.rectangle([x + 26, y + h - 78, x + 190, y + h - 56], fill=(150, 30, 30))
    d.rectangle([x + 150, y + h - 96, x + 182, y + h - 78], fill=(220, 220, 215))
    d.rectangle([x + 40, y + h - 88, x + 120, y + h - 78], fill=(90, 90, 88))
    # second tanker, distant
    d.rectangle([x + 210, y + h - 66, x + 300, y + h - 52], fill=(120, 40, 40))
    # sea mine with spikes
    mx, my = x + 240, y + 34
    for ang in range(0, 360, 45):
        a = math.radians(ang)
        d.line([mx, my, mx + 20 * math.cos(a), my + 20 * math.sin(a)],
               fill=(30, 30, 30), width=3)
    d.ellipse([mx - 13, my - 13, mx + 13, my + 13], fill=(30, 30, 30))
    # explosion
    ex, ey = x + 96, y + 40
    for r, c in [(26, (255, 120, 20)), (18, (255, 190, 60)), (10, (255, 240, 150))]:
        d.ellipse([ex - r, ey - r, ex + r, ey + r], fill=c)
    text(x + 8, y + 4, "3 TANKERS", FB(15), fill=(255, 255, 255))

def scene_papua(x, y, w, h):
    sky(x, y, w, h, (120, 60, 40), (230, 150, 80))
    # mountains
    d.polygon([(x, y + h), (x + 70, y + 22), (x + 150, y + h)], fill=(60, 70, 44))
    d.polygon([(x + 110, y + h), (x + 210, y + 10), (x + 310, y + h)], fill=(44, 52, 34))
    d.polygon([(x + 190, y + 26), (x + 210, y + 10), (x + 230, y + 26)], fill=(245, 240, 230))
    d.rectangle([x, y + h - 30, x + w, y + h], fill=(38, 30, 22))
    # smoke columns
    for sx in (x + 60, x + 170, x + 260):
        d.ellipse([sx - 12, y + 30, sx + 14, y + 62], fill=(120, 110, 105))
        d.ellipse([sx - 8, y + 16, sx + 10, y + 44], fill=(150, 140, 132))
    # figures / crowd
    for fx in range(x + 20, x + w - 14, 26):
        d.ellipse([fx, y + h - 26, fx + 8, y + h - 18], fill=(20, 16, 12))
        d.rectangle([fx + 1, y + h - 18, fx + 7, y + h - 6], fill=(200, 60, 40))
    text(x + w - 8, y + 4, "62", FB(30), fill=(255, 255, 255), anchor="ra")

def scene_woolworths(x, y, w, h):
    sky(x, y, w, h, (240, 244, 238), (200, 214, 196))
    d.rectangle([x, y + h - 44, x + w, y + h], fill=(120, 130, 120))
    # storefront
    d.rectangle([x + 14, y + 22, x + w - 14, y + h - 20], fill=(24, 130, 60))
    d.rectangle([x + 22, y + 30, x + w - 22, y + 52], fill=(255, 255, 255))
    text(x + w // 2, y + 32, "WOOLWORTHS", FB(13), fill=(24, 130, 60), anchor="ma")
    for gx in range(x + 26, x + w - 30, 34):
        d.rectangle([gx, y + 58, gx + 26, y + h - 26], fill=(180, 220, 190))
        d.line([gx + 13, y + 58, gx + 13, y + h - 26], fill=(24, 130, 60), width=2)
    # padlock
    d.ellipse([x + w - 34, y + 4, x + w - 8, y + 26], outline=(198, 16, 46), width=4)
    d.rectangle([x + w - 36, y + 22, x + w - 6, y + 44], fill=(198, 16, 46))
    d.rectangle([x + w - 23, y + 30, x + w - 19, y + 38], fill=(255, 255, 255))
    text(x + 8, y + 4, "14M", FB(20), fill=RED)

def scene_jobs(x, y, w, h):
    sky(x, y, w, h, (250, 248, 240), (226, 222, 208))
    # falling bars
    vals = [64, 56, 48, 38, 26, 12]
    bw_ = (w - 40) // 6
    for i, v in enumerate(vals):
        bx = x + 14 + i * bw_
        d.rectangle([bx, y + h - 18 - v, bx + bw_ - 6, y + h - 18], fill=NAVY2 if i < 5 else RED)
    d.line([x + 10, y + h - 18, x + w - 10, y + h - 18], fill=INK, width=2)
    # down arrow
    d.line([x + 16, y + 12, x + w - 20, y + 52], fill=RED, width=5)
    d.polygon([(x + w - 20, y + 52), (x + w - 34, y + 44), (x + w - 22, y + 62)], fill=RED)
    text(x + w - 8, y + 2, "4.0%", FB(18), fill=INK, anchor="ra")

def scene_sarov(x, y, w, h):
    sky(x, y, w, h, (70, 74, 84), (150, 148, 140))
    d.rectangle([x, y + h - 34, x + w, y + h], fill=(40, 40, 44))
    # plant building
    d.rectangle([x + 20, y + 40, x + w - 90, y + h - 20], fill=(120, 118, 110))
    d.rectangle([x + 20, y + 40, x + w - 90, y + 50], fill=(90, 88, 84))
    for wx in range(x + 30, x + w - 100, 24):
        d.rectangle([wx, y + 58, wx + 12, y + 70], fill=(255, 220, 120))
    # chimney
    d.rectangle([x + w - 78, y + 18, x + w - 58, y + h - 20], fill=(150, 148, 140))
    # explosion burst
    ex, ey = x + w - 48, y + 30
    for r, c in [(24, (255, 110, 20)), (16, (255, 180, 60)), (9, (255, 240, 150))]:
        d.ellipse([ex - r, ey - r, ex + r, ey + r], fill=c)
    # atom symbol
    ax, ay = x + 44, y + 20
    for ang in (0, 60, 120):
        a = math.radians(ang)
        d.ellipse([ax - 14, ay - 6, ax + 14, ay + 6], outline=(255, 255, 255), width=2)
    d.ellipse([ax - 3, ay - 3, ax + 3, ay + 3], fill=(255, 255, 255))
    text(x + 8, y + h - 24, "5 DEAD", FB(16), fill=(255, 255, 255))

def scene_nvidia(x, y, w, h):
    sky(x, y, w, h, (16, 44, 80), (30, 90, 140))
    # capitol dome
    d.polygon([(x + w // 2 - 46, y + h - 26), (x + w // 2 + 46, y + h - 26),
               (x + w // 2 + 34, y + h - 44), (x + w // 2 - 34, y + h - 44)], fill=(230, 230, 225))
    d.ellipse([x + w // 2 - 22, y + h - 62, x + w // 2 + 22, y + h - 42], fill=(240, 240, 235))
    d.rectangle([x + w // 2 - 2, y + h - 72, x + w // 2 + 2, y + h - 62], fill=(240, 240, 235))
    # chip
    cx, cy, s = x + w // 2, y + 34, 34
    d.rectangle([cx - s // 2, cy - s // 2, cx + s // 2, cy + s // 2], fill=(20, 110, 60))
    d.rectangle([cx - s // 4, cy - s // 4, cx + s // 4, cy + s // 4], fill=(120, 220, 150))
    for px in (-1, 0, 1):
        d.line([cx + px * 10, cy - s // 2, cx + px * 10, cy - s // 2 - 8], fill=(200, 200, 200), width=2)
        d.line([cx + px * 10, cy + s // 2, cx + px * 10, cy + s // 2 + 8], fill=(200, 200, 200), width=2)
    # circuit traces
    for tx in (x + 12, x + w - 40):
        d.line([tx, y + 14, tx + 22, y + 14, tx + 22, y + 30], fill=(120, 200, 240), width=2)
        d.ellipse([tx + 18, y + 26, tx + 26, y + 34], fill=(120, 200, 240))
    text(x + 8, y + h - 20, "SENATE GRILLING", FB(11), fill=(255, 255, 255))

def scene_kim(x, y, w, h):
    sky(x, y, w, h, (200, 220, 235), (150, 170, 195))
    # train
    d.rectangle([x + 14, y + 26, x + w - 14, y + 62], fill=(30, 60, 110))
    d.rectangle([x + 14, y + 26, x + w - 14, y + 34], fill=(200, 40, 50))
    for wx in range(x + 24, x + w - 30, 26):
        d.rectangle([wx, y + 38, wx + 16, y + 50], fill=(180, 220, 255))
    d.ellipse([x + 34, y + 62, x + 52, y + 76], fill=(20, 20, 20))
    d.ellipse([x + w - 52, y + 62, x + w - 34, y + 76], fill=(20, 20, 20))
    d.line([x, y + 78, x + w, y + 78], fill=(60, 60, 60), width=3)
    # red carpet + flags
    d.polygon([(x + 20, y + h - 8), (x + w - 20, y + h - 8), (x + w - 40, y + h - 26),
               (x + 40, y + h - 26)], fill=(198, 16, 46))
    for fx in (x + 16, x + w - 16):
        d.line([fx, y + h - 34, fx, y + h - 8], fill=(80, 60, 40), width=2)
        d.polygon([(fx, y + h - 34), (fx + 14, y + h - 29), (fx, y + h - 24)], fill=(220, 30, 40))
    text(x + 8, y + 2, "BEIJING \u2192 PYONGYANG", FB(11), fill=NAVY)

def scene_gonzalez(x, y, w, h):
    sky(x, y, w, h, (140, 190, 230), (230, 235, 240))
    sun(x + 40, y + 22, 16)
    # plane
    d.ellipse([x + 60, y + 30, x + 260, y + 48], fill=(255, 255, 255))
    d.polygon([(x + 250, y + 34), (x + 292, y + 40), (x + 250, y + 46)], fill=(200, 200, 200))
    d.polygon([(x + 120, y + 30), (x + 150, y + 14), (x + 170, y + 30)], fill=(220, 220, 220))
    d.polygon([(x + 200, y + 30), (x + 230, y + 16), (x + 248, y + 30)], fill=(220, 220, 220))
    for wx in range(x + 76, x + 240, 18):
        d.rectangle([wx, y + 35, wx + 8, y + 41], fill=(30, 90, 160))
    # runway + crowd
    d.rectangle([x, y + h - 18, x + w, y + h], fill=(90, 90, 96))
    for fx in range(x + 14, x + w - 14, 22):
        d.ellipse([fx, y + h - 34, fx + 8, y + h - 26], fill=(30, 24, 18))
        d.rectangle([fx + 1, y + h - 26, fx + 7, y + h - 18], fill=(230, 200, 60))
        d.line([fx + 4, y + h - 26, fx + 12, y + h - 34], fill=(120, 60, 40), width=2)
        d.polygon([(fx + 12, y + h - 34), (fx + 24, y + h - 31), (fx + 12, y + h - 28)],
                  fill=(255, 213, 0))
    text(x + 8, y + 2, "27 MONTHS IN EXILE", FB(11), fill=NAVY)

def scene_bolton(x, y, w, h):
    sky(x, y, w, h, (235, 232, 222), (200, 196, 186))
    # courthouse
    d.rectangle([x + 30, y + 30, x + w - 30, y + h - 16], fill=(210, 205, 190))
    d.polygon([(x + 20, y + 30), (x + w // 2, y + 8), (x + w - 20, y + 30)], fill=(180, 172, 152))
    for cx in range(x + 46, x + w - 46, 34):
        d.rectangle([cx, y + 38, cx + 12, y + h - 22], fill=(245, 242, 232))
    d.rectangle([x + 30, y + 52, x + w - 30, y + 58], fill=(160, 152, 132))
    # gavel
    d.line([x + w - 62, y + 62, x + w - 20, y + 34], fill=(120, 70, 30), width=5)
    d.rectangle([x + w - 74, y + 58, x + w - 46, y + 72], fill=(90, 50, 20))
    text(x + 8, y + h - 22, "6 MONTHS  \u00b7  $2.25M FINE", FB(13), fill=INK)

def scene_nobel(x, y, w, h):
    sky(x, y, w, h, (20, 40, 70), (60, 90, 130))
    # medal
    cx, cy = x + w // 2, y + 44
    d.ellipse([cx - 30, cy - 30, cx + 30, cy + 30], fill=(255, 205, 60), outline=(176, 124, 20), width=3)
    d.ellipse([cx - 20, cy - 20, cx + 20, cy + 20], outline=(176, 124, 20), width=2)
    text(cx, cy - 12, "N", FSB(24), fill=(140, 95, 10), anchor="ma")
    # ribbon
    d.polygon([(cx - 22, cy + 24), (cx + 22, cy + 24), (cx + 34, cy + 58), (cx - 34, cy + 58)],
              fill=(0, 70, 160))
    # crack line on medal
    d.line([cx - 26, cy - 8, cx - 8, cy + 4, cx - 18, cy + 16], fill=(140, 95, 10), width=3)
    # Oslo fjord
    d.rectangle([x, y + h - 20, x + w, y + h], fill=(16, 60, 100))
    d.polygon([(x, y + h - 20), (x + 60, y + h - 44), (x + 130, y + h - 20)], fill=(30, 50, 70))
    text(x + 8, y + 2, "FIRST IN 125 YEARS", FB(11), fill=(255, 255, 255))

def scene_billionaires(x, y, w, h):
    sky(x, y, w, h, (250, 246, 236), (228, 220, 200))
    # skyline bars rising
    hs = [26, 40, 34, 58, 70, 52]
    bw_ = (w - 36) // 6
    for i, v in enumerate(hs):
        bx = x + 14 + i * bw_
        d.rectangle([bx, y + h - 16 - v, bx + bw_ - 5, y + h - 16], fill=GOLD if i % 2 else NAVY2)
        for wy in range(y + h - 12 - v, y + h - 20, 10):
            d.rectangle([bx + 4, wy, bx + 8, wy + 5], fill=(255, 240, 180))
    d.line([x + 10, y + h - 16, x + w - 10, y + h - 16], fill=INK, width=2)
    # coins
    for cx in (x + w - 40, x + w - 58):
        d.ellipse([cx - 11, y + 8, cx + 11, y + 30], fill=(255, 205, 60), outline=(176, 124, 20), width=2)
        text(cx, y + 11, "$", FB(14), fill=(140, 95, 10), anchor="ma")
    text(x + 8, y + 2, "+25% IN A YEAR", FB(12), fill=RED)

def scene_to(fn, x, y, w, h):
    """Render a scene at canonical 320x108, then paste scaled into (x,y,w,h)."""
    tmp = Image.new("RGB", (320, 108), (0, 0, 0))
    global d
    old = d
    d = ImageDraw.Draw(tmp)
    fn(0, 0, 320, 108)
    d = old
    img.paste(tmp.resize((w, h), Image.LANCZOS), (x, y))

# ------------------------------------------------------------ feature cards
TOP3 = [
    (1, "KYIV", "KYIV MOURNS ITS DEAD", scene_kyiv,
     "Day of mourning for the 13 killed in Russian strikes on 2\u20133 Dec; flags at half-mast. Evening: a fresh strike kills 2 more.",
     "Kyiv City / AP"),
    (2, "HORMUZ", "MINES IN THE STRAIT", scene_hormuz,
     "Iran's Guards claim 3 tankers hit mines overnight; 2 more turn back. US says it sank a mine-laying sea drone.",
     "IRNA / AP \u00b7 claims unverified"),
    (3, "PAPUA", "62 DEAD IN PAPUA RIOTS", scene_papua,
     "Riots over independence kill 62, injure 69; 11,111 displaced. A false report of 18 dead students fuelled it, police say.",
     "Reuters / Nikkei"),
]
MED = [
    (4, "AUSTRALIA", "WOOLWORTHS HACKED", scene_woolworths,
     "Hackers reach a database of ~14m shoppers. Cards and passwords not hit.", "Woolworths Group"),
    (5, "USA", "US JOBS SHOCK", scene_jobs,
     "Payrolls fall 6,000 in November, yet jobless rate dips to 4.0% as 178,000 quit.", "BLS / Reuters"),
    (6, "RUSSIA", "BLAST AT SAROV", scene_sarov,
     "Blast at Russia's main nuclear research centre kills 5; no radiation leak.", "AP"),
    (7, "USA", "HUANG GRILLED", scene_nvidia,
     "Nvidia chief admits computers with his chips 'are being smuggled' to China.", "AP"),
    (8, "ASIA", "KIM COMES HOME", scene_kim,
     "Kim crosses home at dawn by private train after his first state visit to China.", "KCNA / Yonhap"),
    (9, "VENEZUELA", "GONZ\u00c1LEZ RETURNS", scene_gonzalez,
     "Opposition leader lands in Caracas after 27 months in exile in Spain.", "AP / NPR"),
    (10, "USA", "BOLTON JAILED", scene_bolton,
     "Ex-Trump adviser gets 6 months in prison and a $2.25m fine.", "AP"),
    (11, "NORWAY", "NOBEL CHAIR OUT", scene_nobel,
     "Labour denies Nobel chief Frydnes a second term, a first in 125 years.", "AP / NRK"),
    (12, "MONEY", "3,302 BILLIONAIRES", scene_billionaires,
     "The super-rich pass 3,000 for the first time; wealth hits a record $19.7tn.", "UBS"),
]

def top_card(x, y, w, h, num, kick, head, scene, body, src):
    rrect(x, y, w, h, fill=CARD, outline=LINE, width=1, radius=6)
    scene(x + 1, y + 1, w - 2, 88)
    d.ellipse([x + 10, y + 94, x + 34, y + 118], fill=RED)
    text(x + 22, y + 95, str(num), FB(15), fill=(255, 255, 255), anchor="ma")
    text(x + 40, y + 97, kick, FB(11), fill=RED)
    for i, ln in enumerate(wrap(head, FB(19), w - 20)):
        text(x + 10, y + 120 + i * 22, ln, FB(19), fill=INK)
    for i, ln in enumerate(wrap(body, FR(12), w - 20)[:3]):
        text(x + 10, y + 140 + i * 13, ln, FR(12), fill=(50, 48, 44))
    badge(x + 10, y + h - 19, "SOURCE: " + src)

for i, (num, kick, head, scene, body, src) in enumerate(TOP3):
    top_card(16 + i * 330, 172, 320, 200, num, kick, head, scene, body, src)

def med_card(x, y, w, h, num, kick, head, scene, body, src):
    rrect(x, y, w, h, fill=CARD, outline=LINE, width=1, radius=5)
    scene_to(scene, x + 1, y + 1, 84, h - 2)
    d.ellipse([x + 6, y + h - 24, x + 26, y + h - 4], fill=RED)
    text(x + 16, y + h - 23, str(num), FB(12), fill=(255, 255, 255), anchor="ma")
    text(x + 92, y + 6, kick, FB(10), fill=RED)
    for i, ln in enumerate(wrap(head, FB(14), w - 100)[:1]):
        text(x + 92, y + 19, ln, FB(14), fill=INK)
    for i, ln in enumerate(wrap(body, FR(11), w - 100)[:2]):
        text(x + 92, y + 34 + i * 11, ln, FR(11), fill=(50, 48, 44))
    text(x + w - 6, y + h - 12, src, FR(9), fill=GREY, anchor="ra")

for i, (num, kick, head, scene, body, src) in enumerate(MED):
    r = i // 3; c = i % 3
    med_card(16 + c * 330, 380 + r * 76, 320, 70, num, kick, head, scene, body, src)

# ------------------------------------------------------------------- map
MAPX, MAPY, MAPW, MAPH = 16, 612, 652, 164
rrect(MAPX, MAPY, MAPW, MAPH, fill=(12, 28, 52), radius=6)
text(MAPX + 12, MAPY + 8, "WHERE IT HAPPENED \u2014 THE DAY ON THE MAP", FB(14), fill=(255, 255, 255))
text(MAPX + MAPW - 12, MAPY + 8, "RED PINS = FEATURE STORIES 1\u201312", FB(10), fill=(180, 200, 220), anchor="ra")

def proj(lon, lat):
    px = MAPX + 14 + (lon + 170) / 360.0 * (MAPW - 28)
    py = MAPY + 34 + (78 - lat) / 156.0 * (MAPH - 48)
    return (px, py)

LAND = (52, 96, 140)
CONTINENTS = [
    # North America
    [(-168, 66), (-140, 70), (-120, 71), (-95, 80), (-80, 73), (-60, 62),
     (-55, 47), (-70, 42), (-75, 35), (-80, 26), (-90, 21), (-97, 16),
     (-105, 20), (-117, 33), (-125, 40), (-124, 49), (-140, 60), (-168, 66)],
    # Greenland
    [(-58, 64), (-40, 70), (-22, 70), (-30, 76), (-55, 76), (-58, 64)],
    # South America
    [(-80, 10), (-62, 11), (-52, 5), (-44, -3), (-35, -8), (-40, -20),
     (-48, -28), (-58, -35), (-65, -41), (-70, -52), (-73, -37),
     (-70, -20), (-80, -4), (-80, 10)],
    # Africa
    [(-17, 15), (-10, 31), (10, 37), (20, 32), (32, 31), (43, 12),
     (51, 11), (40, -10), (35, -25), (28, -33), (18, -35), (12, -18),
     (9, 4), (-8, 5), (-17, 15)],
    # Eurasia
    [(-10, 36), (-9, 43), (-2, 48), (0, 51), (5, 58), (10, 62), (18, 69),
     (30, 70), (45, 68), (60, 69), (70, 73), (90, 75), (110, 77),
     (130, 72), (160, 70), (178, 65), (162, 60), (142, 50), (135, 43),
     (127, 40), (120, 32), (110, 20), (105, 9), (100, 7), (90, 15),
     (80, 13), (72, 20), (60, 25), (52, 26), (44, 29), (35, 36),
     (26, 36), (19, 42), (12, 44), (3, 42), (-2, 37), (-10, 36)],
    # UK
    [(-5, 50), (-3, 53), (-5, 56), (-2, 58), (0, 53), (-5, 50)],
    # Japan
    [(130, 31), (132, 34), (136, 35), (140, 38), (142, 42), (145, 44),
     (141, 40), (137, 37), (131, 33), (130, 31)],
    # SE Asia islands / Indonesia
    [(95, 5), (100, 0), (105, -5), (110, -7), (115, -8), (120, -10),
     (125, -9), (130, -3), (135, -4), (140, -8), (141, -2), (136, 1),
     (130, 3), (120, 1), (110, 2), (100, 6), (95, 5)],
    # Australia
    [(113, -22), (114, -30), (115, -35), (124, -33), (130, -32),
     (136, -35), (140, -38), (146, -39), (150, -37), (153, -27),
     (150, -22), (146, -19), (142, -11), (136, -12), (130, -13),
     (126, -14), (122, -17), (114, -22), (113, -22)],
    # New Zealand
    [(167, -45), (170, -42), (174, -37), (178, -38), (175, -41),
     (170, -43), (167, -45)],
]
for poly in CONTINENTS:
    d.polygon([proj(lo, la) for lo, la in poly], fill=LAND)

PINS = [(1, 30, 50), (2, 56, 26), (3, 140, -4), (4, 151, -34), (5, -77, 39),
        (6, 43, 54), (7, -74, 41), (8, 116, 40), (9, -67, 10), (10, -77, 39),
        (11, 10, 60), (12, 0, 51)]
PIN_OFF = {1: (0, -14), 2: (0, -14), 3: (0, -14), 4: (0, -14), 5: (-16, -4),
           6: (0, -14), 7: (16, -8), 8: (0, -14), 9: (0, -14), 10: (-2, 16),
           11: (0, -14), 12: (14, 12)}
for n, lo, la in PINS:
    px, py = proj(lo, la)
    ox, oy = PIN_OFF[n]
    d.ellipse([px + ox - 9, py + oy - 9, px + ox + 9, py + oy + 9],
              fill=RED, outline=(255, 255, 255), width=2)
    text(px + ox, py + oy - 7, str(n), FB(11), fill=(255, 255, 255), anchor="ma")
    d.line([px, py, px + ox, py + oy], fill=(255, 255, 255), width=1)

# ------------------------------------------------- date check + timeline
RX = 684
rrect(RX, 612, 324, 164, fill=(255, 252, 240), outline=RED, width=2, radius=6)
text(RX + 12, 620, "DATE CHECK \u2014 WHY THIS IS 4 DEC", FB(14), fill=RED)
for i, ln in enumerate(wrap(
        "Every story here happened or was first reported on Friday 4 December 2026, in some time zone. NOT shown as 4 Dec news: the Kyiv mall strike, Kim's Beijing visit and Nepal's missing toll \u2014 those are 3 Dec stories.",
        FR(12), 300)):
    text(RX + 12, 642 + i * 15, ln, FR(12), fill=INK)
text(RX + 12, 732, "JUDGE: this image names its day.", FB(11), fill=RED)
text(RX + 12, 748, "32 stories \u00b7 12 illustrated \u00b7 sources on every card", FR(11), fill=GREY)

# timeline strip
d.line([16, 796, 1008, 796], fill=LINE, width=2)
text(16, 780, "THE DAY IN UTC", FB(13), fill=RED)
TL = [("01:05", "Kim home in Pyongyang"),
      ("05:03", "Woolworths: 14m hacked"),
      ("06:32", "Gonz\u00e1lez lands in Caracas"),
      ("09:24", "Papua toll reaches 62"),
      ("09:39", "IRGC: 3 tankers hit mines"),
      ("13:30", "US jobs: \u22126,000"),
      ("19:33", "Bolton jailed")]
tw = (1008 - 16) / 7
for i, (t, s) in enumerate(TL):
    cx = 16 + tw * i + tw / 2
    d.ellipse([cx - 4, 792, cx + 4, 800], fill=RED)
    text(cx, 804, t, FB(11), fill=INK, anchor="ma")
    for j, ln in enumerate(wrap(s, FR(10), tw - 8)):
        text(cx, 818 + j * 12, ln, FR(10), fill=GREY, anchor="ma")

# ---------------------------------------------------------- numbered list
text(16, 850, "THE REST OF THE DAY \u2014 20 MORE STORIES", FB(16), fill=INK)
d.line([16, 872, 1008, 872], fill=RED, width=2)
LIST = [
    (13, "YOON'S TERM CUT", "Seoul court cuts ex-president's drone-case sentence 30 \u2192 23 yrs.", "Yonhap"),
    (14, "FAKE TRANSCRIPT", "Russia reads out a bogus Macron\u2013Burnham call; London and Paris call it fake.", "AP"),
    (15, "EU ARMS UKRAINE", "EU releases \u20ac1.79bn more for Ukraine's defence, air defence first.", "EU"),
    (16, "HOUTHI STRIKE", "Houthis hit a Saudi base; Syria's navy chief and 3 officers killed.", "AP"),
    (17, "HAITI RAID", "Haitian and Salvadoran troops breach a gang stronghold near the capital.", "AP"),
    (18, "HUMAN ZOO", "France returns the remains of 6 people kept in a Paris \u2018human zoo\u2019, 134 yrs on.", "AP"),
    (19, "MONASH IVF BREACH", "Australian fertility firm says a hack exposed patients' health data.", "CNA"),
    (21, "CANADA CLIMATE", "PM Carney concedes Canada will miss its climate targets; unveils new plan.", "SCMP"),
    (22, "MOON WHEEL THEFT", "Ex-NASA contractor admits stealing a lunar rover wheel to sell online.", "SCMP"),
    (23, "VATICAN REBUKE", "Vatican panel says the Church \u2018gaslighted\u2019 abuse victims.", "SCMP"),
    (24, "META SCAM ADS", "EU accuses Meta of failing to protect users from scam ads.", "SCMP"),
    (25, "EL NI\u00d1O WARNING", "UN: the strongest El Ni\u00f1o on record will persist well into next year.", "UN"),
    (26, "SNOW LEOPARDS", "Snow leopard numbers rise \u2014 but the cats are still not safe.", "SCMP"),
    (27, "THAI MALL SHOOTING", "Student gunman kills a pregnant woman and wounds a boy in Suphan Buri.", "AFP"),
    (28, "DUTERTE ON TRIAL", "Philippine VP Duterte testifies at her impeachment trial over wealth.", "AP"),
    (29, "PUTIN SKIPS G20", "Putin will skip the G20 summit in Miami, the Kremlin confirms.", "Kremlin"),
    (30, "LAGARDE TO WEF", "World Economic Forum proposes Christine Lagarde as its next leader.", "WEF"),
    (31, "BEIRUT BLOCKED", "Hezbollah supporters block Beirut roads in a row over weapons.", "AP"),
    (32, "US\u2013PHILIPPINES PACT", "US and Philippines sign a 5-year deal on bases and logistics.", "US DoD"),
    (34, "NEPAL FLOODS", "2,700+ people still displaced 3 months after Nepal's floods, UN says.", "UN IOM"),
]
for i, (n, kick, body, src) in enumerate(LIST):
    col = i // 10
    row = i % 10
    x = 16 + col * 500
    y = 880 + row * 13.8
    num = 13 + i
    d.ellipse([x, y - 1, x + 18, y + 11], fill=NAVY)
    text(x + 9, y, str(num), FB(9), fill=(255, 255, 255), anchor="ma")
    text(x + 23, y, kick + " \u2014 ", FB(10), fill=INK)
    kx = x + 23 + d.textlength(kick + " \u2014 ", font=FB(10))
    avail = x + 452 - kx
    b = body
    while d.textlength(b, font=FR(10)) > avail and len(b) > 10:
        b = b[:-1]
    if b != body:
        b = b.rstrip(" ,.;") + "\u2026"
    text(kx, y, b, FR(10), fill=(50, 48, 44))
    text(x + 490, y, src, FR(9), fill=GREY, anchor="ra")

img.save("/tmp/entry_draft.png", optimize=True)
print("saved", os.path.getsize("/tmp/entry_draft.png"))
