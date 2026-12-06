#!/usr/bin/env python3
"""Render the NI05 V3 broadsheet (1024x1024) with Pillow. Build-time only.
Architecture modelled on @icantcodefyi's NI05 entry (same layout skeleton),
all headlines, decks, numbers and briefs are original Dec 5 2026 reporting.
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")

NAVY = (10, 30, 64)
NAVY2 = (13, 38, 80)
GOLD = (217, 164, 65)
GOLD_LT = (232, 196, 120)
RED = (200, 16, 46)
RED_DK = (160, 10, 34)
CREAM = (245, 236, 208)
PAPER = (255, 255, 255)
INK = (18, 18, 18)
GREY = (110, 110, 110)
GREY_LT = (200, 200, 200)
GREEN = (16, 120, 60)
AMBER = (176, 120, 0)
YELLOW_BG = (250, 225, 120)
PINK = (251, 227, 227)
PINK_TXT = (140, 20, 30)
SEA = (223, 232, 238)
LAND = (232, 220, 192)

FD = "/usr/share/fonts/truetype/dejavu"


def F(name, size):
    return ImageFont.truetype(os.path.join(FD, name), size)


SERIF_B = lambda s: F("DejaVuSerif-Bold.ttf", s)
SERIF = lambda s: F("DejaVuSerif.ttf", s)
SANS_B = lambda s: F("DejaVuSans-Bold.ttf", s)
SANS = lambda s: F("DejaVuSans.ttf", s)


def wrap(draw, text, font, maxw):
    """Greedy word wrap, returns list of lines."""
    words = text.split()
    lines, cur = [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=font) <= maxw:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def draw_wrapped(draw, x, y, text, font, color, maxw, leading=None, max_lines=None):
    lines = wrap(draw, text, font, maxw)
    if max_lines:
        lines = lines[:max_lines]
    lh = leading or int(font.size * 1.18)
    for ln in lines:
        draw.text((x, y), ln, font=font, fill=color)
        y += lh
    return y


def pill(draw, x, y, text, fill, fg=(255, 255, 255), font=None):
    font = font or SANS_B(10)
    tw = draw.textlength(text, font=font)
    w = int(tw) + 12
    h = 15
    draw.rounded_rectangle([x, y, x + w, y + h], radius=7, fill=fill)
    draw.text((x + 6, y + 2), text, font=font, fill=fg)
    return w


def banner(draw, x, y, w, text, font=None):
    """Red banner stamp across the bottom of a scene."""
    font = font or SANS_B(13)
    draw.rectangle([x, y, x + w, y + 21], fill=RED)
    tw = draw.textlength(text, font=font)
    draw.text((x + (w - tw) / 2, y + 3), text, font=font, fill=(255, 255, 255))


def sky(draw, x, y, w, h, top, bot):
    """Vertical gradient sky."""
    for i in range(h):
        t = i / max(1, h - 1)
        c = tuple(int(top[k] + (bot[k] - top[k]) * t) for k in range(3))
        draw.line([(x, y + i), (x + w, y + i)], fill=c)


def burst(draw, cx, cy, r, color=(255, 150, 30), core=(255, 220, 120)):
    """Explosion burst: spiky star + core circle."""
    import math
    pts = []
    for k in range(16):
        ang = k * math.pi / 8
        rr = r if k % 2 == 0 else r * 0.45
        pts.append((cx + rr * math.cos(ang), cy + rr * math.sin(ang)))
    draw.polygon(pts, fill=color)
    draw.ellipse([cx - r * 0.42, cy - r * 0.42, cx + r * 0.42, cy + r * 0.42], fill=core)


# ---------------- scene painters: each draws inside (x, y, w, h) ----------------

def scene_kyiv(draw, x, y, w, h):
    """Kyiv + Kaniv dam under bombardment: night sky, dam wall, blasts."""
    sky(draw, x, y, w, h, (24, 34, 66), (70, 60, 90))
    # city blocks
    for i, (bx, bw, bh) in enumerate([(0, 26, 34), (30, 20, 48), (54, 30, 28), (88, 22, 44), (114, 26, 36), (144, 30, 52), (178, 24, 30), (206, 28, 40)]):
        draw.rectangle([x + bx, y + h - bh - 26, x + bx + bw, y + h - 26], fill=(30, 34, 52))
        for wy in range(y + h - bh - 20, y + h - 30, 8):
            draw.rectangle([x + bx + 4, wy, x + bx + 8, wy + 4], fill=(255, 200, 90))
    # dam wall + water
    draw.rectangle([x, y + h - 26, x + w, y + h], fill=(52, 78, 110))
    draw.rectangle([x, y + h - 14, x + w, y + h - 8], fill=(90, 140, 180))
    for bx in range(x + 8, x + w - 10, 26):
        draw.rectangle([bx, y + h - 26, bx + 4, y + h - 14], fill=(40, 60, 88))
    burst(draw, x + w * 0.30, y + 34, 17)
    burst(draw, x + w * 0.72, y + 26, 13, color=(255, 110, 40))
    # missile streaks
    draw.line([(x + 40, y + 8), (x + 66, y + 30)], fill=(255, 230, 150), width=2)
    draw.line([(x + w - 30, y + 6), (x + w - 52, y + 24)], fill=(255, 230, 150), width=2)


def scene_gambia(draw, x, y, w, h):
    """Marble vote: a red marble drops into the blue drum, crowd behind."""
    sky(draw, x, y, w, h, (250, 214, 150), (240, 180, 110))
    # sun
    draw.ellipse([x + w - 44, y + 8, x + w - 16, y + 36], fill=(255, 210, 110))
    # crowd heads along the bottom (behind the drum)
    for i, cx in enumerate(range(2, w, 30)):
        c = [(120, 60, 40), (40, 90, 140), (160, 40, 60), (30, 120, 70)][i % 4]
        draw.ellipse([x + cx, y + h - 34, x + cx + 20, y + h - 14], fill=c)
    # ballot drum, centred
    dx = x + w // 2
    draw.rectangle([dx - 26, y + h - 56, dx + 26, y + h - 8], fill=(60, 90, 160))
    draw.ellipse([dx - 26, y + h - 62, dx + 26, y + h - 48], fill=(90, 130, 210))
    draw.ellipse([dx - 8, y + h - 60, dx + 8, y + h - 50], fill=(30, 40, 70))
    # falling marble + dotted path
    for my in range(y + 16, y + h - 66, 12):
        draw.ellipse([dx - 2, my, dx + 2, my + 4], fill=(120, 60, 60))
    draw.ellipse([dx - 9, y + h - 76, dx + 9, y + h - 58], fill=(220, 40, 60))
    draw.ellipse([dx - 9, y + h - 76, dx + 9, y + h - 58], outline=(150, 20, 30), width=2)
    # small drums at the sides
    draw.rectangle([x + 10, y + h - 34, x + 36, y + h - 8], fill=(30, 140, 70))
    draw.rectangle([x + w - 36, y + h - 34, x + w - 10, y + h - 8], fill=(200, 40, 50))


def scene_bitcoin(draw, x, y, w, h):
    """Bitcoin crash: giant gold coin + red falling chart on dark navy."""
    sky(draw, x, y, w, h, (10, 26, 56), (16, 44, 96))
    # big coin right
    cx, cy, r = x + w - 52, y + h // 2 - 6, 44
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(212, 164, 60))
    draw.ellipse([cx - r + 7, cy - r + 7, cx + r - 7, cy + r - 7], outline=(150, 105, 20), width=3)
    f = SANS_B(44)
    draw.text((cx - 14, cy - 25), "B", font=f, fill=(140, 95, 10))
    # red down chart
    pts = [(x + 8, y + 22), (x + 34, y + 30), (x + 58, y + 24), (x + 84, y + 44), (x + 110, y + 40), (x + 138, y + 66), (x + 166, y + 62), (x + 190, y + 92)]
    draw.line(pts, fill=(230, 30, 50), width=4, joint="curve")
    for (px, py) in pts[::2]:
        draw.ellipse([px - 3, py - 3, px + 3, py + 3], fill=(255, 90, 90))
    # small coins
    for (sx, sy, sr) in [(x + 26, y + h - 22, 10), (x + 52, y + h - 16, 7)]:
        draw.ellipse([sx - sr, sy - sr, sx + sr, sy + sr], fill=(190, 145, 45))


def scene_doha(draw, x, y, w, h):
    """Doha Forum skyline at dusk."""
    sky(draw, x, y, w, h, (250, 190, 120), (120, 70, 90))
    # towers, capped so tops stay inside the scene box (the tallest
    # towers used to poke above the card into the lead card above) and
    # inside the right edge (the rightmost tower crossed the border)
    towers = [(8, 18, 62), (34, 14, 84), (54, 22, 50), (82, 16, 74), (104, 20, 58), (130, 14, 88), (150, 24, 46), (174, 18, 66)]
    for (tx, tw, th) in towers:
        th = min(th, h - 20)
        draw.rectangle([x + tx, y + h - th - 18, x + tx + tw, y + h - 18], fill=(52, 52, 78))
        for wy in range(y + h - th - 12, y + h - 24, 9):
            draw.rectangle([x + tx + 3, wy, x + tx + 7, wy + 4], fill=(255, 210, 110))
    # torch tower flame, sitting on the (capped) tallest tower top
    top = y + h - min(88, h - 20) - 18
    draw.polygon([(x + 136, top + 12), (x + 142, top), (x + 148, top + 12)], fill=(255, 170, 40))
    draw.rectangle([x, y + h - 18, x + w, y + h], fill=(70, 90, 110))
    draw.rectangle([x, y + h - 10, x + w, y + h - 6], fill=(120, 160, 190))


def scene_tanker(draw, x, y, w, h):
    """Tanker hit off Fujairah: ship, smoke, fire on the sea."""
    sky(draw, x, y, w, h, (250, 200, 140), (200, 140, 100))
    # sea
    draw.rectangle([x, y + h - 30, x + w, y + h], fill=(40, 90, 130))
    for i in range(0, w - 26, 34):
        draw.arc([x + i, y + h - 24, x + i + 26, y + h - 12], 0, 180, fill=(140, 190, 220), width=2)
    # hull
    draw.polygon([(x + 14, y + h - 62), (x + w - 14, y + h - 62), (x + w - 30, y + h - 30), (x + 30, y + h - 30)], fill=(140, 30, 30))
    draw.rectangle([x + 60, y + h - 88, x + 130, y + h - 62], fill=(240, 240, 230))
    draw.rectangle([x + 66, y + h - 84, x + 78, y + h - 74], fill=(40, 60, 90))
    draw.rectangle([x + 96, y + h - 84, x + 124, y + h - 74], fill=(40, 60, 90))
    # funnel + smoke
    draw.rectangle([x + 150, y + h - 92, x + 164, y + h - 62], fill=(30, 30, 30))
    for (sx, sy, sr, col) in [(x + 170, y + 28, 12, (90, 90, 90)), (x + 180, y + 16, 12, (110, 110, 110)), (x + 186, y + 32, 6, (80, 80, 80))]:
        draw.ellipse([sx - sr, sy - sr, sx + sr, sy + sr], fill=col)
    burst(draw, x + 52, y + h - 70, 14)
    draw.line([(x + 10, y + 10), (x + 60, y + 34)], fill=(60, 60, 60), width=2)


def scene_jet(draw, x, y, w, h):
    """F-16 down near Hormuz: jet side profile, sea, smoke column."""
    sky(draw, x, y, w, h, (240, 180, 120), (150, 110, 90))
    draw.rectangle([x, y + h - 26, x + w, y + h], fill=(50, 100, 130))
    # jet side profile: pointed nose right, fuselage, swept wing, tail
    cx, cy = x + w // 2, y + 38
    draw.polygon([(cx - 70, cy + 4), (cx - 30, cy - 4), (cx + 40, cy - 4), (cx + 72, cy + 4), (cx + 40, cy + 10), (cx - 30, cy + 10)], fill=(60, 64, 72))
    draw.polygon([(cx - 18, cy - 4), (cx + 6, cy - 30), (cx + 22, cy - 4)], fill=(60, 64, 72))
    draw.polygon([(cx - 52, cy + 4), (cx - 66, cy - 18), (cx - 58, cy + 4)], fill=(60, 64, 72))
    draw.ellipse([cx + 44, cy - 3, cx + 60, cy + 3], fill=(140, 200, 230))
    # smoke column from the sea
    for (sx, sy, sr) in [(x + 34, y + h - 40, 10), (x + 30, y + h - 56, 13), (x + 38, y + h - 74, 10)]:
        draw.ellipse([sx - sr, sy - sr, sx + sr, sy + sr], fill=(100, 100, 100))
    burst(draw, x + 34, y + h - 30, 11, color=(255, 140, 30))
    # sun
    draw.ellipse([x + w - 34, y + 8, x + w - 12, y + 30], fill=(255, 220, 130))


def scene_mine(draw, x, y, w, h):
    """Reko Diq mine siege: desert, pit, trucks, dust."""
    sky(draw, x, y, w, h, (250, 220, 170), (220, 170, 110))
    # pit terraces
    draw.polygon([(x, y + h), (x, y + h - 40), (x + w, y + h - 40), (x + w, y + h)], fill=(190, 140, 90))
    draw.polygon([(x, y + h - 40), (x + 40, y + h - 58), (x + w - 40, y + h - 58), (x + w, y + h - 40)], fill=(170, 120, 75))
    draw.polygon([(x + 40, y + h - 58), (x + 80, y + h - 74), (x + w - 80, y + h - 74), (x + w - 40, y + h - 58)], fill=(150, 105, 65))
    # trucks
    for tx in (x + 26, x + w - 62):
        draw.rectangle([tx, y + h - 30, tx + 34, y + h - 18], fill=(230, 190, 60))
        draw.rectangle([tx + 22, y + h - 38, tx + 34, y + h - 30], fill=(200, 160, 40))
        draw.ellipse([tx + 5, y + h - 18, tx + 13, y + h - 10], fill=(30, 30, 30))
        draw.ellipse([tx + 22, y + h - 18, tx + 30, y + h - 10], fill=(30, 30, 30))
    # dust clouds
    for (sx, sy, sr) in [(x + 60, y + 30, 12), (x + 80, y + 20, 15), (x + 110, y + 32, 10)]:
        draw.ellipse([sx - sr, sy - sr, sx + sr, sy + sr], fill=(235, 210, 170))
    # sun
    draw.ellipse([x + w - 40, y + 6, x + w - 14, y + 32], fill=(255, 210, 110))


def scene_gaza(draw, x, y, w, h):
    """Gaza floods: tents in standing water under storm rain."""
    sky(draw, x, y, w, h, (90, 100, 120), (140, 150, 165))
    # rain streaks (start at 6 so the slant stays inside the left edge)
    for i in range(6, w, 18):
        draw.line([(x + i, y + 6), (x + i - 5, y + 22)], fill=(200, 210, 220), width=2)
    # tents
    for i, tx in enumerate([6, 56, 106, 152]):
        c = [(220, 220, 210), (190, 200, 210), (225, 215, 190), (200, 205, 195)][i]
        draw.polygon([(x + tx, y + h - 34), (x + tx + 20, y + h - 58), (x + tx + 40, y + h - 34)], fill=c)
        draw.polygon([(x + tx + 14, y + h - 34), (x + tx + 20, y + h - 46), (x + tx + 26, y + h - 34)], fill=(60, 60, 60))
    # flood water
    draw.rectangle([x, y + h - 24, x + w, y + h], fill=(90, 140, 170))
    for i in range(0, w - 22, 30):
        draw.arc([x + i, y + h - 18, x + i + 22, y + h - 8], 0, 180, fill=(180, 210, 230), width=2)
    # dark clouds (middle cloud lowered 3px: its top used to poke above the scene)
    for (sx, sy, sr) in [(x + 30, y + 12, 16), (x + 60, y + 11, 20), (x + 120, y + 14, 14)]:
        draw.ellipse([sx - sr, sy - sr // 2, sx + sr, sy + sr // 2], fill=(70, 78, 92))


def scene_village(draw, x, y, w, h):
    """Plateau village raids: huts, fire, smoke at dusk."""
    sky(draw, x, y, w, h, (70, 50, 70), (160, 90, 70))
    # huts
    for i, tx in enumerate([8, 62, 116, 154]):
        draw.rectangle([x + tx, y + h - 44, x + tx + 34, y + h - 18], fill=(150, 110, 70))
        draw.polygon([(x + tx - 3, y + h - 44), (x + tx + 17, y + h - 66), (x + tx + 37, y + h - 44)], fill=(110, 75, 45))
    # fires
    burst(draw, x + 88, y + h - 30, 13)
    burst(draw, x + 158, y + h - 24, 10, color=(255, 110, 40))
    # smoke
    for (sx, sy, sr) in [(x + 88, y + 26, 12), (x + 100, y + 16, 15), (x + 158, y + 22, 10)]:
        draw.ellipse([sx - sr, sy - sr, sx + sr, sy + sr], fill=(90, 80, 85))
    draw.rectangle([x, y + h - 18, x + w, y + h], fill=(60, 45, 40))


def scene_plane(draw, x, y, w, h):
    """SpiceJet grounded: airliner parked at the gate, stairs, tarmac."""
    sky(draw, x, y, w, h, (200, 220, 235), (160, 180, 200))
    # terminal
    draw.rectangle([x, y + h - 52, x + w, y + h - 34], fill=(120, 130, 145))
    for i in range(0, w - 26, 26):
        draw.rectangle([x + i + 6, y + h - 48, x + i + 18, y + h - 38], fill=(200, 220, 235))
    # fuselage
    draw.rounded_rectangle([x + 14, y + 26, x + w - 14, y + h - 56], radius=12, fill=(245, 245, 245))
    draw.rectangle([x + 14, y + h - 66, x + w - 14, y + h - 60], fill=(220, 60, 40))
    for i in range(30, w - 20, 22):
        draw.ellipse([x + i, y + 38, x + i + 8, y + 46], fill=(40, 80, 120))
    # tail
    draw.polygon([(x + w - 44, y + 26), (x + w - 30, y + 2), (x + w - 18, y + 26)], fill=(220, 60, 40))
    # wing + stairs
    draw.polygon([(x + 60, y + h - 56), (x + 120, y + h - 56), (x + 100, y + h - 38), (x + 70, y + h - 38)], fill=(210, 210, 210))
    draw.rectangle([x + 150, y + h - 56, x + 158, y + h - 34], fill=(90, 90, 90))
    draw.rectangle([x, y + h - 34, x + w, y + h], fill=(80, 84, 90))
    draw.line([(x + 10, y + h - 12), (x + w - 10, y + h - 12)], fill=(220, 220, 60), width=2)


def scene_forthood(draw, x, y, w, h):
    """Fort Hood: flag at half-mast over the base gate at dawn."""
    sky(draw, x, y, w, h, (240, 200, 150), (190, 140, 110))
    # gate + wall
    draw.rectangle([x, y + h - 46, x + w, y + h - 18], fill=(150, 140, 120))
    draw.rectangle([x + 8, y + h - 66, x + 26, y + h - 18], fill=(120, 110, 95))
    draw.rectangle([x + w - 26, y + h - 66, x + w - 8, y + h - 18], fill=(120, 110, 95))
    draw.text((x + w // 2 - 30, y + h - 42), "FORT HOOD", font=SANS_B(11), fill=(60, 55, 45))
    # flagpole + flag at half-mast
    draw.rectangle([x + w // 2 - 1, y + 8, x + w // 2 + 1, y + h - 46], fill=(70, 70, 70))
    draw.rectangle([x + w // 2 + 2, y + 22, x + w // 2 + 52, y + 44], fill=(180, 30, 40))
    for i in range(7):
        draw.line([(x + w // 2 + 2, y + 24 + i * 3), (x + w // 2 + 52, y + 24 + i * 3)], fill=(255, 255, 255), width=1)
    draw.rectangle([x + w // 2 + 2, y + 22, x + w // 2 + 20, y + 33], fill=(30, 40, 90))
    draw.rectangle([x, y + h - 18, x + w, y + h], fill=(90, 85, 75))


def scene_cricket(draw, x, y, w, h):
    """WBBL final: bat, ball and stumps on the green."""
    sky(draw, x, y, w, h, (150, 200, 240), (120, 180, 220))
    # outfield + pitch
    draw.rectangle([x, y + h - 46, x + w, y + h], fill=(60, 150, 80))
    draw.rectangle([x + w // 2 - 26, y + h - 46, x + w // 2 + 26, y + h - 8], fill=(210, 185, 140))
    # stumps
    for sx in (x + w // 2 - 14, x + w // 2 - 2, x + w // 2 + 10):
        draw.rectangle([sx, y + h - 40, sx + 4, y + h - 18], fill=(240, 220, 130))
    draw.rectangle([x + w // 2 - 14, y + h - 43, x + w // 2 + 14, y + h - 40], fill=(240, 220, 130))
    # bat (angled)
    draw.polygon([(x + 30, y + 66), (x + 52, y + 30), (x + 62, y + 36), (x + 42, y + 72)], fill=(230, 200, 150))
    draw.rectangle([x + 52, y + 22, x + 58, y + 34], fill=(120, 80, 40))
    # ball
    draw.ellipse([x + w - 44, y + 22, x + w - 28, y + 38], fill=(200, 30, 40))
    draw.arc([x + w - 44, y + 22, x + w - 28, y + 38], 300, 60, fill=(255, 255, 255), width=1)
    # crowd band
    for i, cx in enumerate(range(4, w - 18, 26)):
        draw.ellipse([x + cx, y + h - 62, x + cx + 18, y + h - 46], fill=[(200, 60, 60), (60, 90, 200), (240, 200, 60)][i % 3])


def scene_march(draw, x, y, w, h):
    """Venezuela march: crowd with flags before a church tower."""
    sky(draw, x, y, w, h, (250, 215, 160), (220, 170, 120))
    # church tower
    draw.rectangle([x + w // 2 - 16, y + 6, x + w // 2 + 16, y + h - 44], fill=(240, 230, 210))
    draw.polygon([(x + w // 2 - 20, y + 10), (x + w // 2, y + 2), (x + w // 2 + 20, y + 10)], fill=(180, 60, 50))
    draw.ellipse([x + w // 2 - 7, y + 26, x + w // 2 + 7, y + 44], fill=(60, 60, 80))
    # crowd (range stops at w-22: the body rects are 24 wide and the
    # last one used to poke past the card's right border)
    for i, cx in enumerate(range(4, w - 22, 28)):
        c = [(200, 60, 60), (60, 90, 200), (240, 200, 60), (40, 140, 80)][i % 4]
        draw.ellipse([x + cx, y + h - 52, x + cx + 20, y + h - 32], fill=c)
        draw.rectangle([x + cx - 2, y + h - 34, x + cx + 22, y + h - 12], fill=c)
    # flags on sticks
    for (fx, col) in [(x + 30, (250, 210, 40)), (x + w - 40, (200, 40, 50)), (x + w // 2 + 34, (40, 90, 200))]:
        draw.line([(fx, y + h - 52), (fx, y + h - 78)], fill=(70, 70, 70), width=2)
        draw.polygon([(fx, y + h - 78), (fx + 18, y + h - 72), (fx, y + h - 66)], fill=col)
    draw.rectangle([x, y + h - 12, x + w, y + h], fill=(120, 100, 80))


def draw_map(draw, x, y, w, h):
    """Stylised world map with 13 numbered pins (equirectangular approx)."""
    draw.rectangle([x, y, x + w, y + h], fill=SEA)
    # continents as rough polygons (lon -170..190 -> x, lat 75..-55 -> y)
    def P(lon, lat):
        return (x + (lon + 170) / 360 * w, y + (75 - lat) / 130 * h)
    conts = [
        [(-168, 66), (-140, 70), (-125, 72), (-110, 68), (-95, 66), (-80, 70), (-60, 60), (-55, 47), (-70, 42), (-75, 35), (-80, 26), (-90, 20), (-97, 16), (-105, 20), (-120, 32), (-125, 48), (-150, 60), (-168, 66)],
        [(-80, 10), (-60, 8), (-50, 0), (-40, -5), (-35, -15), (-45, -25), (-55, -35), (-65, -45), (-70, -55), (-72, -35), (-75, -20), (-80, -5), (-80, 10)],
        [(-10, 36), (0, 44), (10, 45), (20, 44), (28, 45), (30, 41), (22, 38), (12, 38), (3, 43), (-8, 43), (-10, 36)],
        [(-17, 15), (-10, 30), (0, 35), (10, 37), (20, 32), (30, 31), (35, 28), (43, 12), (51, 11), (48, 0), (40, -10), (35, -20), (30, -30), (20, -35), (15, -25), (12, -10), (8, 4), (-8, 5), (-17, 15)],
        [(30, 70), (60, 70), (90, 72), (120, 73), (150, 70), (170, 66), (180, 65), (160, 60), (140, 40), (130, 30), (120, 20), (110, 10), (100, 8), (95, 15), (90, 22), (80, 20), (75, 10), (70, 20), (60, 25), (50, 30), (40, 45), (35, 55), (30, 70)],
        [(113, -22), (130, -12), (142, -11), (150, -22), (153, -27), (150, -37), (140, -38), (130, -32), (122, -34), (114, -30), (113, -22)],
    ]
    for poly in conts:
        draw.polygon([P(lo, la) for lo, la in poly], fill=LAND)
    pins = {  # lon, lat per story
        1: (31, 50), 2: (-16, 13), 3: (-30, 0), 4: (51, 25), 5: (56, 25),
        6: (57, 26), 7: (66, 29), 8: (34, 31), 9: (9, 9), 10: (77, 28),
        11: (-98, 31), 12: (151, -34), 13: (-69, 10),
    }
    # Gulf cluster (4, 5, 6, 7, 10) plus Kyiv/Gaza (1, 8) and Gambia (2)
    # sit within a few px of each other at this scale, so those pins are
    # spread onto two staggered rows with a leader line from a small
    # anchor dot at the true location. Pins 3, 9, 11, 12, 13 sit at
    # their true positions. Min centre distance between display pins
    # is 18px (r=7 circles), so every number 1-13 reads individually.
    offsets = {  # display (dx, dy) from true position
        1: (-11, -4), 2: (3, -10), 4: (10, -16), 5: (7, 22),
        6: (-16, 23), 7: (16, -14), 8: (7, -13), 10: (26, -14),
    }
    for n, (lo, la) in pins.items():
        px, py = P(lo, la)
        ox, oy = offsets.get(n, (0, 0))
        dx, dy = px + ox, py + oy
        if (ox, oy) != (0, 0):
            draw.line([(px, py), (dx, dy)], fill=(90, 90, 90), width=1)
            draw.ellipse([px - 2, py - 2, px + 2, py + 2], fill=RED)
        draw.ellipse([dx - 7, dy - 7, dx + 7, dy + 7], fill=RED, outline=(255, 255, 255), width=1)
        f = SANS_B(8)
        tw = draw.textlength(str(n), font=f)
        draw.text((dx - tw / 2, dy - 5), str(n), font=f, fill=(255, 255, 255))


# ---------------- content: original Dec 5 2026 reporting ----------------

TICKER = "Missiles hit Kyiv and Kaniv  •  Gambia votes by marble  •  Bitcoin sinks below $41,500  •  Tanker struck off Fujairah"

NUMBERS = [
    ("123", "drones over Kyiv"),
    ("1,773", "polling stations in Gambia"),
    ("950", "workers out of Reko Diq"),
    ("30+", "dead in one Plateau village"),
    ("6", "planes left at SpiceJet"),
    ("$1,280", "Ether's low"),
]

TIMELINE = [
    ("05:49", "M6.1 quake, East Pacific"),
    ("08:00", "Gambia polls open"),
    ("13:03", "Bitcoin $41,500"),
    ("17:00", "Gambia polls close"),
    ("19:00", "Fort Hood execution"),
]

# (num, scene_fn, banner, region, headline, deck, why, sources, status)
LEADS = [
    (1, scene_kyiv, "4 KILLED · DAM ROAD SHUT", "UKRAINE · WAR",
     "Russian barrage hits Kyiv and Kaniv, killing 4",
     "123 drones and 25 cruise missiles overnight, Zelenskyy says; traffic over the Kaniv dam halted after strikes.",
     "The dam carries a main road south of Kyiv; gas sites were hit too.",
     "KYIV INDEPENDENT · UKRINFORM", "CONFIRMED"),
    (2, scene_gambia, "1.15M VOTERS", "THE GAMBIA · ELECTION",
     "Gambia votes by marble as Barrow seeks a 3rd term",
     "Seven candidates, no run-off; long queues at 1,773 polling stations.",
     "Results due Sunday; six rivals stand against Barrow.",
     "AL JAZEERA · DW · ANADOLU", "CONFIRMED"),
    (3, scene_bitcoin, "$41,500 · -6%", "MARKETS · CRYPTO",
     "Bitcoin sinks below $41,500 on encryption fears",
     "First under $50,000 since 2024; Ether fell to about $1,280.",
     "Half its value gone in a month; miners and funds sold into the slide.",
     "COINBASE · KRAKEN · YAHOO", "DATA"),
]

# (num, scene_fn, banner, region, headline, deck, sources, status)
CARDS = [
    (4, scene_doha, "600,000+ DEAD", "QATAR · DOHA FORUM",
     "MI6: Russia's war dead pass 600,000",
     "The chief told the Doha Forum, which opened on Saturday.",
     "THE HINDU · DAWN", "CONFIRMED"),
    (5, scene_tanker, "33 CREW SAFE", "UAE · SHIPPING",
     "Indian tanker struck by projectile off Fujairah",
     "Fire out; second tanker hit there in two days.",
     "THE HINDU · IANS", "CONFIRMED"),
    (6, scene_jet, "IRAN'S CLAIM", "IRAN · US",
     "Iran says friendly fire downed the US F-16",
     "Jet fell Friday, pilot rescued; US says cause under study.",
     "CBS · AL JAZEERA · TASS", "CLAIM"),
    (7, scene_mine, "8 DEAD · HOSTAGES", "PAKISTAN · BALOCHISTAN",
     "Gunmen seize mine workers at Reko Diq",
     "About 30 held; 8 killed before troops shot all 7 attackers.",
     "BBC · DAWN · DW", "CONFIRMED"),
    (8, scene_gaza, "12 CAMPS FLOODED", "GAZA · WEATHER",
     "Storms flood 12 tent camps in Gaza",
     "Over 4,000 people hit; WHO warns of meningitis.",
     "AL JAZEERA · ANADOLU", "CONFIRMED"),
    (9, scene_village, "1,000+ HOMES BURNT", "NIGERIA · PLATEAU",
     "Dozens killed in Plateau village raids",
     "Locals count 30+ dead in one village; police confirm 5.",
     "ANADOLU · EFE", "REPORTED"),
    (10, scene_plane, "GROUNDED 5-10 DEC", "INDIA · AVIATION",
     "SpiceJet grounds every scheduled flight",
     "Fuel costs bite; the airline is down to 6 planes.",
     "DW · THE HINDU", "CONFIRMED"),
    (11, scene_forthood, "19:00 UTC", "USA · JUSTICE",
     "Fort Hood shooter executed by firing squad",
     "Hasan killed 13 in 2009; first US military execution since 1961.",
     "NBC · CBS", "CONFIRMED"),
    (12, scene_cricket, "1 WICKET, 1 BALL", "AUSTRALIA · CRICKET",
     "Sixers win WBBL final off the last ball",
     "Beat Perth by one wicket for a record 3rd title.",
     "ABC AUSTRALIA", "REPORTED"),
    (13, scene_march, "FIRST JOINT RALLY", "VENEZUELA · POLITICS",
     "Machado and González march for elections",
     "At the Coromoto pilgrimage, two days after his return.",
     "LA PATILLA · EL ESPAÑOL", "CONFIRMED"),
]

BRIEFS = [
    (14, "Moscow: Kremlin calls talks with Europeans 'pointless'"),
    (15, "Doha: Lavrov — Ukraine will 'never' join NATO"),
    (16, "Zaporizhzhia: IAEA says reactor repairs to start"),
    (17, "Washington: Mike Waltz named press secretary"),
    (18, "Doha: Qatar hails Gaza ceasefire as 'holding'"),
    (19, "Hormuz: Guards say seized US drone boat (CLAIM)"),
    (20, "Riyadh: Houthi missile hits a Saudi port"),
    (21, "Beirut: Hezbollah backers hold 'day of rage', 4th day"),
    (22, "Addis Ababa: Ethiopia backs Abiy presidential system"),
    (23, "Taipei: Lai — bigger defence budget 'not provocation'"),
    (24, "Islamabad: Berlin envoy begins Pakistan–China tour"),
    (25, "Wamena: army Hercules evacuate Papua residents"),
    (26, "Canary Is.: 365 migrants land overnight in 7 boats"),
    (27, "Havana: leaflets dropped over the city; Cuba protests"),
    (28, "Montevideo: Lula warns Mercosur is at a 'red line'"),
    (29, "New Delhi: RBI lifts rates to 6%"),
    (30, "Paris: OECD lifts 2026 global growth to 3.2%"),
    (31, "New York: Nvidia slides 7.8% as AI stocks fall"),
    (32, "Pacific: M6.1 quake in the East Pacific Rise, no damage"),
    (33, "Geneva: chess title rest day; Sindarov leads 5.5–3.5"),
    (34, "Kashmir: season's first snow; smog eases"),
    (35, "Aachen: Carney wins 2027 Charlemagne Prize"),
    (36, "Melbourne: Niemann leads Australian Open by 4"),
    (37, "Abu Dhabi: Norris fastest in last F1 practice"),
]

EXCLUDED = "LEFT OUT, NOT 5 DEC:  4 Dec F-16 crash  ·  US jobs −6,000  ·  Bolton jailed  ·  Fujian tunnel fire  ·  Papua toll 64  ·  3 Dec Sarov blast"

REGION_COUNTS = "Middle East 4  ·  Europe 1  ·  Asia 2  ·  Africa 2  ·  Oceania 1  ·  Latin Am. 1  ·  N. America 1  ·  Global 1"
MAP_NOTE = "3 is worldwide; 5 and 6 sit beside 4 in the Gulf."

FOOTER = "Every story happened or was first reported Sat 5 Dec 2026. Scenes are drawn.  CONFIRMED: 2+ outlets  ·  REPORTED: one outlet or local count  ·  CLAIM: one side, unverified  ·  DATA: market prices"

STATUS_FILL = {"CONFIRMED": GREEN, "REPORTED": (176, 120, 0), "CLAIM": (150, 100, 0), "DATA": (40, 90, 180)}


# ---------------- layout ----------------

def num_pin(draw, x, y, n, r=11):
    draw.ellipse([x - r, y - r, x + r, y + r], fill=RED, outline=(255, 255, 255), width=2)
    f = SANS_B(12)
    tw = draw.textlength(str(n), font=f)
    draw.text((x - tw / 2, y - 8), str(n), font=f, fill=(255, 255, 255))


def draw_lead_card(draw, cx, cy, cw, ch, item):
    n, fn, banner_txt, region, headline, deck, why, sources, status = item
    draw.rectangle([cx, cy, cx + cw, cy + ch], fill=PAPER, outline=(190, 190, 190), width=1)
    scene_h = 122
    fn(draw, cx + 1, cy + 1, cw - 2, scene_h)
    num_pin(draw, cx + 16, cy + 16, n)
    banner(draw, cx + 1, cy + scene_h - 20, cw - 2, banner_txt)
    y = cy + scene_h + 7
    draw.text((cx + 8, y), region, font=SANS_B(11), fill=RED)
    y += 15
    y = draw_wrapped(draw, cx + 8, y, headline, SERIF_B(19), INK, cw - 16, leading=21, max_lines=2)
    y += 3
    y = draw_wrapped(draw, cx + 8, y, deck, SANS(11), (40, 40, 40), cw - 16, leading=13, max_lines=2)
    y += 4
    # WHY IT MATTERS
    why_lines = wrap(draw, "WHY IT MATTERS " + why, SANS(10), cw - 16)
    why_lines = why_lines[:2]
    for i, ln in enumerate(why_lines):
        if i == 0:
            tag = "WHY IT MATTERS "
            draw.text((cx + 8, y), tag, font=SANS_B(10), fill=INK)
            tw = draw.textlength(tag, font=SANS_B(10))
            draw.text((cx + 8 + tw, y), ln[len(tag):], font=SANS(10), fill=(40, 40, 40))
        else:
            draw.text((cx + 8, y), ln, font=SANS(10), fill=(40, 40, 40))
        y += 12
    # source + pill at card bottom, pill right-aligned (single draw)
    sy = cy + ch - 19
    sf = SANS_B(10)
    pw = int(draw.textlength(status, font=sf)) + 12
    draw.text((cx + 8, sy), sources, font=SANS(9), fill=GREY)
    pill(draw, cx + cw - 8 - pw, sy - 1, status, STATUS_FILL[status], font=sf)


def draw_card(draw, cx, cy, cw, ch, item):
    n, fn, banner_txt, region, headline, deck, sources, status = item
    draw.rectangle([cx, cy, cx + cw, cy + ch], fill=PAPER, outline=(190, 190, 190), width=1)
    scene_h = 96
    fn(draw, cx + 1, cy + 1, cw - 2, scene_h)
    num_pin(draw, cx + 14, cy + 14, n, r=10)
    banner(draw, cx + 1, cy + scene_h - 19, cw - 2, banner_txt, font=SANS_B(11))
    y = cy + scene_h + 6
    draw.text((cx + 7, y), region, font=SANS_B(10), fill=RED)
    y += 14
    y = draw_wrapped(draw, cx + 7, y, headline, SERIF_B(14), INK, cw - 14, leading=16, max_lines=2)
    y += 3
    y = draw_wrapped(draw, cx + 7, y, deck, SANS(10), (40, 40, 40), cw - 14, leading=12, max_lines=2)
    sy = cy + ch - 18
    draw.text((cx + 7, sy), sources, font=SANS(8), fill=GREY)
    tw = draw.textlength(sources, font=SANS(8))
    pill(draw, cx + 7 + tw + 6, sy - 1, status, STATUS_FILL[status], font=SANS_B(8))


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- masthead ----
    d.rectangle([0, 0, W, 102], fill=NAVY)
    d.text((14, 8), "THE WORLD IN ONE DAY", font=SANS_B(15), fill=GOLD)
    d.text((12, 28), "Saturday 5 December 2026", font=SERIF_B(58), fill=(255, 255, 255))
    rb = ["37 STORIES · 8 REGIONS", "EVERY STORY DATED SAT 5 DEC", "TIMES UTC"]
    ry = 10
    for ln in rb:
        f = SANS_B(13)
        tw = d.textlength(ln, font=f)
        d.text((W - 12 - tw, ry), ln, font=f, fill=(255, 255, 255))
        ry += 17
    d.line([(0, 102), (W, 102)], fill=GOLD, width=2)

    # ---- ticker ----
    d.text((12, 108), TICKER, font=SANS_B(14), fill=INK)

    # ---- numbers band ----
    d.rectangle([0, 126, W, 172], fill=NAVY)
    d.text((12, 134), "THE DAY IN", font=SANS_B(11), fill=GOLD_LT)
    d.text((12, 148), "NUMBERS", font=SANS_B(11), fill=GOLD_LT)
    cell_w = (W - 130) / 6
    for i, (num, cap) in enumerate(NUMBERS):
        x = 118 + i * cell_w
        if i:
            d.line([(x - 8, 134), (x - 8, 166)], fill=(70, 90, 130), width=1)
        d.text((x, 132), num, font=SANS_B(24), fill=(255, 255, 255))
        d.text((x, 158), cap, font=SANS(9), fill=(190, 200, 215))

    # ---- timeline ----
    d.rectangle([0, 172, W, 190], fill=CREAM)
    tx = 12
    tf_t, tf_l = SANS_B(11), SANS(11)
    for i, (t, label) in enumerate(TIMELINE):
        if i:
            d.text((tx, 176), "•", font=tf_l, fill=GREY)
            tx += 14
        tw = d.textlength(t, font=tf_t)
        d.text((tx, 176), t, font=tf_t, fill=RED)
        tx += tw + 5
        tw2 = d.textlength(label, font=tf_l)
        d.text((tx, 176), label, font=tf_l, fill=INK)
        tx += tw2 + 14

    # ---- leads ----
    lw = 328
    for i, item in enumerate(LEADS):
        draw_lead_card(d, 10 + i * (lw + 10), 190, lw, 272, item)

    # ---- rows 2 and 3 ----
    cw = 194
    for i, item in enumerate(CARDS[:5]):
        draw_card(d, 10 + i * (cw + 8), 470, cw, 202, item)
    for i, item in enumerate(CARDS[5:]):
        draw_card(d, 10 + i * (cw + 8), 680, cw, 202, item)

    # ---- bottom: map + briefs ----
    d.text((10, 892), "WHERE IT HAPPENED", font=SANS_B(11), fill=INK)
    draw_map(d, 10, 906, 320, 62)
    d.text((10, 970), "Middle East 4  ·  Europe 1  ·  Asia 2  ·  Africa 2", font=SANS(8), fill=GREY)
    d.text((10, 980), "Oceania 1  ·  Latin Am. 1  ·  N. America 1  ·  Global 1", font=SANS(8), fill=GREY)
    bx = 344
    d.text((bx, 892), "ALSO ON SATURDAY 5 DECEMBER", font=SANS_B(11), fill=INK)
    rt = "24 MORE"
    tw = d.textlength(rt, font=SANS_B(11))
    d.text((W - 12 - tw, 892), rt, font=SANS_B(11), fill=RED)
    # ALSO ON: 3 columns x 8 rows, 7pt with 10px row step (1.43x leading,
    # so no two lines can touch; 8pt at the old 7px step collided).
    # Column width 220px fits every brief at 7pt (longest total 216px).
    col_w = 220
    for j, (n, txt) in enumerate(BRIEFS):
        col = j // 8
        row = j % 8
        x = bx + col * (col_w + 4)
        y = 908 + row * 10
        d.text((x, y), f"{n}", font=SANS_B(7), fill=RED)
        d.text((x + 13, y), txt, font=SANS(7), fill=INK)

    # ---- EXCLUDED band ----
    d.rectangle([0, 994, W, 1010], fill=PINK)
    d.text((10, 997), EXCLUDED, font=SANS_B(10), fill=PINK_TXT)

    # ---- footer ----
    d.text((10, 1013), FOOTER, font=SANS(9), fill=GREY)

    img.save(OUT)
    print("saved", OUT, os.path.getsize(OUT), "bytes")


if __name__ == "__main__":
    main()
