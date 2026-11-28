#!/usr/bin/env python3
"""make_og.py — og.png 1200x630 share card for Fuego de Brasa (Gettysburg PA).
Coal-dark field with an ember radial glow under the wordmark, flame line mark,
cream serif wordmark, ember coal-dot row along the bottom. Shop identity only —
no builder tokens. Hard fit assertions."""
import os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "public", "og.png")

W, H = 1200, 630
COAL = (22, 16, 13)
COAL2 = (35, 23, 17)
CREAM = (244, 231, 211)
EMBER = (226, 87, 31)
FLAME = (245, 166, 35)
DIM = (195, 170, 141)
RUST = (138, 74, 36)

def SERIF(size):
    cands = [
        "/System/Library/Fonts/Supplemental/Iowan Old Style Bold.ttf",
        "/System/Library/Fonts/Supplemental/Georgia Bold.ttf",
        "/System/Library/Fonts/Times.ttc",
    ]
    for c in cands:
        if os.path.exists(c):
            try:
                return ImageFont.truetype(c, size)
            except OSError:
                continue
    return ImageFont.load_default()

def SANS(size):
    cands = [
        "/System/Library/Fonts/Supplemental/Arial Bold.ttf",
        "/System/Library/Fonts/Supplemental/Helvetica Bold.ttf",
    ]
    for c in cands:
        if os.path.exists(c):
            try:
                return ImageFont.truetype(c, size)
            except OSError:
                continue
    return ImageFont.load_default()

img = Image.new("RGB", (W, H), COAL)
dr = ImageDraw.Draw(img)

# vertical coal gradient
for y in range(H):
    t = y / max(1, H - 1)
    r = int(COAL[0] + (COAL2[0] - COAL[0]) * t)
    g = int(COAL[1] + (COAL2[1] - COAL[1]) * t)
    b = int(COAL[2] + (COAL2[2] - COAL[2]) * t)
    dr.line([(0, y), (W, y)], fill=(r, g, b))

# ember radial glow centered under the wordmark line (per-row horizontal falloff)
GX, GY, GR = W // 2, 430, 560
for y in range(H):
    dy = y - GY
    if abs(dy) > GR:
        continue
    rowfall = (1 - (dy / GR) ** 2) ** 1.4
    for x0, x1, seg in [(0, W, 1.0)]:
        span = int(GR * 1.55 * rowfall)
        cx = GX
        xa, xb = max(0, cx - span), min(W, cx + span)
        for x in range(xa, xb):
            dx = (x - cx) / span if span else 1
            f = rowfall * (1 - dx * dx) ** 1.6
            if f <= 0.01:
                continue
            base = img.getpixel((x, y))
            fr = int(min(255, base[0] + EMBER[0] * f * 0.36))
            fg = int(min(255, base[1] + EMBER[1] * f * 0.30))
            fb = int(min(255, base[2] + EMBER[2] * f * 0.16))
            img.putpixel((x, y), (fr, fg, fb))

# flame line mark above the wordmark
def flame(cx, cy, s):
    dr.line([], fill=None)
    # outer flame outline via sampled path
    import math
    pts = []
    # teardrop outer: start top tip, right lobe, bottom arc, left lobe back
    pts.append((cx, cy - 118 * s))
    pts.append((cx + 62 * s, cy - 34 * s))
    pts.append((cx + 52 * s, cy + 30 * s))
    pts.append((cx + 24 * s, cy + 62 * s))
    pts.append((cx, cy + 70 * s))
    pts.append((cx - 24 * s, cy + 62 * s))
    pts.append((cx - 52 * s, cy + 30 * s))
    pts.append((cx - 62 * s, cy - 34 * s))
    pts.append((cx - 14 * s, cy - 60 * s))
    pts.append((cx, cy - 118 * s))
    dr.line(pts, fill=CREAM, width=int(7 * s), joint="curve")
    # inner core
    ip = [(cx, cy - 22 * s), (cx + 26 * s, cy + 18 * s), (cx + 18 * s, cy + 44 * s),
          (cx, cy + 52 * s), (cx - 18 * s, cy + 44 * s), (cx - 26 * s, cy + 18 * s), (cx, cy - 22 * s)]
    dr.line(ip, fill=EMBER, width=int(9 * s), joint="curve")

flame(W // 2, 210, 0.92)

# wordmark — hard fit
WORD = "Fuego de Brasa"
size = 150
while size > 60:
    f = SERIF(size)
    bb = dr.textbbox((0, 0), WORD, font=f)
    tw = bb[2] - bb[0]
    if tw <= W - 160:
        break
    size -= 6
assert tw <= W - 160, f"wordmark {tw}px does not fit"
dr.text(((W - tw) // 2 - bb[0], 320), WORD, font=f, fill=CREAM)

# subline — mono-ish sans, letterspaced by word spacing math
SUB = "FLAME-GRILLED  ·  GETTYSBURG, PA  ·  $$"
fs = SANS(34)
bb2 = dr.textbbox((0, 0), SUB, font=fs)
sw = bb2[2] - bb2[0]
assert sw <= W - 200, f"subline {sw}px does not fit"
dr.text(((W - sw) // 2 - bb2[0], 320 + (bb[3] - bb[1]) + 42), SUB, font=fs, fill=FLAME)

# hairline + coal dots row along the bottom (echoes the on-site coals band)
dr.line([(140, 560), (W - 140, 560)], fill=RUST, width=2)
import random
random.seed(7)
xs = [170 + i * 62 + random.randint(-9, 9) for i in range(16)]
for x in xs:
    r = random.choice([4, 5, 6])
    col = EMBER if random.random() < 0.65 else FLAME
    dr.ellipse([(x - r, 545 - r // 2), (x + r, 545 + r // 2)], fill=col)

img.save(OUT, "PNG", optimize=True)
print("wrote", OUT, os.path.getsize(OUT), "bytes", img.size)
