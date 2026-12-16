#!/usr/bin/env python3
"""Loaf Achieved v2 - a flour-dusted robot's first sourdough.

Gag directions considered:
  A) Award rosette on the apron + a bakery tent card reading FIRST LOAF!
     + the huge lopsided loaf slipping sideways while the robot beams.
  B) The loaf presented on a trophy podium with flour confetti.
  C) A bubbling starter jar acting as an applauding judge.
Chosen: A. It says "first loaf" in one glance (rosette + card), keeps the
face and the loaf as the centre of the joke, and lets the flour tell the
story everywhere else: antenna, cheeks, apron handprints, counter paw
prints, a spilled flour sack. B hid the hands, C split the focus.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import math
import stdlib_draw as sd

W = H = 2048
cv = sd.Canvas(W, H, (255, 238, 214))

# ---------- palette ----------
INK      = (74, 48, 38)
WALL_T   = (255, 240, 216)
WALL_B   = (244, 205, 164)
TILE     = (232, 190, 150)
WOOD     = (166, 106, 66)
WOOD_D   = (122, 74, 44)
WOOD_L   = (196, 138, 88)
TEAL     = (96, 168, 160)
TEAL_D   = (58, 118, 114)
TEAL_L   = (158, 214, 202)
CREAM    = (255, 246, 226)
FLOUR    = (255, 252, 244)
FLOUR_SH = (238, 226, 204)
CRUST    = (196, 124, 58)
CRUST_D  = (146, 84, 38)
CRUST_L  = (232, 170, 96)
CRUMB    = (250, 226, 176)
RED      = (198, 64, 58)
RED_D    = (156, 42, 42)
GOLD     = (244, 184, 64)
GOLD_L   = (255, 216, 110)
AMBER    = (255, 176, 64)
PINK     = (246, 150, 140)
GREEN    = (110, 168, 96)
GREEN_D  = (74, 128, 70)

# ---------- tiny 5x7 bitmap font (only the glyphs the card needs) ----------
FONT = {
    'F': ["#####", "#....", "#....", "####.", "#....", "#....", "#...."],
    'I': [".###.", "..#..", "..#..", "..#..", "..#..", "..#..", ".###."],
    'R': ["####.", "#...#", "#...#", "####.", "#.#..", "#..#.", "#...#"],
    'S': [".####", "#....", "#....", ".###.", "....#", "....#", "####."],
    'T': ["#####", "..#..", "..#..", "..#..", "..#..", "..#..", "..#.."],
    'L': ["#....", "#....", "#....", "#....", "#....", "#....", "#####"],
    'O': [".###.", "#...#", "#...#", "#...#", "#...#", "#...#", ".###."],
    'A': [".###.", "#...#", "#...#", "#####", "#...#", "#...#", "#...#"],
    '!': ["..#..", "..#..", "..#..", "..#..", "..#..", ".....", "..#.."],
    '1': ["..#..", ".##..", "..#..", "..#..", "..#..", "..#..", ".###."],
    ' ': ["....."] * 7,
}

def draw_text(cx, cy, text, scale, color):
    """Draw text centred at (cx, cy); each glyph is 5x7 blocks."""
    tw = len(text) * 6 * scale - scale
    x = int(cx - tw / 2)
    y = int(cy - 7 * scale / 2)
    for ch in text:
        glyph = FONT[ch]
        for r, row in enumerate(glyph):
            for c, bit in enumerate(row):
                if bit == '#':
                    cv.rect(x + c * scale, y + r * scale,
                            x + (c + 1) * scale - 2, y + (r + 1) * scale - 2,
                            color)
        x += 6 * scale

def flour_blob(cx, cy, r, seed=5):
    """Irregular puff of flour: shaded base, white top, speckled edge."""
    rng = sd.LCG(seed)
    for i in range(9):
        a = i * 2.4
        ox, oy = int(math.cos(a) * r * 0.45), int(math.sin(a) * r * 0.30)
        rr = int(r * rng.uniform(0.45, 0.7))
        cv.ellipse(cx + ox, cy + oy + 8, rr, int(rr * 0.72), FLOUR_SH)
    for i in range(9):
        a = i * 2.4 + 0.5
        ox, oy = int(math.cos(a) * r * 0.42), int(math.sin(a) * r * 0.28)
        rr = int(r * rng.uniform(0.42, 0.66))
        cv.ellipse(cx + ox, cy + oy, rr, int(rr * 0.72), FLOUR)
    cv.ellipse(cx, cy - int(r * 0.12), int(r * 0.62), int(r * 0.42), FLOUR)

def handprint(cx, cy, s, color, flip=1):
    """Flour handprint: palm plus five finger pads."""
    cv.ellipse(cx, cy, int(34 * s), int(40 * s), color)
    for dx, dy, r in [(-42, -18, 13), (-24, -48, 14), (0, -56, 15),
                      (24, -48, 14), (44, -22, 12)]:
        cv.ellipse(cx + flip * int(dx * s), cy + int(dy * s),
                   int(r * s), int(r * 1.25 * s), color)

def heart(cx, cy, s, color):
    cv.ellipse(cx - int(0.42 * s), cy - int(0.25 * s), int(0.45 * s),
               int(0.45 * s), color)
    cv.ellipse(cx + int(0.42 * s), cy - int(0.25 * s), int(0.45 * s),
               int(0.45 * s), color)
    cv.polygon([(cx - int(0.82 * s), cy - int(0.05 * s)),
                (cx + int(0.82 * s), cy - int(0.05 * s)),
                (cx, cy + int(1.05 * s))], color)

def steam_heart(cx, cy, s):
    """A wisp of steam curling into a little heart."""
    sd.bezier(cv, (cx, cy + 90), (cx - 46, cy + 30), (cx + 46, cy - 20),
              (cx, cy - 58), (255, 255, 255), 15)
    heart(cx, cy - 92, s, (250, 170, 150))

# ======================================================================
# KITCHEN - warm wall, tiles, window, shelf, string lights
# ======================================================================
wall_stops = [(0.0, WALL_T), (0.65, (250, 222, 186)), (1.0, WALL_B)]
sd.vgrad(cv, 0, 0, W, 1500, wall_stops)
# subtle tile grid on the lower wall
for x in range(0, W + 1, 170):
    cv.rect(x, 980, x + 4, 1500, TILE)
for y in range(980, 1501, 130):
    cv.rect(0, y, W, y + 4, TILE)
# warm light pool behind the robot
sd.radial_glow(cv, 1024, 820, 900, 780, (255, 232, 190),
               lambda y: sd.vgrad_color(wall_stops, y, 0, 1500),
               inner=0.25, outer=1.0)

# --- arched window, morning light, left ---
cv.rounded_rect(96, 150, 540, 800, 90, WOOD_D)
cv.rounded_rect(124, 178, 512, 772, 72, (176, 220, 238))
sd.vgrad(cv, 124, 178, 512, 772,
         [(0.0, (150, 205, 240)), (0.6, (205, 235, 244)),
          (1.0, (255, 240, 200))])
cv.ellipse(420, 300, 62, 62, GOLD_L)                 # sun
sd.radial_glow(cv, 420, 300, 190, 190, (255, 236, 170),
               lambda y: (190, 226, 242), inner=0.1, outer=1.0)
cv.ellipse(420, 300, 54, 54, (255, 224, 130))
sd.cloud(cv, 250, 330, 42, (255, 255, 255), (214, 232, 242))
sd.cloud(cv, 380, 470, 30, (255, 255, 255), (214, 232, 242))
cv.polygon([(124, 772), (124, 640), (260, 580), (390, 650), (512, 590),
            (512, 772)], (150, 196, 130))            # hills, clipped to window
cv.polygon([(124, 772), (124, 700), (300, 640), (512, 700), (512, 772)],
           (126, 180, 112))
cv.rect(306, 178, 330, 772, WOOD_D)                  # muntins
cv.rect(124, 452, 512, 476, WOOD_D)
# gingham curtains
for side, x0 in ((0, 96), (1, 452)):
    cv.polygon([(x0, 140), (x0 + 96, 140), (x0 + 66, 560),
                (x0 + 96, 640), (x0, 640)], RED)
    for i in range(4):
        cv.thick_line(x0 + 14 + i * 22, 150, x0 + 20 + i * 16, 620,
                      RED_D, 7)
    for yy in range(190, 620, 64):
        cv.ellipse(x0 + 46, yy, 13, 13, (255, 214, 200))
cv.rect(70, 128, 566, 152, WOOD_D)                   # curtain rod
cv.ellipse(70, 140, 20, 20, GOLD)
cv.ellipse(566, 140, 20, 20, GOLD)
# herb pots on the sill
cv.rect(70, 792, 566, 826, WOOD)
for px, col in ((190, RED), (330, TEAL), (450, GOLD)):
    cv.polygon([(px - 42, 792), (px + 42, 792), (px + 30, 724),
                (px - 30, 724)], col)
    for a in range(7):
        ang = -math.pi / 2 + (a - 3) * 0.38
        cv.thick_line(px, 730, px + int(math.cos(ang) * 74),
                      730 + int(math.sin(ang) * 74),
                      GREEN if a % 2 else GREEN_D, 13)
        cv.ellipse(px + int(math.cos(ang) * 80),
                   730 + int(math.sin(ang) * 80), 17, 12, GREEN)

# --- shelf with jars and a plant, right ---
for sy in (330, 640):
    cv.rect(1470, sy, 1980, sy + 30, WOOD)
    cv.rect(1470, sy + 30, 1980, sy + 44, WOOD_D)
    cv.polygon([(1520, sy + 44), (1560, sy + 44), (1520, sy + 110)], WOOD_D)
    cv.polygon([(1900, sy + 44), (1940, sy + 44), (1940, sy + 110)], WOOD_D)
def jar(cx, base, w, h, fill, lid):
    cv.rounded_rect(cx - w // 2, base - h, cx + w // 2, base, 26, fill,
                    outline=(120, 92, 70), ow=5)
    cv.rect(cx - w // 2 - 6, base - h - 30, cx + w // 2 + 6, base - h + 4, lid)
    cv.rounded_rect(cx - w // 4, base - int(h * 0.62), cx + w // 4,
                    base - int(h * 0.30), 12, CREAM)
    cv.ellipse(cx - w // 4, base - int(h * 0.78), 12, 30, (255, 255, 255))
jar(1570, 330, 120, 190, (248, 236, 210), RED)       # flour jar
jar(1740, 330, 104, 160, (226, 178, 110), TEAL_D)    # grain jar
jar(1890, 330, 92, 140, (240, 200, 140), WOOD_D)     # honey-ish jar
jar(1580, 640, 110, 170, (214, 150, 96), RED_D)
jar(1750, 640, 96, 150, (250, 240, 220), GOLD)
# trailing plant on top shelf
cv.polygon([(1906, 640), (1974, 640), (1960, 560), (1920, 560)], RED)
for i in range(6):
    x = 1916 + i * 13
    sd.bezier(cv, (x, 566), (x - 30, 660), (x + 26, 760),
              (x - 8, 850 + (i % 3) * 40), GREEN_D, 9)
    for t in (0.35, 0.6, 0.85):
        cv.ellipse(int(x + math.sin(t * 6 + i) * 22), int(566 + t * 300),
                   20, 13, GREEN if i % 2 else GREEN_D)
# hanging pans under lower shelf
for px, r in ((1560, 74), (1740, 58)):
    cv.thick_line(px, 684, px, 740, INK, 12)
    cv.ellipse(px, 740 + r, r, r, (96, 100, 108), outline=(60, 62, 70), ow=8)
    cv.ellipse(px, 740 + r, r - 26, r - 26, (140, 146, 154))
    cv.ellipse(px - r // 3, 740 + r - r // 3, 16, 10, (220, 226, 232))

# --- string lights across the top ---
for i in range(13):
    t = i / 12.0
    x = int(60 + t * 1928)
    y = int(66 + math.sin(t * math.pi) * 86)
    if i:
        pt = (i - 1) / 12.0
        cv.thick_line(int(60 + pt * 1928), int(66 + math.sin(pt * math.pi) * 86),
                      x, y, (120, 84, 60), 6)
    cv.thick_line(x, y, x, y + 34, (120, 84, 60), 6)
    sd.radial_glow(cv, x, y + 62, 66, 66, (255, 224, 150),
                   lambda yy: sd.vgrad_color(wall_stops, yy, 0, 1500),
                   inner=0.05, outer=1.0)
    cv.ellipse(x, y + 62, 21, 27, GOLD_L, outline=GOLD, ow=4)

# ======================================================================
# COUNTER
# ======================================================================
counter_stops = [(0.0, WOOD_L), (0.18, WOOD), (1.0, WOOD_D)]
sd.vgrad(cv, 0, 1500, W, H, counter_stops)
cv.rect(0, 1492, W, 1524, WOOD_D)
for i, yy in enumerate(range(1600, 2048, 92)):       # wood grain
    for x0 in range(-200, 2200, 420):
        sd.bezier(cv, (x0, yy), (x0 + 140, yy - 16), (x0 + 280, yy + 16),
                  (x0 + 420, yy), WOOD_D if i % 2 else WOOD_L, 6)
# flour dusting + little paw/foot prints wandering across the counter
flour_blob(430, 1640, 150, seed=11)
flour_blob(1620, 1690, 120, seed=12)
for i, (px, py) in enumerate([(250, 1830), (380, 1900), (520, 1846),
                              (1560, 1906), (1700, 1840), (1840, 1910)]):
    cv.ellipse(px, py, 30, 22, FLOUR)
    for dx in (-30, -10, 10, 30):
        cv.ellipse(px + dx, py - 34, 11, 14, FLOUR)

# ======================================================================
# ROBOT BODY + APRON (behind the loaf, in front of the counter top)
# ======================================================================
sd.soft_shadow(cv, 1024, 1740, 470, 90, 30, 26, (90, 52, 34), 0.34,
               lambda y: sd.vgrad_color(counter_stops, y, 1500, H))
# stubby legs / feet peeking under the apron
for fx in (856, 1192):
    cv.rounded_rect(fx - 58, 1660, fx + 58, 1800, 34, TEAL_D)
    cv.ellipse(fx, 1806, 104, 42, TEAL_D)
    cv.ellipse(fx - 30, 1788, 44, 16, TEAL)
    flour_blob(fx + 40, 1796, 52, seed=fx)           # floury toes
# torso
cv.grad_ellipse(1024, 1420, 400, 380, TEAL_L, TEAL_D,
                outline=TEAL_D, ow=10)
# belly panel + rivets + heart light
cv.ellipse(1024, 1330, 210, 150, (224, 244, 238), outline=TEAL_D, ow=7)
heart(1024, 1312, 52, RED)
for a in range(8):
    ang = a * math.pi / 4
    cv.ellipse(1024 + int(math.cos(ang) * 186), 1330 + int(math.sin(ang) * 128),
               11, 11, GOLD)
# apron: bib, skirt, straps, pocket, gingham trim
cv.polygon([(760, 1240), (1288, 1240), (1408, 1760), (640, 1760)], CREAM)
for i in range(9):                                   # apron stripes
    x = 700 + i * 78
    cv.thick_line(x, 1280, x - 46 + i * 12, 1746, (244, 206, 178), 20)
cv.polygon([(760, 1240), (1288, 1240), (1312, 1336), (736, 1336)], RED)
for x in range(770, 1300, 66):                       # gingham dots on bib
    cv.ellipse(x, 1288, 15, 15, (255, 220, 205))
cv.thick_line(790, 1252, 880, 1108, RED, 34)         # neck straps
cv.thick_line(1258, 1252, 1168, 1108, RED, 34)
cv.thick_line(652, 1560, 1396, 1560, RED, 26)        # waist tie
cv.polygon([(1396, 1560), (1490, 1506), (1472, 1624)], RED_D)   # bow
cv.polygon([(1396, 1560), (1486, 1640), (1406, 1668)], RED)
cv.ellipse(1396, 1560, 30, 30, RED_D)
# pocket with a wooden spoon + recipe card
cv.rounded_rect(920, 1560, 1130, 1736, 26, (255, 238, 214),
                outline=RED, ow=8)
cv.thick_line(1058, 1580, 1118, 1420, WOOD, 30)
cv.ellipse(1126, 1396, 42, 56, WOOD_L, outline=WOOD_D, ow=6)
cv.rounded_rect(946, 1470, 1036, 1586, 10, (255, 255, 255),
                outline=(190, 160, 130), ow=5)
for i in range(4):
    cv.thick_line(962, 1502 + i * 22, 1020, 1502 + i * 22, (170, 150, 140), 6)
heart(991, 1490, 16, RED)
# flour handprints slapped proudly on the apron
handprint(796, 1468, 1.15, FLOUR, flip=1)
handprint(1266, 1506, 0.95, FLOUR, flip=-1)
flour_blob(1024, 1706, 110, seed=21)

# --- award rosette pinned to the apron: the "first loaf" medal ---
rx, ry = 782, 1618
cv.polygon([(rx - 52, ry + 60), (rx - 6, ry + 60), (rx - 34, ry + 250),
            (rx - 78, ry + 196)], RED_D)             # ribbon tails
cv.polygon([(rx + 6, ry + 60), (rx + 52, ry + 60), (rx + 80, ry + 196),
            (rx + 36, ry + 250)], RED)
for i in range(14):                                  # pleated rosette
    a = i * 2 * math.pi / 14
    cv.ellipse(rx + int(math.cos(a) * 78), ry + int(math.sin(a) * 78),
               44, 44, RED if i % 2 else RED_D)
cv.ellipse(rx, ry, 84, 84, GOLD, outline=GOLD_L, ow=8)
cv.ellipse(rx, ry, 62, 62, GOLD_L)
draw_text(rx, ry - 6, "1", 9, RED_D)
sd.sparkle(cv, rx - 96, ry - 84, 20, GOLD_L)
sd.sparkle(cv, rx + 104, ry - 40, 15, GOLD_L)

# ======================================================================
# ARMS - raised high, gripping the slipping loaf
# ======================================================================
# left arm (viewer left) reaches up-left, right arm braces underneath
for pts in ([(700, 1300), (520, 980), (470, 640)],
            [(1348, 1300), (1560, 1020), (1520, 700)]):
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        cv.thick_line(x0, y0, x1, y1, TEAL_D, 118)
        cv.thick_line(x0 - 16, y0 - 10, x1 - 16, y1 - 10, TEAL, 74)
    cv.ellipse(pts[1][0], pts[1][1], 76, 76, TEAL, outline=TEAL_D, ow=9)
    cv.ellipse(pts[1][0], pts[1][1], 30, 30, GOLD)
    cv.ellipse(pts[0][0], pts[0][1], 92, 92, TEAL, outline=TEAL_D, ow=9)
    cv.ellipse(pts[0][0] - 26, pts[0][1] - 30, 30, 20, TEAL_L)

# ======================================================================
# HEAD - big, flour-dusted, one glowing squint of pure pride
# ======================================================================
hx, hy = 1024, 876
# antenna, bent under a ball of flour, star tip still shining
sd.bezier(cv, (hx - 330, hy - 220), (hx - 520, hy - 330),
          (hx - 610, hy - 210), (hx - 586, hy - 84), TEAL_D, 26)
flour_blob(hx - 560, hy - 252, 70, seed=31)
sd.sparkle(cv, hx - 584, hy - 76, 34, GOLD_L)
cv.ellipse(hx - 584, hy - 76, 17, 17, GOLD)
# ear bolts
for ex in (hx - 452, hx + 452):
    cv.ellipse(ex, hy + 10, 74, 96, TEAL_D)
    cv.ellipse(ex, hy + 10, 48, 68, GOLD)
    cv.ellipse(ex, hy + 10, 22, 32, GOLD_L)
    flour_blob(ex, hy - 66, 46, seed=ex)
# head shell
cv.grad_ellipse(hx, hy, 438, 386, (196, 232, 222), TEAL,
                outline=TEAL_D, ow=12)
# chef-hat-ish flour cap slumped over the top of the head
flour_blob(hx - 190, hy - 318, 170, seed=41)
flour_blob(hx + 60, hy - 356, 196, seed=42)
flour_blob(hx + 268, hy - 300, 138, seed=43)
cv.ellipse(hx - 60, hy - 300, 300, 96, FLOUR)
# face plate
cv.grad_ellipse(hx, hy + 36, 344, 292, (255, 248, 232), (246, 224, 196),
                outline=(196, 164, 132), ow=8)
# flour smears across the face (forehead, cheek, chin) - drawn under eyes
flour_blob(hx - 210, hy - 168, 104, seed=51)
flour_blob(hx + 238, hy + 128, 92, seed=52)
flour_blob(hx - 40, hy + 252, 96, seed=53)
cv.ellipse(hx + 120, hy - 196, 90, 44, FLOUR)
# blush
sd.radial_glow(cv, hx - 238, hy + 118, 104, 70, PINK,
               lambda y: (250, 236, 214), inner=0.2, outer=1.0)
sd.radial_glow(cv, hx + 238, hy + 118, 104, 70, PINK,
               lambda y: (250, 236, 214), inner=0.2, outer=1.0)
# LEFT eye: big, round, glowing amber with a star highlight
ex, ey = hx - 152, hy - 30
sd.radial_glow(cv, ex, ey, 150, 150, (255, 214, 140),
               lambda y: (250, 236, 214), inner=0.1, outer=1.0)
cv.ellipse(ex, ey, 84, 96, (66, 44, 34))
cv.ellipse(ex, ey, 68, 80, AMBER)
cv.ellipse(ex, ey + 8, 40, 52, (214, 120, 40))
cv.ellipse(ex, ey + 10, 22, 32, (66, 44, 34))
cv.ellipse(ex - 24, ey - 34, 20, 26, (255, 255, 255))
sd.sparkle(cv, ex + 30, ey - 44, 15, (255, 255, 255))
cv.arc(ex, ey - 96, 84, 60, 200, 340, INK, 17)       # proud brow
# RIGHT eye: the glowing squint - a happy arc, squeezed with pride
ex2 = hx + 162
sd.radial_glow(cv, ex2, ey, 140, 110, (255, 214, 140),
               lambda y: (250, 236, 214), inner=0.1, outer=1.0)
cv.arc(ex2, ey + 26, 82, 74, 195, 345, AMBER, 30)
cv.arc(ex2, ey + 26, 82, 74, 195, 345, (214, 120, 40), 13)
cv.arc(ex2, ey - 88, 80, 56, 205, 335, INK, 17)      # raised brow
for dx in (-66, 66):                                 # squint creases
    cv.thick_line(ex2 + dx, ey + 6, ex2 + dx * 1.35, ey - 22, INK, 10)
# floury nose + proud smirk, one cheek puffed
flour_blob(hx + 6, hy + 74, 56, seed=61)
cv.ellipse(hx + 6, hy + 70, 30, 24, (244, 196, 160))
cv.arc(hx + 26, hy + 108, 104, 78, 18, 128, INK, 19)
cv.ellipse(hx + 126, hy + 138, 17, 13, INK)          # smirk dimple
cv.ellipse(hx - 196, hy + 176, 54, 38, FLOUR)        # flour beard dab
# rivets around the face plate
for a in range(10):
    ang = a * 2 * math.pi / 10 + 0.3
    cv.ellipse(hx + int(math.cos(ang) * 398), hy + 20 + int(math.sin(ang) * 338),
               13, 13, GOLD)

# ======================================================================
# THE LOAF - huge, lopsided, slipping sideways like a trophy escaping
# ======================================================================
lx, ly, ang = 1024, 384, -18
# motion arcs + flour puffs where it is sliding away
for r, a0, a1 in ((640, 150, 215), (700, 155, 205)):
    cv.arc(lx, ly, r, int(r * 0.62), a0, a1, (226, 188, 148), 13)
flour_blob(352, 300, 92, seed=71)
flour_blob(1696, 470, 104, seed=72)
flour_blob(1560, 208, 70, seed=73)
# shadow side, then main crust, then golden top (offset layers = volume)
cv.rotated_ellipse(lx + 26, ly + 44, 566, 308, ang, CRUST_D)
cv.rotated_ellipse(lx, ly, 566, 308, ang, CRUST)
cv.rotated_ellipse(lx - 34, ly - 62, 500, 246, ang, CRUST_L)
cv.rotated_ellipse(lx - 90, ly - 116, 380, 168, ang, (240, 192, 116))
# lopsided bulge on the low (slipping) side
cv.rotated_ellipse(lx + 452, ly + 96, 210, 168, ang, CRUST)
cv.rotated_ellipse(lx + 438, ly + 62, 168, 126, ang, CRUST_L)
# the score: one proud slash opening to pale crumb, slightly crooked
sd.bezier(cv, (lx - 310, ly - 196), (lx - 110, ly - 252),
          (lx + 150, ly - 214), (lx + 330, ly - 118), CRUST_D, 62)
sd.bezier(cv, (lx - 310, ly - 196), (lx - 110, ly - 252),
          (lx + 150, ly - 214), (lx + 330, ly - 118), CRUMB, 44)
sd.bezier(cv, (lx - 310, ly - 196), (lx - 110, ly - 252),
          (lx + 150, ly - 214), (lx + 330, ly - 118), (255, 240, 204), 22)
# flour dusting + baked speckles on the crust
flour_blob(lx - 300, ly - 40, 96, seed=81)
flour_blob(lx + 210, ly + 130, 84, seed=82)
sd.speckle(cv, lx - 520, ly - 280, lx + 560, ly + 280, 850,
           [CRUST_D, CRUST_L, (240, 200, 130)], seed=91, rmin=2, rmax=4)
# steam hearts rising off the fresh crust
steam_heart(lx - 560, ly - 150, 38)
steam_heart(lx + 600, ly - 210, 42)
steam_heart(lx + 120, ly - 300, 34)
# falling crumbs + flour motes under the slipping edge
rng = sd.LCG(101)
for i in range(26):
    px = lx + 300 + rng.randint(-60, 340)
    py = ly + 300 + rng.randint(0, 330)
    cv.ellipse(px, py, rng.randint(7, 16), rng.randint(6, 12),
               CRUST if i % 3 else FLOUR)
for i in range(40):
    px = lx + rng.randint(-640, 640)
    py = ly + rng.randint(-320, 420)
    cv.ellipse(px, py, rng.randint(4, 9), rng.randint(4, 9), FLOUR)

# --- hands gripping the loaf (drawn over the crust) ---
def hand(cx, cy, flip):
    cv.ellipse(cx, cy, 86, 74, TEAL, outline=TEAL_D, ow=9)
    for i in range(4):                               # fingers curled over
        fx = cx + flip * (-54 + i * 36)
        cv.thick_line(fx, cy - 40, fx + flip * 12, cy - 118, TEAL, 40)
        cv.ellipse(fx + flip * 12, cy - 122, 21, 21, TEAL_L)
    cv.thick_line(cx + flip * 74, cy + 16, cx + flip * 128, cy - 44, TEAL, 38)
    flour_blob(cx - flip * 20, cy + 34, 58, seed=cx)
hand(478, 560, 1)                                    # left hand, high side
hand(1536, 640, -1)                                  # right hand, low side

# ======================================================================
# FOREGROUND PROPS - the story of the bake, left and right
# ======================================================================
# spilled flour sack, left
sd.soft_shadow(cv, 300, 1760, 240, 56, 24, 20, (90, 52, 34), 0.3,
               lambda y: sd.vgrad_color(counter_stops, y, 1500, H))
cv.polygon([(150, 1760), (452, 1760), (420, 1420), (196, 1400)],
           (232, 210, 176))
cv.polygon([(196, 1400), (420, 1420), (398, 1500), (214, 1484)],
           (214, 188, 148))
flour_blob(308, 1428, 128, seed=111)
cv.rounded_rect(214, 1540, 392, 1664, 16, CREAM, outline=RED, ow=6)
heart(303, 1584, 30, RED)
cv.thick_line(248, 1636, 358, 1636, (170, 150, 140), 8)
flour_blob(520, 1746, 120, seed=112)                 # the spill
# rolling pin resting in the spill
cv.thick_line(400, 1712, 624, 1636, WOOD_L, 64)
cv.thick_line(400, 1712, 624, 1636, WOOD, 34)
cv.thick_line(362, 1724, 408, 1710, WOOD_D, 34)
cv.thick_line(618, 1638, 664, 1626, WOOD_D, 34)
flour_blob(512, 1674, 62, seed=113)
# bubbling starter jar, right - the proud parent of the loaf
sd.soft_shadow(cv, 1760, 1776, 200, 48, 22, 18, (90, 52, 34), 0.3,
               lambda y: sd.vgrad_color(counter_stops, y, 1500, H))
cv.rounded_rect(1636, 1408, 1884, 1776, 44, (252, 244, 228),
                outline=(150, 118, 88), ow=8)
cv.rounded_rect(1656, 1520, 1864, 1756, 34, (240, 214, 168))
for i in range(16):                                  # bubbles
    bx = 1690 + (i * 53) % 150
    by = 1560 + (i * 71) % 170
    cv.ellipse(bx, by, 13 + i % 12, 13 + i % 12, (255, 246, 222))
cv.ellipse(1760, 1512, 108, 40, (248, 228, 188))     # risen dome
cv.ellipse(1720, 1488, 34, 26, (255, 246, 222))
cv.rect(1624, 1362, 1896, 1416, RED)                 # cloth lid
for x in range(1652, 1896, 48):
    cv.ellipse(x, 1389, 12, 12, (255, 220, 205))
cv.thick_line(1636, 1436, 1884, 1436, RED_D, 14)     # string
cv.rounded_rect(1688, 1608, 1832, 1704, 14, CREAM, outline=TEAL_D, ow=6)
heart(1760, 1648, 26, RED)
# wheat stalks in a jug beside the jar
cv.polygon([(1908, 1776), (2010, 1776), (1986, 1580), (1932, 1580)], TEAL)
for i in range(5):
    tx = 1936 + i * 12
    sd.bezier(cv, (1959, 1600), (tx, 1460), (tx - 30 + i * 16, 1360),
              (tx - 44 + i * 24, 1268), (214, 172, 92), 9)
    for t in range(5):
        gx = tx - 40 + i * 22 + (t % 2) * 22 - 11
        gy = 1280 + t * 30
        cv.rotated_ellipse(gx, gy, 15, 30, -28 if t % 2 else 28, GOLD)
# oven mitt hanging on the counter edge, far left
cv.rounded_rect(56, 1560, 196, 1820, 70, RED, outline=RED_D, ow=8)
cv.ellipse(196, 1680, 52, 74, RED, outline=RED_D, ow=8)
for yy in range(1620, 1780, 52):
    cv.thick_line(76, yy, 180, yy, (255, 220, 205), 10)
flour_blob(126, 1750, 56, seed=121)

# --- bakery tent card on the counter: FIRST LOAF! ---
tx, ty = 1180, 1886
sd.soft_shadow(cv, tx, ty + 118, 330, 40, 18, 14, (90, 52, 34), 0.32,
               lambda y: sd.vgrad_color(counter_stops, y, 1500, H))
cv.polygon([(tx - 330, ty + 118), (tx + 330, ty + 118), (tx + 282, ty - 128),
            (tx - 282, ty - 128)], (255, 250, 238))
for i in range(4):                                   # card outline effect
    cv.thick_line(tx - 330 + i * 2, ty + 118, tx - 282 + i * 2, ty - 128,
                  RED, 7)
    cv.thick_line(tx + 330 - i * 2, ty + 118, tx + 282 - i * 2, ty - 128,
                  RED, 7)
cv.thick_line(tx - 282, ty - 128, tx + 282, ty - 128, RED, 9)
cv.thick_line(tx - 330, ty + 118, tx + 330, ty + 118, RED_D, 12)
draw_text(tx, ty - 52, "FIRST", 13, RED_D)
draw_text(tx, ty + 52, "LOAF!", 13, INK)
heart(tx - 238, ty - 52, 24, RED)
heart(tx + 238, ty + 52, 24, RED)
flour_blob(tx - 300, ty + 108, 54, seed=131)

# ---------- grain + sparkles over everything ----------
sd.speckle(cv, 0, 0, W, H, 9000,
           [(255, 255, 255), (240, 220, 196), (226, 198, 168)],
           seed=777, rmin=1, rmax=3)
for sx, sy, ss in [(640, 240, 22), (1420, 180, 18), (560, 900, 16),
                   (1500, 980, 20), (1024, 120, 16), (300, 1080, 14)]:
    sd.sparkle(cv, sx, sy, ss, GOLD_L)

sd.save(cv, sd.output_path("entry.png"), 1024, 1024)
print("wrote", sd.output_path("entry.png"))
