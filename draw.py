#!/usr/bin/env python3
"""Draw "Biscuit", an original golden-retriever puppy portrait, with PIL.

Everything is procedural: flat shapes, smooth curves, soft blurred
highlights, drawn at 2x and downscaled for antialiasing. No photo, no
traced artwork, no network. Deterministic output: same bytes every run.

Run: python3 draw.py   -> writes entry.png (1024x1024, <= 1 MiB)
"""

import math

from PIL import Image, ImageDraw, ImageFilter

S = 2048  # supersample canvas; downscaled to 1024 at the end
OUT = "entry.png"

# Palette: warm golden puppy, cream muzzle, soft peach background.
BG_TOP = (255, 243, 224, 255)
BG_BOT = (255, 214, 172, 255)
GLOW = (255, 236, 200, 255)
FUR = (232, 168, 76, 255)        # golden coat
FUR_DARK = (198, 128, 45, 255)   # deeper gold for shading
EAR = (176, 106, 32, 255)        # floppy ear brown-gold
EAR_IN = (205, 140, 58, 255)     # inner ear
CREAM = (255, 244, 220, 255)     # muzzle / chest cream
CREAM_DIM = (250, 226, 192, 255)
NOSE = (43, 26, 18, 255)
EYE_DARK = (36, 22, 16, 255)
IRIS = (74, 44, 20, 255)
PINK = (244, 154, 193, 255)     # tongue / blush / hearts
BLUSH = (247, 168, 160, 255)
COLLAR = (228, 87, 75, 255)
GOLD = (240, 192, 80, 255)
WHISKER = (238, 220, 196, 255)


def catmull_rom(points, samples=24):
    """Smooth a closed polygon through the given control points."""
    pts = points + [points[0], points[1], points[2]]
    out = []
    for i in range(len(points)):
        p0, p1, p2, p3 = pts[i], pts[i + 1], pts[i + 2], pts[i + 3]
        for j in range(samples):
            t = j / samples
            t2, t3 = t * t, t * t * t
            x = 0.5 * ((2 * p1[0]) + (-p0[0] + p2[0]) * t
                       + (2 * p0[0] - 5 * p1[0] + 4 * p2[0] - p3[0]) * t2
                       + (-p0[0] + 3 * p1[0] - 3 * p2[0] + p3[0]) * t3)
            y = 0.5 * ((2 * p1[1]) + (-p0[1] + p2[1]) * t
                       + (2 * p0[1] - 5 * p1[1] + 4 * p2[1] - p3[1]) * t2
                       + (-p0[1] + 3 * p1[1] - 3 * p2[1] + p3[1]) * t3)
            out.append((x, y))
    return out


def smooth_shape(draw, points, fill):
    draw.polygon(catmull_rom(points), fill=fill)


def heart(draw, cx, cy, s, fill):
    """A small heart centred at (cx, cy), size s (width)."""
    pts = []
    for i in range(61):
        t = 2 * math.pi * i / 60
        x = 16 * math.sin(t) ** 3
        y = (13 * math.cos(t) - 5 * math.cos(2 * t)
             - 2 * math.cos(3 * t) - math.cos(4 * t))
        pts.append((cx + x * s / 32.0, cy - y * s / 32.0))
    draw.polygon(pts, fill=fill)


def paw_print(draw, cx, cy, s, fill):
    """A tiny paw print: one pad + three toes."""
    draw.ellipse([cx - 0.30 * s, cy - 0.05 * s, cx + 0.30 * s, cy + 0.42 * s],
                 fill=fill)
    for dx, dy, r in ((-0.34, -0.32, 0.13), (0.0, -0.42, 0.14),
                      (0.34, -0.32, 0.13)):
        draw.ellipse([cx + dx * s - r * s, cy + dy * s - r * s,
                      cx + dx * s + r * s, cy + dy * s + r * s], fill=fill)


def ellipse(draw, cx, cy, rx, ry, fill):
    draw.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], fill=fill)


def soft_paste(img, color, shape_fn, blur):
    """Paste a solid-colour soft shape: blur the MASK, not the colour.

    (Blurring an RGBA layer directly bleeds transparent-black into the
    colour and leaves a dark halo; blurring only the mask keeps the
    colour true.) Returns a new RGB image.
    """
    mask = Image.new("L", (S, S), 0)
    shape_fn(ImageDraw.Draw(mask))
    mask = mask.filter(ImageFilter.GaussianBlur(blur))
    # Put the blurred mask in as the alpha band of a solid-colour layer:
    # pasting with a mask would scale the RGB channels too and darken
    # the soft edge.
    layer = Image.new("RGBA", (S, S), color + (255,))
    layer.putalpha(mask)
    return Image.alpha_composite(img.convert("RGBA"), layer).convert("RGB")


def mask_ellipse(cx, cy, rx, ry, value=255):
    def fn(d):
        ellipse(d, cx, cy, rx, ry, value)
    return fn


def arc_line(draw, cx, cy, r, a0, a1, fill, width):
    draw.arc([cx - r, cy - r, cx + r, cy + r], a0, a1, fill=fill, width=width)


def main():
    img = Image.new("RGB", (S, S), BG_TOP)
    d = ImageDraw.Draw(img, "RGBA")

    # ---- background: warm vertical gradient -------------------------
    grad = Image.new("L", (1, S))
    grad.putdata([int(255 * y / S) for y in range(S)])
    grad = grad.resize((S, S))
    warm = Image.new("RGB", (S, S), BG_BOT)
    img.paste(warm, (0, 0), grad)

    # soft glow behind the puppy
    img = soft_paste(img, GLOW[:3], mask_ellipse(1024, 980, 760, 760), 120)

    # faint bokeh dots
    def bokeh_mask(bd):
        for cx, cy, r, a in ((300, 420, 90, 46), (1760, 500, 120, 40),
                             (190, 1500, 110, 42), (1850, 1560, 80, 46),
                             (420, 1850, 70, 40), (1620, 1900, 95, 38)):
            ellipse(bd, cx, cy, r, r, a)
    img = soft_paste(img, (255, 250, 240), bokeh_mask, 30)

    d = ImageDraw.Draw(img, "RGBA")

    # floating hearts + paw prints (background decoration)
    heart(d, 255, 330, 120, (244, 154, 193, 150))
    heart(d, 1795, 300, 100, (244, 154, 193, 130))
    heart(d, 170, 1180, 80, (228, 120, 140, 110))
    heart(d, 1880, 1150, 84, (228, 120, 140, 100))
    paw_print(d, 330, 1650, 90, (190, 140, 100, 90))
    paw_print(d, 1740, 1750, 80, (190, 140, 100, 90))
    paw_print(d, 1820, 700, 70, (190, 140, 100, 70))
    paw_print(d, 220, 800, 66, (190, 140, 100, 70))

    # ---- ground shadow ----------------------------------------------
    img = soft_paste(img, (150, 90, 40),
                     mask_ellipse(1024, 1980, 760, 120, 70), 40)
    d = ImageDraw.Draw(img, "RGBA")

    # ---- chest / body ------------------------------------------------
    smooth_shape(d, [(430, 2048), (360, 1760), (430, 1520), (640, 1400),
                     (1024, 1360), (1408, 1400), (1618, 1520), (1688, 1760),
                     (1618, 2048)], FUR)
    # fluffy scallops along the top of the chest
    for cx in range(560, 1500, 110):
        ellipse(d, cx, 1430, 95, 80, FUR)
    ellipse(d, 1024, 1400, 130, 85, FUR)
    # soft chest shading
    img = soft_paste(img, (198, 128, 45),
                     mask_ellipse(1024, 1900, 560, 300, 60), 90)
    d = ImageDraw.Draw(img, "RGBA")

    # ---- collar with heart tag ---------------------------------------
    d.polygon([(560, 1460), (1488, 1460), (1460, 1560), (588, 1560)],
              fill=COLLAR)
    ellipse(d, 1024, 1510, 34, 34, GOLD)
    ellipse(d, 1024, 1510, 20, 20, (255, 220, 130, 255))
    heart(d, 1024, 1620, 92, GOLD)
    heart(d, 1024, 1616, 62, (255, 214, 120, 255))

    # ---- head ---------------------------------------------------------
    smooth_shape(d, [(1024, 420), (1290, 470), (1480, 640), (1530, 900),
                     (1480, 1160), (1300, 1330), (1024, 1380), (748, 1330),
                     (568, 1160), (518, 900), (568, 640), (758, 470)], FUR)
    # warm cheek shading
    def cheek_mask(cd):
        ellipse(cd, 700, 1150, 260, 200, 55)
        ellipse(cd, 1348, 1150, 260, 200, 55)
    img = soft_paste(img, (198, 128, 45), cheek_mask, 80)
    d = ImageDraw.Draw(img, "RGBA")

    # forehead tuft: three little spikes of fur
    for pts in ([(930, 470), (960, 380), (990, 470)],
                [(1000, 460), (1030, 360), (1062, 460)],
                [(1075, 470), (1105, 390), (1135, 475)]):
        d.polygon(pts, fill=FUR)
    # cream blaze down the forehead
    smooth_shape(d, [(960, 500), (1024, 480), (1088, 500), (1078, 700),
                     (1024, 760), (970, 700)], CREAM)

    # ---- floppy ears (over the head sides) ---------------------------
    # left ear
    smooth_shape(d, [(700, 520), (620, 700), (560, 950), (570, 1180),
                     (660, 1310), (790, 1290), (830, 1080), (820, 830),
                     (800, 620)], EAR)
    smooth_shape(d, [(700, 640), (660, 820), (640, 1000), (670, 1160),
                     (740, 1200), (770, 1000), (765, 800), (745, 660)],
                 EAR_IN)
    # right ear (mirror)
    smooth_shape(d, [(1348, 520), (1428, 700), (1488, 950), (1478, 1180),
                     (1388, 1310), (1258, 1290), (1218, 1080), (1228, 830),
                     (1248, 620)], EAR)
    smooth_shape(d, [(1348, 640), (1388, 820), (1408, 1000), (1378, 1160),
                     (1308, 1200), (1278, 1000), (1283, 800), (1303, 660)],
                 EAR_IN)
    # ear edge highlight
    d.line([(640, 700), (600, 950), (610, 1180)], fill=(220, 160, 80, 255),
           width=14)
    d.line([(1408, 700), (1448, 950), (1438, 1180)], fill=(220, 160, 80, 255),
           width=14)

    # ---- muzzle -------------------------------------------------------
    ellipse(d, 880, 1150, 250, 185, CREAM)
    ellipse(d, 1168, 1150, 250, 185, CREAM)
    ellipse(d, 1024, 1230, 280, 150, CREAM)

    # blush cheeks (soft, blurred)
    def blush_mask(bld):
        ellipse(bld, 690, 1090, 120, 75, 150)
        ellipse(bld, 1358, 1090, 120, 75, 150)
    img = soft_paste(img, BLUSH[:3], blush_mask, 50)
    d = ImageDraw.Draw(img, "RGBA")

    # ---- eyes: big, round, glossy ------------------------------------
    for cx in (800, 1248):
        ellipse(d, cx, 880, 118, 118, (255, 246, 230, 255))  # eyelid rim
        ellipse(d, cx, 880, 104, 104, EYE_DARK)
        ellipse(d, cx, 872, 82, 82, IRIS)
        ellipse(d, cx, 880, 56, 56, (14, 8, 5, 255))
        ellipse(d, cx - 34, 842, 32, 32, (255, 255, 255, 255))  # big shine
        ellipse(d, cx + 36, 916, 15, 15, (255, 255, 255, 230))  # small shine
        # upper lashes
        arc_line(d, cx, 880, 118, 200, 340, (60, 35, 18, 255), 12)
        d.line([(cx - 78, 800), (cx - 108, 772)], fill=(60, 35, 18, 255),
               width=12)
        d.line([(cx + 78, 800), (cx + 108, 772)], fill=(60, 35, 18, 255),
               width=12)
    # raised puppy brows
    arc_line(d, 800, 720, 120, 195, 345, CREAM, 20)
    arc_line(d, 1248, 720, 120, 195, 345, CREAM, 20)

    # ---- nose, mouth, tongue -----------------------------------------
    smooth_shape(d, [(950, 1040), (1024, 1022), (1098, 1040), (1085, 1105),
                     (1024, 1140), (963, 1105)], NOSE)
    ellipse(d, 990, 1055, 22, 14, (255, 255, 255, 200))  # nose shine
    d.line([(1024, 1135), (1024, 1185)], fill=NOSE, width=10)
    arc_line(d, 960, 1120, 78, 20, 160, NOSE, 10)   # left smile
    arc_line(d, 1088, 1120, 78, 20, 160, NOSE, 10)  # right smile
    # tiny pink tongue peeking out, right of centre
    smooth_shape(d, [(1075, 1190), (1130, 1185), (1150, 1245), (1130, 1310),
                     (1080, 1310), (1058, 1250)], PINK)
    d.line([(1105, 1210), (1105, 1290)], fill=(214, 110, 150, 255), width=8)

    # ---- whiskers ------------------------------------------------------
    for y, dy in ((1120, -38), (1160, 0), (1200, 38)):
        d.line([(700, y), (520, y + dy)], fill=WHISKER, width=8)
        d.line([(1348, y), (1528, y + dy)], fill=WHISKER, width=8)

    # ---- front paws ----------------------------------------------------
    for cx in (800, 1248):
        ellipse(d, cx, 1900, 210, 165, CREAM)
        ellipse(d, cx, 1920, 175, 120, CREAM_DIM)
        for dx in (-70, 0, 70):
            d.line([(cx + dx, 1830), (cx + dx, 1960)], fill=(220, 190, 150, 255),
                   width=8)
        # pink toe beans
        for dx in (-80, 0, 80):
            ellipse(d, cx + dx, 1985, 26, 20, (244, 154, 193, 255))

    # ---- downscale + save ----------------------------------------------
    small = img.resize((1024, 1024), Image.LANCZOS)
    small.save(OUT, optimize=True)
    print(f"wrote {OUT}: {small.size}")


if __name__ == "__main__":
    main()
