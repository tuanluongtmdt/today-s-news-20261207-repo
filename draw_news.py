#!/usr/bin/env python3
"""Draw the Monday Brief front page for 7 December 2026 (1024x1024 PNG).

Build-time only: renders entry.png with PIL. The submitted main.py embeds
the finished PNG, so the runtime program needs no fonts and no network.
"""
import textwrap
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 242, 231)
INK = (17, 17, 17)
RULE = (60, 60, 60)
RED = (158, 28, 28)
BLUE = (28, 62, 110)
GREY = (90, 86, 78)
LIGHT = (232, 226, 210)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def F(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, font, width):
    """Greedy word wrap to pixel width."""
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=font) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def para(draw, xy, text, font, width, leading, color=INK):
    x, y = xy
    for line in wrap(draw, text, font, width):
        draw.text((x, y), line, font=font, fill=color)
        y += leading
    return y


def rule(draw, x0, y, x1, w=2, color=RULE):
    draw.line([(x0, y), (x1, y)], fill=color, width=w)


def kicker(draw, x, y, text, color=RED, size=15):
    f = F(SANS_B, size)
    draw.text((x, y), text.upper(), font=f, fill=color)
    return y + size + 6


def source_line(draw, x, y, text, size=13):
    draw.text((x, y), text, font=F(SANS, size), fill=GREY)
    return y + size + 4


# ---------------------------------------------------------------- scenes
def scene_port(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(176, 205, 224))
    d.rectangle([x, y + h * 0.62, x + w, y + h], fill=(38, 84, 124))
    # sun
    d.ellipse([x + w - 52, y + 10, x + w - 18, y + 44], fill=(240, 196, 90))
    # cranes
    for cx in (x + 18, x + 64):
        d.line([(cx, y + h * 0.62), (cx, y + 18)], fill=(40, 40, 40), width=4)
        d.line([(cx, y + 18), (cx + 42, y + 40)], fill=(40, 40, 40), width=4)
    # ship
    d.polygon([(x + 110, y + h * 0.66), (x + 250, y + h * 0.66),
               (x + 235, y + h * 0.88), (x + 125, y + h * 0.88)],
              fill=(120, 40, 40))
    d.rectangle([x + 150, y + h * 0.50, x + 210, y + h * 0.66], fill=(200, 200, 190))
    # missile arc + smoke
    pts = [(x + 30, y + h * 0.30 + i * i * 0.06) for i in range(12)]
    d.line([(x + 30, y + h * 0.30), (x + 105, y + 8)], fill=(255, 255, 255), width=3)
    d.ellipse([x + 100, y + 2, x + 112, y + 14], fill=(255, 120, 40))
    d.ellipse([x + 26, y + h * 0.30 - 4, x + 38, y + h * 0.30 + 8], fill=(220, 220, 220))


def scene_mine(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(214, 178, 128))
    d.polygon([(x, y + h), (x + w * 0.45, y + 8), (x + w, y + h)], fill=(146, 104, 60))
    d.polygon([(x + w * 0.55, y + h), (x + w * 0.8, y + 30), (x + w, y + h)],
              fill=(120, 84, 48))
    d.rectangle([x + w * 0.38, y + h * 0.55, x + w * 0.52, y + h], fill=(40, 26, 14))
    d.ellipse([x + w * 0.42, y + h * 0.55, x + w * 0.48, y + h * 0.62], fill=(20, 14, 8))
    d.rectangle([x + 10, y + h - 22, x + 62, y + h - 8], fill=(180, 60, 30))
    d.ellipse([x + 18, y + h - 10, x + 28, y + h], fill=(20, 20, 20))
    d.ellipse([x + 44, y + h - 10, x + 54, y + h], fill=(20, 20, 20))


def scene_tanker(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(240, 170, 90))
    d.rectangle([x, y + h * 0.68, x + w, y + h], fill=(30, 60, 90))
    d.polygon([(x + 30, y + h * 0.68), (x + w - 30, y + h * 0.68),
               (x + w - 45, y + h * 0.85), (x + 45, y + h * 0.85)], fill=(90, 30, 30))
    d.rectangle([x + w - 90, y + h * 0.48, x + w - 60, y + h * 0.68], fill=(200, 200, 190))
    for fx, fh in ((x + 55, 46), (x + 95, 62), (x + 135, 40)):
        d.polygon([(fx, y + h * 0.68), (fx + 14, y + h * 0.68 - fh),
                   (fx + 28, y + h * 0.68)], fill=(255, 110, 20))
        d.polygon([(fx + 6, y + h * 0.68), (fx + 14, y + h * 0.68 - fh + 16),
                   (fx + 22, y + h * 0.68)], fill=(255, 200, 40))
    d.ellipse([x + w - 60, y + 8, x + w - 30, y + 38], fill=(250, 220, 130))


def scene_village(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(250, 214, 150))
    d.ellipse([x + w - 46, y + 8, x + w - 14, y + 40], fill=(240, 160, 60))
    d.rectangle([x, y + h * 0.66, x + w, y + h], fill=(120, 150, 80))
    for hx, hw in ((x + 14, 62), (x + 92, 70), (x + 178, 58)):
        d.rectangle([hx, y + h * 0.55, hx + hw, y + h * 0.78], fill=(190, 130, 70))
        d.polygon([(hx - 6, y + h * 0.55), (hx + hw / 2, y + h * 0.30),
                   (hx + hw + 6, y + h * 0.55)], fill=(140, 80, 40))
        d.rectangle([hx + hw / 2 - 7, y + h * 0.64, hx + hw / 2 + 7, y + h * 0.78],
                    fill=(60, 40, 20))


def scene_whitehouse(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(170, 195, 225))
    d.rectangle([x + w * 0.18, y + h * 0.42, x + w * 0.82, y + h * 0.9], fill=(245, 245, 240))
    d.ellipse([x + w * 0.38, y + h * 0.18, x + w * 0.62, y + h * 0.48], fill=(245, 245, 240))
    for cx in (0.26, 0.38, 0.50, 0.62, 0.74):
        d.rectangle([x + w * cx - 4, y + h * 0.48, x + w * cx + 4, y + h * 0.9],
                    fill=(210, 210, 200))
    d.rectangle([x, y + h * 0.9, x + w, y + h], fill=(90, 130, 70))
    d.line([(x + w * 0.85, y + 8), (x + w * 0.85, y + h * 0.42)], fill=(40, 40, 40), width=3)
    d.polygon([(x + w * 0.85, y + 8), (x + w * 0.85 + 26, y + 16),
               (x + w * 0.85, y + 24)], fill=(158, 28, 28))


def scene_cyber(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(18, 28, 48))
    for i in range(5):
        yy = y + 12 + i * 18
        d.line([(x + 10, yy), (x + w - 40, yy)], fill=(60, 110, 170), width=2)
        d.ellipse([x + w - 44, yy - 4, x + w - 36, yy + 4], fill=(90, 180, 230))
    d.rounded_rectangle([x + w * 0.32, y + h * 0.30, x + w * 0.68, y + h * 0.85],
                        radius=10, fill=(240, 200, 60))
    d.ellipse([x + w * 0.42, y + h * 0.42, x + w * 0.58, y + h * 0.60],
              outline=(18, 28, 48), width=4)
    d.rectangle([x + w * 0.46, y + h * 0.58, x + w * 0.54, y + h * 0.78],
                fill=(18, 28, 48))


def scene_satellite(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(12, 20, 44))
    for sx, sy in ((x + 20, y + 14), (x + 90, y + 30), (x + 200, y + 12),
                   (x + 150, y + 44), (x + 50, y + 60), (x + 230, y + 52)):
        d.ellipse([sx, sy, sx + 3, sy + 3], fill=(255, 255, 255))
    d.ellipse([x, y + h * 0.70, x + w * 0.42, y + h], fill=(40, 90, 150))
    d.ellipse([x + 8, y + h * 0.76, x + 52, y + h], fill=(60, 140, 90))
    d.rectangle([x + w * 0.52, y + h * 0.26, x + w * 0.72, y + h * 0.50],
                fill=(200, 200, 190))
    d.rectangle([x + w * 0.30, y + h * 0.34, x + w * 0.50, y + h * 0.42],
                fill=(60, 90, 180))
    d.rectangle([x + w * 0.74, y + h * 0.34, x + w * 0.94, y + h * 0.42],
                fill=(60, 90, 180))


def build():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    M = 28  # margin

    # ---- masthead ----
    rule(d, M, 22, W - M, 3)
    d.text((W // 2, 30), "THE MONDAY BRIEF", font=F(SERIF_B, 62),
           fill=INK, anchor="ma")
    rule(d, M, 106, W - M, 2)
    d.text((M, 116), "MONDAY, 7 DECEMBER 2026", font=F(SANS_B, 15), fill=INK)
    d.text((W - M, 116), "WORLD EDITION  •  ONE PAGE, ONE DAY",
           font=F(SANS_B, 15), fill=INK, anchor="ra")
    rule(d, M, 140, W - M, 1)

    # ---- lead story: Houthi missile, Red Sea port ----
    y = 152
    y = kicker(d, M, y, "Lead story  •  Middle East")
    d.text((M, y), "Houthi missile targets", font=F(SERIF_B, 40), fill=INK)
    y += 46
    d.text((M, y), "Red Sea port", font=F(SERIF_B, 40), fill=INK)
    y += 52
    y = para(d, (M, y),
             "A Houthi missile struck toward a Red Sea port on Monday, "
             "the latest attack on shipping in one of the world's busiest "
             "sea lanes, as regional tensions kept insurers and crews on alert.",
             F(SERIF, 19), 610, 26)
    y += 6
    source_line(d, M, y, "Reuters  •  Monday 7 December 2026")
    scene_port(d, W - M - 300, 158, 300, 168)
    d.text((W - M - 300, 332), "A missile arcs over a Red Sea port.",
           font=F(SANS, 12), fill=GREY)
    rule(d, M, 356, W - M, 2)

    # ---- story card helper ----
    def card(x, y, cw, scene, kick, headline, body, source, hsize=20):
        scene(d, x, y, cw, 80)
        yy = y + 88
        yy = kicker(d, x, yy, kick, size=13)
        hf = F(SERIF_B, hsize)
        for line in wrap(d, headline, hf, cw):
            d.text((x, yy), line, font=hf, fill=INK)
            yy += hsize + 5
        yy += 2
        yy = para(d, (x, yy), body, F(SERIF, 14), cw, 19)
        source_line(d, x, yy + 2, source, size=12)
        return yy

    cw = (W - 2 * M - 2 * 16) // 3  # 312
    y1 = 372
    card(M, y1, cw, scene_mine, "South Asia",
         "Pakistan gold-mine attack: foreign workers taken hostage",
         "Gunmen stormed a gold mine in Pakistan, killing guards and "
         "seizing foreign workers as hostages.",
         "Associated Press  •  7 Dec 2026")
    card(M + cw + 16, y1, cw, scene_tanker, "Energy  •  Gulf",
         "Five oil tankers catch fire in the Strait of Hormuz",
         "Five tankers burned in the Strait of Hormuz, the narrow channel "
         "carrying a fifth of the world's seaborne oil, pushing prices higher.",
         "Reuters  •  7 Dec 2026")
    card(M + 2 * (cw + 16), y1, cw, scene_village, "West Africa",
         "54 killed in attacks across five Nigerian villages",
         "Armed attackers killed 54 people in raids on five villages in "
         "Nigeria, the deadliest day of rural violence in the region this year.",
         "Agence France-Presse  •  7 Dec 2026")
    rule(d, M, 640, W - M, 1)

    y2 = 656
    card(M, y2, cw, scene_whitehouse, "United States",
         "Trump names Mike Waltz White House Press Secretary",
         "President Trump named Mike Waltz his new White House Press "
         "Secretary, reshuffling the communications team.",
         "Associated Press  •  7 Dec 2026")
    card(M + cw + 16, y2, cw, scene_cyber, "Security  •  London",
         "MI6 chief warns AI poses serious cyber risks",
         "Britain's MI6 chief warned that artificial intelligence is "
         "sharpening cyber threats from hostile states and criminal gangs.",
         "BBC  •  7 Dec 2026")
    card(M + 2 * (cw + 16), y2, cw, scene_satellite, "Space",
         "China satellite weapon test raises space concerns",
         "China's test of a satellite weapon drew warnings that orbit is "
         "becoming a contested domain, with debris risks for all operators.",
         "Reuters  •  7 Dec 2026")
    rule(d, M, 916, W - M, 2)

    # ---- in brief strip: 5 mini stories ----
    d.text((M, 928), "IN BRIEF", font=F(SANS_B, 16), fill=RED)
    bw = (W - 2 * M - 4 * 12) // 5
    briefs = [
        ("GAMBIA VOTES", "Barrow seeks a third term as Gambians vote.",
         "Al Jazeera  •  7 Dec"),
        ("BOTSWANA", "41 elephants die after a water pump fails.",
         "Reuters  •  7 Dec"),
        ("NEW ZEALAND", "Labour wins a second recount, victory confirmed.",
         "AFP  •  7 Dec"),
        ("JAPAN", "Central bank may raise its rate to 1.5%.",
         "Bloomberg  •  7 Dec"),
        ("FORMULA 1", "Verstappen wins the final race in Abu Dhabi.",
         "AP  •  7 Dec"),
    ]
    by = 952
    for i, (t, b, s) in enumerate(briefs):
        x = M + i * (bw + 12)
        d.text((x, by), t, font=F(SANS_B, 13), fill=BLUE)
        yy = para(d, (x, by + 18), b, F(SERIF, 13), bw, 16)
        d.text((x, yy + 1), s, font=F(SANS, 11), fill=GREY)
        if i < 4:
            d.line([(x + bw + 6, by), (x + bw + 6, by + 52)], fill=LIGHT, width=1)

    img.save("/tmp/entry.png", optimize=True)
    print("saved /tmp/entry.png")


if __name__ == "__main__":
    build()
