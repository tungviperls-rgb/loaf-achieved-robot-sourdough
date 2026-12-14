"""Loaf Achieved: a flour-dusted robot proudly presents its first sourdough.

Pure-stdlib drawing (see stdlib_draw.py). Renders a 2048x2048 scene and
downsamples to a 1024x1024 PNG at $MAKEFUN_OUTPUT_DIR/entry.png.
Deterministic: no random module, no network, no clock.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import stdlib_draw as sd

W = H = 2048

# --- warm film palette -----------------------------------------------------
WALL_TOP = (250, 231, 199)
WALL_MID = (246, 205, 162)
WALL_BOT = (232, 171, 124)
WOOD_TOP = (176, 116, 72)
WOOD_BOT = (128, 78, 46)
WOOD_DARK = (96, 56, 32)
TEAL = (64, 138, 140)
TEAL_DARK = (38, 92, 98)
TEAL_DEEP = (24, 60, 68)
SHELL = (252, 240, 218)
SHELL_SHADE = (232, 205, 170)
FACE = (30, 48, 58)
FACE_EDGE = (18, 32, 40)
GLOW = (255, 196, 84)
GLOW_CORE = (255, 240, 196)
FLOUR = (255, 252, 244)
FLOUR_SHADE = (238, 228, 208)
CRUST_DARK = (146, 82, 38)
CRUST = (196, 122, 56)
CRUST_LIGHT = (228, 164, 92)
CRUMB = (250, 226, 178)
TERRA = (196, 96, 64)
TERRA_DARK = (158, 70, 46)
CREAM = (255, 246, 226)
PINK = (244, 150, 140)
LEAF = (96, 152, 92)
LEAF_DARK = (64, 116, 70)


def counter_color(y):
    """Counter gradient colour at row y (for pre-blended soft shadows)."""
    return sd.vgrad_color([(0.0, sd.tint(WOOD_TOP, 0.18)), (0.12, WOOD_TOP),
                           (1.0, WOOD_BOT)], y, 1540, H)


def jar(cv, cx, base_y, w, h, body, lid):
    """A little storage jar standing on base_y."""
    sd.soft_shadow(cv, cx, base_y + 6, w // 2, 16, 8, 4, WOOD_DARK, 0.35,
                   lambda y: sd.mix(WALL_MID, WALL_BOT, 0.5))
    cv.rounded_rect(cx - w // 2, base_y - h, cx + w // 2, base_y, 26,
                    body, outline=sd.shade(body, 0.72), ow=6)
    cv.grad_rect(cx - w // 2 + 14, base_y - h + 16, cx - w // 2 + 44,
                 base_y - 18, sd.tint(body, 0.45), body)
    cv.rounded_rect(cx - w // 2 - 8, base_y - h - 34, cx + w // 2 + 8,
                    base_y - h + 6, 16, lid, outline=sd.shade(lid, 0.7), ow=5)
    cv.ellipse(cx, base_y - h - 44, 20, 14, lid, outline=sd.shade(lid, 0.7), ow=4)
    cv.ellipse(cx, base_y - h // 2, w // 4, h // 5, CREAM,
               outline=sd.shade(body, 0.8), ow=4)


def plant(cv, cx, base_y, s):
    """Potted herb: terracotta pot + leafy top."""
    rng = sd.LCG(cx * 7 + base_y)
    for i in range(26):
        a = -2.6 + 2.2 * i / 25.0 + rng.uniform(-0.08, 0.08)
        ln = s * rng.uniform(0.75, 1.25)
        x1 = cx + ln * 0.62 * (a + 1.5)
        y1 = base_y - s * 0.55 - ln * 0.72
        cv.thick_line(cx, base_y - s * 0.5, x1, y1,
                      LEAF_DARK if i % 2 else LEAF, 13)
        cv.ellipse(int(x1), int(y1), int(s * 0.17), int(s * 0.10),
                   LEAF if i % 2 else sd.tint(LEAF, 0.25))
    cv.polygon([(cx - s * 0.52, base_y - s * 0.62), (cx + s * 0.52, base_y - s * 0.62),
                (cx + s * 0.38, base_y), (cx - s * 0.38, base_y)], TERRA)
    cv.rounded_rect(int(cx - s * 0.58), int(base_y - s * 0.78),
                    int(cx + s * 0.58), int(base_y - s * 0.55), 14,
                    TERRA_DARK, outline=sd.shade(TERRA_DARK, 0.75), ow=5)
    cv.thick_line(cx - s * 0.42, base_y - s * 0.30, cx + s * 0.42,
                  base_y - s * 0.30, sd.tint(TERRA, 0.3), 10)


def draw_background(cv):
    wall_stops = [(0.0, WALL_TOP), (0.55, WALL_MID), (1.0, WALL_BOT)]
    sd.vgrad(cv, 0, 0, W, 1560, wall_stops)
    # faint backsplash tiles behind the counter
    tile = sd.mix(WALL_MID, WALL_BOT, 0.45)
    for y in range(1080, 1560, 120):
        cv.rect(0, y, W, y + 5, tile)
    for row, y in enumerate(range(1080, 1560, 120)):
        off = 110 if row % 2 else 0
        for x in range(off, W, 220):
            cv.rect(x, y, x + 5, y + 120, tile)
    # warm light pool from the window side
    sd.radial_glow(cv, 1640, 470, 900, 760, (255, 238, 196),
                   lambda y: sd.vgrad_color(wall_stops, y, 0, 1560),
                   inner=0.15, outer=1.0)

    # --- window, top right ---
    wx0, wy0, wx1, wy1 = 1420, 130, 1930, 760
    sd.soft_shadow(cv, (wx0 + wx1) // 2, wy1 + 26, 280, 34, 14, 8,
                   (150, 96, 60), 0.30,
                   lambda y: sd.vgrad_color(wall_stops, y, 0, 1560))
    cv.rounded_rect(wx0 - 34, wy0 - 34, wx1 + 34, wy1 + 34, 44, WOOD_DARK)
    cv.rounded_rect(wx0 - 14, wy0 - 14, wx1 + 14, wy1 + 14, 34,
                    (214, 160, 104))
    sd.vgrad(cv, wx0, wy0, wx1, wy1,
             [(0.0, (168, 216, 238)), (0.6, (214, 238, 240)),
              (1.0, (255, 240, 198))])
    sd.radial_glow(cv, 1790, 300, 210, 210, (255, 246, 190),
                   lambda y: sd.vgrad_color(
                       [(0.0, (168, 216, 238)), (1.0, (255, 240, 198))],
                       y, wy0, wy1), inner=0.25, outer=1.0)
    cv.ellipse(1790, 300, 74, 74, (255, 224, 130),
               outline=(248, 196, 92), ow=8)
    sd.cloud(cv, 1560, 300, 46, (255, 252, 246), (222, 234, 238))
    sd.cloud(cv, 1740, 470, 34, (255, 252, 246), (222, 234, 238))
    # rolling hills outside, clipped to the window opening
    cv.polygon([(wx0, wy1), (wx0, 640), (1560, 580), (1720, 660),
                (1860, 600), (wx1, 660), (wx1, wy1)], (150, 196, 128))
    cv.polygon([(wx0, wy1), (wx0, 700), (1620, 640), (1800, 716),
                (wx1, 676), (wx1, wy1)], (118, 176, 108))
    # window cross bars
    cv.rect((wx0 + wx1) // 2 - 13, wy0, (wx0 + wx1) // 2 + 13, wy1,
            (214, 160, 104))
    cv.rect(wx0, (wy0 + wy1) // 2 - 13, wx1, (wy0 + wy1) // 2 + 13,
            (214, 160, 104))
    # curtains
    for side in (0, 1):
        bx = wx0 - 58 if side == 0 else wx1 + 58
        sgn = 1 if side == 0 else -1
        for i in range(4):
            cv.polygon([(bx + sgn * i * 30, wy0 - 70),
                        (bx + sgn * (i * 30 + 34), wy0 - 70),
                        (bx + sgn * (i * 22 + 16), wy1 - 90),
                        (bx + sgn * (i * 22 - 8), wy1 - 90)],
                       TERRA if i % 2 else TERRA_DARK)
        cv.ellipse(bx + sgn * 52, wy1 - 130, 40, 26, (232, 190, 110),
                   outline=WOOD_DARK, ow=5)
    cv.thick_line(wx0 - 110, wy0 - 84, wx1 + 110, wy0 - 84, WOOD_DARK, 20)
    cv.ellipse(wx0 - 118, wy0 - 84, 24, 24, (232, 190, 110),
               outline=WOOD_DARK, ow=5)
    cv.ellipse(wx1 + 118, wy0 - 84, 24, 24, (232, 190, 110),
               outline=WOOD_DARK, ow=5)
    # sill + herb
    cv.rounded_rect(wx0 - 70, wy1 + 30, wx1 + 70, wy1 + 78, 18,
                    (190, 132, 84), outline=WOOD_DARK, ow=6)
    plant(cv, 1520, wy1 + 34, 120)

    # --- shelf with jars, top left ---
    cv.rounded_rect(96, 512, 640, 556, 14, (190, 132, 84),
                    outline=WOOD_DARK, ow=6)
    cv.polygon([(150, 556), (196, 556), (150, 640)], WOOD_DARK)
    cv.polygon([(540, 556), (586, 556), (586, 640)], WOOD_DARK)
    jar(cv, 210, 512, 150, 250, (240, 222, 188), TERRA)
    jar(cv, 392, 512, 128, 196, (206, 226, 214), TEAL_DARK)
    jar(cv, 548, 512, 108, 160, (246, 206, 170), (214, 160, 84))
    # hanging utensils under the shelf
    for i, ux in enumerate((190, 320, 450)):
        cv.thick_line(ux, 560, ux, 640, WOOD_DARK, 10)
        if i == 1:  # whisk-ish
            for k in (-26, 0, 26):
                sd.bezier(cv, (ux, 640), (ux + k * 1.6, 700),
                          (ux + k * 1.6, 770), (ux, 812),
                          (170, 176, 182), 9)
        else:  # wooden spoon / ladle
            cv.thick_line(ux, 640, ux, 770, (196, 142, 88), 20)
            cv.ellipse(ux, 806, 40, 52, (214, 162, 104),
                       outline=(164, 112, 62), ow=6)
            cv.ellipse(ux, 806, 24, 36, (186, 130, 76))

    # string of warm bulbs across the top corners
    rng = sd.LCG(4242)
    for (x0, x1, sag) in ((30, 760, 130),):
        pts = []
        for i in range(25):
            t = i / 24.0
            x = x0 + (x1 - x0) * t
            y = 36 + sag * 4 * t * (1 - t)
            pts.append((x, y))
        for a, b in zip(pts, pts[1:]):
            cv.thick_line(a[0], a[1], b[0], b[1], (120, 84, 54), 7)
        for i in range(1, 8):
            t = i / 8.0
            x = int(x0 + (x1 - x0) * t)
            y = int(36 + sag * 4 * t * (1 - t))
            cv.thick_line(x, y, x, y + 30, (120, 84, 54), 8)
            sd.radial_glow(cv, x, y + 58, 62, 62, (255, 226, 150),
                           lambda yy: sd.vgrad_color(wall_stops, yy, 0, 1560),
                           inner=0.1, outer=1.0)
            cv.ellipse(x, y + 58, 21, 27, (255, 214, 120),
                       outline=(214, 160, 70), ow=5)
            cv.ellipse(x - 7, y + 48, 7, 10, (255, 248, 220))

    # --- wooden counter ---
    sd.vgrad(cv, 0, 1540, W, H,
             [(0.0, sd.tint(WOOD_TOP, 0.18)), (0.12, WOOD_TOP),
              (1.0, WOOD_BOT)])
    cv.rect(0, 1532, W, 1552, sd.tint(WOOD_TOP, 0.42))
    cv.rect(0, 1552, W, 1564, WOOD_DARK)
    for y in (1690, 1840, 1988):
        cv.rect(0, y, W, y + 7, sd.mix(WOOD_BOT, WOOD_DARK, 0.55))
        cv.rect(0, y + 7, W, y + 11, sd.tint(WOOD_TOP, 0.22))
    rng = sd.LCG(991)
    for _ in range(46):  # wood grain strokes
        x = rng.randint(0, W - 260)
        y = rng.randint(1580, 2020)
        ln = rng.randint(90, 260)
        cv.thick_line(x, y, x + ln, y + rng.randint(-4, 4),
                      sd.mix(WOOD_TOP, WOOD_DARK, 0.45), 5)


def draw_counter_props(cv):
    # flour sack, left
    sd.soft_shadow(cv, 300, 1768, 140, 30, 16, 10, WOOD_DARK, 0.4,
                   counter_color)
    cv.grad_ellipse(300, 1560, 205, 235, (250, 238, 214), (224, 198, 160),
                    outline=(178, 148, 106), ow=7)
    cv.rounded_rect(150, 1318, 450, 1420, 40, (240, 224, 192),
                    outline=(178, 148, 106), ow=7)
    cv.ellipse(300, 1346, 128, 44, FLOUR, outline=FLOUR_SHADE, ow=6)
    cv.ellipse(258, 1332, 62, 34, FLOUR)
    cv.ellipse(348, 1338, 54, 30, FLOUR)
    # label with a wheat stalk
    cv.ellipse(300, 1588, 104, 118, CREAM, outline=(190, 150, 100), ow=6)
    cv.thick_line(300, 1680, 300, 1520, (196, 150, 70), 10)
    for i in range(5):
        yy = 1546 + i * 26
        cv.thick_line(300, yy, 262, yy - 30, (214, 168, 84), 13)
        cv.thick_line(300, yy, 338, yy - 30, (214, 168, 84), 13)
    # scoop resting in the flour
    cv.thick_line(392, 1236, 330, 1352, (196, 142, 88), 26)
    cv.ellipse(322, 1370, 52, 40, (214, 162, 104), outline=(164, 112, 62), ow=6)
    cv.ellipse(322, 1362, 40, 28, FLOUR)
    # spilled flour pile + dusting on the counter
    cv.ellipse(520, 1786, 130, 34, FLOUR_SHADE)
    cv.ellipse(520, 1774, 92, 30, FLOUR)
    sd.speckle(cv, 400, 1730, 700, 1850, 260, [FLOUR, FLOUR_SHADE],
               seed=31, rmin=2, rmax=6)

    # mixing bowl with dough, right
    sd.soft_shadow(cv, 1740, 1788, 160, 32, 16, 10, WOOD_DARK, 0.4,
                   counter_color)
    cv.ellipse(1740, 1566, 150, 96, (246, 228, 196),
               outline=(206, 176, 132), ow=6)  # risen dough ball
    sd.speckle(cv, 1620, 1490, 1860, 1620, 130, [FLOUR, FLOUR_SHADE],
               seed=47, rmin=2, rmax=5)
    cv.polygon([(1486, 1606), (1994, 1606), (1906, 1786), (1574, 1786)],
               TEAL_DARK)
    cv.polygon([(1506, 1614), (1974, 1614), (1896, 1772), (1584, 1772)],
               TEAL)
    cv.polygon([(1520, 1620), (1620, 1620), (1606, 1760), (1588, 1760)],
               sd.tint(TEAL, 0.30))
    cv.ellipse(1740, 1606, 254, 58, TEAL_DARK)
    cv.ellipse(1740, 1598, 232, 48, (246, 228, 196))
    cv.ellipse(1740, 1594, 196, 38, FLOUR_SHADE)
    for i in range(3):  # bowl stripes
        yy = 1670 + i * 42
        cv.thick_line(1546 + i * 16, yy, 1934 - i * 16, yy, CREAM, 13)
    # wooden spoon leaning out of the bowl
    cv.thick_line(1868, 1330, 1768, 1560, (196, 142, 88), 30)
    cv.ellipse(1882, 1306, 46, 62, (214, 162, 104), outline=(164, 112, 62), ow=6)
    cv.ellipse(1882, 1306, 28, 44, (186, 130, 76))

    # rolling pin, front left
    sd.soft_shadow(cv, 420, 2026, 300, 30, 12, 8, WOOD_DARK, 0.35,
                   counter_color)
    cv.rounded_rect(190, 1958, 650, 2022, 32, (226, 184, 128),
                    outline=(172, 124, 74), ow=6)
    cv.rounded_rect(104, 1974, 196, 2008, 17, (172, 124, 74))
    cv.rounded_rect(644, 1974, 736, 2008, 17, (172, 124, 74))
    sd.speckle(cv, 210, 1966, 630, 2014, 90, [FLOUR, FLOUR_SHADE],
               seed=53, rmin=2, rmax=5)
    # two eggs, front right
    for ex in (1860, 1976):
        sd.soft_shadow(cv, ex, 2018, 60, 16, 8, 5, WOOD_DARK, 0.35,
                       counter_color)
        cv.grad_ellipse(ex, 1962, 56, 70, (252, 240, 222), (232, 206, 172),
                        outline=(196, 164, 120), ow=5)
        cv.ellipse(ex - 18, 1930, 14, 21, (255, 252, 244))


def draw_robot_body(cv):
    # torso behind the counter line
    sd.soft_shadow(cv, 1024, 1620, 360, 64, 0, 30, (120, 72, 44), 0.30,
                   counter_color)
    cv.grad_ellipse(1024, 1470, 470, 430, sd.tint(TEAL, 0.22), TEAL_DARK,
                    outline=TEAL_DEEP, ow=10)
    # rivets down the sides
    for yy in (1220, 1360, 1500):
        for xx in (600, 1448):
            cv.ellipse(xx, yy, 17, 17, (214, 190, 140),
                       outline=TEAL_DEEP, ow=5)
            cv.ellipse(xx - 5, yy - 5, 6, 6, (255, 244, 210))
    # neck
    cv.rounded_rect(930, 1046, 1118, 1160, 30, TEAL_DARK,
                    outline=TEAL_DEEP, ow=8)
    for yy in (1082, 1114):
        cv.rect(938, yy, 1110, yy + 10, TEAL_DEEP)
    # apron: bib + skirt, gingham trim, pocket with spoon
    cv.polygon([(806, 1180), (1242, 1180), (1330, 1760), (718, 1760)],
               CREAM)
    cv.polygon([(806, 1180), (1242, 1180), (1262, 1330), (786, 1330)],
               sd.shade(CREAM, 0.94))
    cv.thick_line(806, 1180, 718, 1760, (206, 176, 132), 10)
    cv.thick_line(1242, 1180, 1330, 1760, (206, 176, 132), 10)
    # neck strap + waist ties
    sd.bezier(cv, (846, 1190), (880, 1060), (1168, 1060), (1202, 1190),
              TERRA, 30)
    cv.thick_line(726, 1408, 1322, 1408, TERRA, 34)
    for xx in range(760, 1300, 68):  # gingham checks on the waistband
        cv.rect(xx, 1394, xx + 30, 1422, sd.tint(TERRA, 0.45))
    # heart emblem on the bib
    hx, hy = 1024, 1196
    cv.ellipse(hx - 27, hy - 14, 30, 28, TERRA)
    cv.ellipse(hx + 27, hy - 14, 30, 28, TERRA)
    cv.polygon([(hx - 54, hy - 2), (hx + 54, hy - 2), (hx, hy + 62)], TERRA)
    cv.ellipse(hx - 24, hy - 24, 11, 8, sd.tint(TERRA, 0.55))
    # pocket + wooden spoon peeking out
    cv.thick_line(1178, 1470, 1136, 1596, (196, 142, 88), 24)
    cv.ellipse(1186, 1448, 36, 48, (214, 162, 104), outline=(164, 112, 62), ow=5)
    cv.rounded_rect(900, 1560, 1150, 1740, 26, sd.shade(CREAM, 0.95),
                    outline=(206, 176, 132), ow=7)
    cv.rect(900, 1560, 1150, 1596, TERRA)
    for xx in range(916, 1140, 56):
        cv.rect(xx, 1564, xx + 24, 1592, sd.tint(TERRA, 0.45))
    # flour handprint smudge on the apron
    cv.ellipse(824, 1620, 52, 44, FLOUR)
    for dx, dy in ((-46, -52), (-16, -66), (16, -64), (44, -46)):
        cv.thick_line(824, 1600, 824 + dx, 1600 + dy, FLOUR, 26)
    sd.speckle(cv, 740, 1200, 1310, 1750, 420, [FLOUR, FLOUR_SHADE],
               seed=61, rmin=2, rmax=6)


def draw_arms(cv):
    """Arms reaching forward to cradle the loaf (hands drawn later)."""
    for pts in (((560, 1240), (420, 1400), (520, 1580), (680, 1650)),
                ((1488, 1240), (1630, 1380), (1580, 1600), (1420, 1710))):
        sd.bezier(cv, pts[0], pts[1], pts[2], pts[3], TEAL_DEEP, 168)
        sd.bezier(cv, pts[0], pts[1], pts[2], pts[3], TEAL, 132)
        sd.bezier(cv, (pts[0][0], pts[0][1] - 26), (pts[1][0], pts[1][1] - 26),
                  (pts[2][0], pts[2][1] - 26), (pts[3][0], pts[3][1] - 26),
                  sd.tint(TEAL, 0.30), 44)
    # shoulder joints
    for xx in (560, 1488):
        cv.ellipse(xx, 1240, 100, 100, sd.tint(TEAL, 0.15),
                   outline=TEAL_DEEP, ow=9)
        cv.ellipse(xx, 1240, 42, 42, (214, 190, 140), outline=TEAL_DEEP, ow=6)
        cv.ellipse(xx - 14, 1226, 13, 13, (255, 244, 210))


def draw_head(cv):
    cx, cy = 1024, 690
    # ear knobs
    for xx in (cx - 540, cx + 540):
        cv.ellipse(xx, cy + 40, 78, 96, TEAL, outline=TEAL_DEEP, ow=9)
        cv.ellipse(xx, cy + 40, 40, 52, TEAL_DARK, outline=TEAL_DEEP, ow=6)
        cv.ellipse(xx, cy + 40, 16, 16, GLOW, outline=TEAL_DEEP, ow=4)
    # shell
    cv.grad_ellipse(cx, cy, 540, 470, SHELL, SHELL_SHADE,
                    outline=(176, 140, 100), ow=11)
    # panel seam + screws
    cv.arc(cx, cy, 492, 424, 118, 422, sd.shade(SHELL_SHADE, 0.88), 7)
    for ang in (140, 200, 340, 400):
        import math
        x = int(cx + 492 * math.cos(math.radians(ang)))
        y = int(cy + 424 * math.sin(math.radians(ang)))
        cv.ellipse(x, y, 15, 15, (196, 164, 118), outline=(150, 116, 76), ow=4)
    # flour dusted over the shell top and sides (patches, not a slab)
    cv.ellipse(cx + 180, cy - 396, 150, 52, FLOUR)
    cv.ellipse(cx + 360, cy - 330, 110, 48, FLOUR_SHADE)
    cv.ellipse(cx - 452, cy - 170, 62, 132, FLOUR_SHADE)
    cv.ellipse(cx + 458, cy - 120, 56, 112, FLOUR_SHADE)
    sd.speckle(cv, cx - 520, cy - 460, cx + 520, cy - 200, 520,
               [FLOUR, FLOUR_SHADE], seed=71, rmin=2, rmax=7)

    # --- face screen ---
    fx0, fy0, fx1, fy1 = cx - 412, cy - 330, cx + 412, cy + 330
    cv.rounded_rect(fx0, fy0, fx1, fy1, 190, FACE, outline=FACE_EDGE, ow=12)
    # glass sheen
    cv.polygon([(fx0 + 90, fy1 - 60), (fx0 + 330, fy0 + 40),
                (fx0 + 470, fy0 + 40), (fx0 + 250, fy1 - 60)],
               sd.mix(FACE, (150, 200, 210), 0.20))
    # blush
    for bx in (cx - 268, cx + 268):
        sd.radial_glow(cv, bx, cy + 148, 118, 74, PINK,
                       lambda y: FACE, inner=0.25, outer=1.0)
    # proud raised brow over the winking eye, soft brow over the round eye
    cv.arc(cx - 176, cy - 150, 104, 62, 196, 330, GLOW, 26)
    cv.arc(cx + 188, cy - 176, 108, 66, 200, 336, GLOW, 26)
    # round glowing eye (viewer left)
    sd.radial_glow(cv, cx - 176, cy - 40, 128, 128, sd.mix(FACE, GLOW, 0.55),
                   lambda y: FACE, inner=0.2, outer=1.0)
    cv.ellipse(cx - 176, cy - 40, 66, 82, GLOW, outline=sd.shade(GLOW, 0.8), ow=6)
    cv.ellipse(cx - 176, cy - 40, 34, 46, (120, 70, 30))
    cv.ellipse(cx - 198, cy - 76, 20, 26, GLOW_CORE)
    cv.ellipse(cx - 150, cy - 6, 10, 13, GLOW_CORE)
    # proud wink (viewer right): a big glowing happy arc
    sd.radial_glow(cv, cx + 188, cy - 40, 140, 110, sd.mix(FACE, GLOW, 0.55),
                   lambda y: FACE, inner=0.2, outer=1.0)
    cv.arc(cx + 188, cy + 10, 100, 82, 190, 350, GLOW, 48)
    cv.arc(cx + 188, cy + 10, 100, 82, 208, 332, GLOW_CORE, 20)
    # tiny nose rivet + proud smirk
    cv.ellipse(cx, cy + 66, 15, 15, sd.mix(FACE, GLOW, 0.7))
    cv.arc(cx + 26, cy + 96, 118, 84, 24, 148, GLOW, 30)
    cv.arc(cx + 26, cy + 96, 118, 84, 40, 132, GLOW_CORE, 12)
    cv.ellipse(cx + 138, cy + 128, 17, 17, GLOW)  # smirk dimple dot

    # --- flour all over the face: the joke, big but the eyes stay readable ---
    smear = sd.mix(FACE, FLOUR, 0.88)
    cv.ellipse(cx - 240, fy0 + 40, 180, 42, FLOUR)          # forehead band
    cv.ellipse(cx + 50, fy0 + 28, 210, 40, FLOUR)
    cv.ellipse(cx + 292, fy0 + 56, 128, 40, FLOUR)
    cv.ellipse(cx - 338, cy + 150, 66, 92, smear)           # left cheek smear
    cv.ellipse(cx - 300, cy + 228, 84, 54, smear)
    cv.ellipse(cx + 344, cy + 186, 58, 78, smear)           # right cheek smear
    cv.ellipse(cx - 70, cy + 282, 150, 42, smear)           # chin dusting
    cv.ellipse(cx + 150, cy + 262, 104, 38, sd.mix(FACE, FLOUR_SHADE, 0.85))
    sd.speckle(cv, fx0 + 30, fy0 + 16, fx1 - 30, fy1 - 16, 300,
               [FLOUR, FLOUR, FLOUR_SHADE], seed=83, rmin=2, rmax=6)
    # heavier speckle where flour would land: top of the screen
    sd.speckle(cv, fx0 + 40, fy0 + 10, fx1 - 40, fy0 + 150, 220,
               [FLOUR], seed=89, rmin=3, rmax=7)

    # --- tilted little chef hat, also flour-dusted ---
    hx, hy = cx - 286, cy - 438
    cv.ellipse(hx - 92, hy - 52, 92, 76, FLOUR_SHADE,
               outline=(206, 190, 164), ow=7)
    cv.ellipse(hx + 14, hy - 92, 114, 94, FLOUR,
               outline=(206, 190, 164), ow=7)
    cv.ellipse(hx + 120, hy - 44, 86, 70, FLOUR,
               outline=(206, 190, 164), ow=7)
    cv.ellipse(hx - 22, hy - 132, 78, 62, FLOUR)
    cv.polygon([(hx - 146, hy + 2), (hx + 172, hy - 36), (hx + 182, hy + 34),
                (hx - 136, hy + 72)], (250, 242, 226))
    cv.polygon([(hx - 146, hy + 2), (hx + 172, hy - 36), (hx + 176, hy - 4),
                (hx - 142, hy + 34)], sd.shade(CREAM, 0.92))
    for i in range(5):  # hat band pleats
        x0 = hx - 102 + i * 62
        cv.thick_line(x0, hy + 46 - i * 8, x0 + 6, hy - 4 - i * 8,
                      (222, 204, 174), 8)
    sd.speckle(cv, hx - 180, hy - 200, hx + 210, hy + 70, 180,
               [FLOUR_SHADE, (232, 216, 188)], seed=97, rmin=2, rmax=6)


def draw_loaf_and_board(cv):
    # board, tilted so the loaf is sliding down to the right
    sd.soft_shadow(cv, 1040, 1896, 400, 48, 18, 14, WOOD_DARK, 0.42,
                   counter_color)
    board = [(300, 1708), (1760, 1868), (1720, 1968), (336, 1816)]
    cv.polygon([(x, y + 40) for x, y in board], WOOD_DARK)
    cv.polygon(board, (226, 182, 122))
    cv.polygon([(300, 1708), (1760, 1868), (1750, 1912), (308, 1760)],
               (242, 202, 148))
    for i in range(4):  # board grain following the tilt
        t = 0.18 + i * 0.2
        y0 = 1688 + (1784 - 1688) * t
        y1 = 1836 + (1924 - 1836) * t
        cv.thick_line(430, y0 + 12, 1620, y1 - 6, (192, 146, 88), 7)
    # handle hole at the high end
    cv.ellipse(452, 1718, 34, 20, WOOD_DARK)
    cv.ellipse(452, 1714, 34, 20, (120, 80, 48))
    # flour dusting on the board
    sd.speckle(cv, 420, 1690, 1660, 1900, 520, [FLOUR, FLOUR_SHADE],
               seed=101, rmin=2, rmax=6)

    # --- the lopsided loaf itself, huge and centre-frame ---
    lx, ly, ang = 1030, 1586, 8
    # contact shadow on the board
    cv.rotated_ellipse(lx + 26, ly + 262, 540, 84, ang,
                       sd.mix((216, 170, 112), WOOD_DARK, 0.45))
    # crust body: dark base, lighter dome, pale crown — a round boule
    cv.rotated_ellipse(lx, ly, 512, 352, ang, CRUST_DARK,
                       outline=sd.shade(CRUST_DARK, 0.78), ow=9)
    cv.rotated_ellipse(lx - 14, ly - 38, 484, 322, ang, CRUST)
    cv.rotated_ellipse(lx - 36, ly - 98, 420, 258, ang, CRUST_LIGHT)
    # lopsided extra bump on the high (left) side — it rose unevenly
    cv.rotated_ellipse(lx - 316, ly - 208, 232, 162, ang - 6, CRUST)
    cv.rotated_ellipse(lx - 330, ly - 238, 190, 126, ang - 6, CRUST_LIGHT)
    # sagging low side on the right, drooping over the board edge
    cv.rotated_ellipse(lx + 438, ly + 138, 188, 152, ang + 14, CRUST)
    cv.rotated_ellipse(lx + 432, ly + 112, 152, 118, ang + 14, CRUST_LIGHT)
    # flour-dusted crown, a dusting rather than a blanket
    cv.rotated_ellipse(lx - 70, ly - 248, 300, 64, ang, FLOUR_SHADE)
    cv.rotated_ellipse(lx - 322, ly - 312, 138, 48, ang - 6, FLOUR)
    cv.rotated_ellipse(lx + 190, ly - 204, 160, 52, ang, FLOUR)
    # scoring slashes: three separate pale cuts opening along the crown
    for sx, sy, ln in ((-292, -286, 170), (-30, -238, 200), (238, -172, 170)):
        x0, y0 = lx + sx - ln // 2, ly + sy - 44
        x1, y1 = lx + sx + ln // 2, ly + sy + 48
        cv.thick_line(x0, y0, x1, y1, CRUMB, 56)
        cv.thick_line(x0, y0, x1, y1, sd.tint(CRUMB, 0.35), 28)
        cv.thick_line(x0 + 10, y0 + 24, x1 - 10, y1 + 24,
                      sd.shade(CRUST, 0.9), 10)
    # crust texture: toasted speckles + flour speckle
    sd.speckle(cv, lx - 540, ly - 260, lx + 540, ly + 240, 900,
               [sd.shade(CRUST, 0.82), sd.tint(CRUST_LIGHT, 0.2), CRUST_DARK],
               seed=103, rmin=2, rmax=6)
    sd.speckle(cv, lx - 480, ly - 320, lx + 480, ly - 40, 620,
               [FLOUR, FLOUR_SHADE], seed=107, rmin=2, rmax=7)
    # warm highlight sweep
    cv.rotated_ellipse(lx - 250, ly - 96, 128, 38, ang - 4,
                       sd.mix(CRUST_LIGHT, (255, 236, 200), 0.30))

    # crumbs tumbling off the low edge of the board
    rng = sd.LCG(109)
    for i in range(16):
        x = 1560 + rng.randint(0, 220)
        y = 1900 + rng.randint(0, 120)
        r = rng.randint(7, 17)
        cv.ellipse(x, y, r, int(r * 0.8), CRUST_LIGHT,
                   outline=CRUST_DARK, ow=3)
    for x, y, r in ((1690, 1976, 15), (1760, 2010, 12), (1620, 2004, 10)):
        cv.ellipse(x, y, r, int(r * 0.8), CRUMB, outline=CRUST, ow=3)


def draw_hands(cv):
    """Robot hands gripping the loaf: one steadying, one catching the slide."""
    # left hand under the high side, fingers curled over the crust edge
    for fx, fy in ((486, 1536), (562, 1512), (636, 1536)):
        cv.thick_line(528, 1690, fx, fy, TEAL_DEEP, 66)
        cv.thick_line(528, 1690, fx, fy, TEAL, 50)
        cv.ellipse(fx, fy, 25, 25, sd.tint(TEAL, 0.18),
                   outline=TEAL_DEEP, ow=5)
    cv.ellipse(528, 1732, 108, 94, TEAL, outline=TEAL_DEEP, ow=9)
    cv.ellipse(528, 1732, 56, 47, sd.tint(TEAL, 0.22))
    sd.speckle(cv, 420, 1500, 650, 1800, 130, [FLOUR, FLOUR_SHADE],
               seed=113, rmin=2, rmax=6)
    # right hand catching the drooping low side
    for fx, fy in ((1424, 1672), (1500, 1646), (1576, 1678)):
        cv.thick_line(1496, 1780, fx, fy, TEAL_DEEP, 66)
        cv.thick_line(1496, 1780, fx, fy, TEAL, 50)
        cv.ellipse(fx, fy, 25, 25, sd.tint(TEAL, 0.18),
                   outline=TEAL_DEEP, ow=5)
    cv.ellipse(1496, 1820, 116, 98, TEAL, outline=TEAL_DEEP, ow=9)
    cv.ellipse(1496, 1820, 60, 50, sd.tint(TEAL, 0.22))
    sd.speckle(cv, 1380, 1640, 1620, 1900, 130, [FLOUR, FLOUR_SHADE],
               seed=127, rmin=2, rmax=6)
    # flour puffs where the hands meet the loaf
    for px, py, pr in ((452, 1620, 44), (1436, 1728, 42), (1560, 1762, 34)):
        cv.ellipse(px, py, pr, int(pr * 0.72), FLOUR)
        cv.ellipse(px - pr // 2, py - pr // 3, pr // 2, pr // 3, FLOUR)


def draw_atmosphere(cv):
    # flour motes drifting in the warm light
    rng = sd.LCG(131)
    for _ in range(130):
        x = rng.randint(240, 1820)
        y = rng.randint(300, 1700)
        r = rng.randint(2, 6)
        cv.ellipse(x, y, r, r, FLOUR if rng.rand() < 0.7 else FLOUR_SHADE)
    # sparkles of triumph around the loaf and face
    for x, y, s in ((392, 1180, 34), (1680, 1120, 38), (1560, 1420, 28),
                    (470, 1420, 26), (1780, 900, 30), (300, 900, 26)):
        sd.sparkle(cv, x, y, s, (255, 226, 150))
        sd.sparkle(cv, x, y, s // 2, (255, 248, 220))
    # whole-picture watercolour grain
    sd.speckle(cv, 0, 0, W, H, 5200,
               [(244, 222, 190), (238, 210, 172), (252, 240, 220)],
               seed=137, rmin=1, rmax=3)


def main():
    cv = sd.Canvas(W, H, WALL_MID)
    draw_background(cv)
    draw_counter_props(cv)
    draw_robot_body(cv)
    draw_arms(cv)
    draw_head(cv)
    draw_loaf_and_board(cv)
    draw_hands(cv)
    draw_atmosphere(cv)
    sd.save(cv, sd.output_path("entry.png"), 1024, 1024)


if __name__ == "__main__":
    main()
