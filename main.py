#!/usr/bin/env python3
"""World's Worst Alarm Clock: Wake the Cat.

Self-contained procedural cartoon renderer (Python 3.13 stdlib only).
Writes one 1024x1024 PNG to /output/entry.png. No text anywhere.
Deterministic: no randomness, fixed geometry.
"""
import math
import os
import struct
import zlib

W = 1024
H = 1024

# ---- palette ---------------------------------------------------------
CREAM = (255, 243, 214)
FLOOR = (196, 222, 235)
SHADOW = (178, 205, 220)
OUTLINE = (74, 44, 28)
ORANGE = (244, 143, 50)
ORANGE_DARK = (214, 105, 28)
ORANGE_LIGHT = (255, 178, 92)
BELLY = (255, 226, 172)
PINK = (244, 143, 143)
RED = (226, 62, 52)
RED_DARK = (178, 38, 32)
TEAL = (38, 164, 165)
TEAL_DARK = (22, 120, 122)
WHITE = (255, 255, 255)
CLOUD = (255, 255, 255)
CLOUD_EDGE = (214, 226, 232)
YELLOW = (255, 205, 60)
YELLOW_DARK = (232, 164, 20)
BLUE = (96, 172, 224)
BLACK = (40, 26, 20)
MOUTH = (122, 32, 28)
TONGUE = (244, 120, 120)

buf = bytearray(W * H * 3)


def _span(y, x0, x1, color):
    if y < 0 or y >= H:
        return
    if x0 < 0:
        x0 = 0
    if x1 >= W:
        x1 = W - 1
    if x1 < x0:
        return
    n = x1 - x0 + 1
    buf[y * W * 3 + x0 * 3: y * W * 3 + (x1 + 1) * 3] = bytes(color) * n


def fill_rect(x0, y0, x1, y1, color):
    for y in range(max(0, y0), min(H, y1 + 1)):
        _span(y, x0, x1, color)


def fill_ellipse(cx, cy, rx, ry, color):
    if rx <= 0 or ry <= 0:
        return
    for y in range(max(0, cy - ry), min(H, cy + ry + 1)):
        t = (y - cy) / ry
        if t < -1.0 or t > 1.0:
            continue
        dx = int(rx * math.sqrt(max(0.0, 1.0 - t * t)))
        _span(y, cx - dx, cx + dx, color)


def fill_circle(cx, cy, r, color):
    fill_ellipse(cx, cy, r, r, color)


def fill_polygon(pts, color):
    if len(pts) < 3:
        return
    ymin = max(0, min(p[1] for p in pts))
    ymax = min(H - 1, max(p[1] for p in pts))
    n = len(pts)
    for y in range(ymin, ymax + 1):
        xs = []
        for i in range(n):
            x0, y0 = pts[i]
            x1, y1 = pts[(i + 1) % n]
            if (y0 <= y < y1) or (y1 <= y < y0):
                xs.append(x0 + (y - y0) * (x1 - x0) / (y1 - y0))
        xs.sort()
        for k in range(0, len(xs) - 1, 2):
            _span(y, int(math.ceil(xs[k])), int(math.floor(xs[k + 1])), color)


def thick_line(x0, y0, x1, y1, w, color):
    dx, dy = x1 - x0, y1 - y0
    length = math.hypot(dx, dy)
    if length == 0:
        fill_circle(x0, y0, w // 2, color)
        return
    ux, uy = -dy / length * w / 2.0, dx / length * w / 2.0
    fill_polygon([
        (int(x0 + ux), int(y0 + uy)), (int(x1 + ux), int(y1 + uy)),
        (int(x1 - ux), int(y1 - uy)), (int(x0 - ux), int(y0 - uy)),
    ], color)
    fill_circle(x0, y0, w // 2, color)
    fill_circle(x1, y1, w // 2, color)


def arc_line(cx, cy, r, a0, a1, w, color, step=8):
    pts = []
    a = a0
    while a <= a1:
        rad = math.radians(a)
        pts.append((int(cx + r * math.cos(rad)), int(cy + r * math.sin(rad))))
        a += step
    rad = math.radians(a1)
    pts.append((int(cx + r * math.cos(rad)), int(cy + r * math.sin(rad))))
    for i in range(len(pts) - 1):
        thick_line(pts[i][0], pts[i][1], pts[i + 1][0], pts[i + 1][1], w, color)


def star(cx, cy, r_out, r_in, color, points=5, rot=-90):
    pts = []
    for i in range(points * 2):
        r = r_out if i % 2 == 0 else r_in
        a = math.radians(rot + i * 180.0 / points)
        pts.append((int(cx + r * math.cos(a)), int(cy + r * math.sin(a))))
    fill_polygon(pts, color)


def outlined_ellipse(cx, cy, rx, ry, color, edge=8):
    fill_ellipse(cx, cy, rx + edge, ry + edge, OUTLINE)
    fill_ellipse(cx, cy, rx, ry, color)


def outlined_circle(cx, cy, r, color, edge=8):
    outlined_ellipse(cx, cy, r, r, color, edge)


# ---- scene -----------------------------------------------------------
def draw():
    # background: cream wall + pale blue floor
    fill_rect(0, 0, W - 1, H - 1, CREAM)
    fill_rect(0, 780, W - 1, H - 1, FLOOR)
    # soft floor shadows
    fill_ellipse(640, 830, 360, 42, SHADOW)
    fill_ellipse(260, 850, 190, 30, SHADOW)

    # ---- dream cloud above the cat (tiny fish inside, no text) ----
    for (dx, dy) in ((-14, 8), (0, 0), (14, 6)):
        fill_circle(700 + dx * 3, 176 + dy, 34, CLOUD_EDGE)
    fill_ellipse(760, 190, 150, 62, CLOUD_EDGE)
    fill_ellipse(700, 205, 62, 48, CLOUD_EDGE)
    fill_ellipse(760, 185, 138, 54, CLOUD)
    fill_ellipse(700, 200, 54, 42, CLOUD)
    fill_ellipse(820, 200, 54, 42, CLOUD)
    fill_circle(700, 168, 42, CLOUD)
    fill_circle(760, 158, 48, CLOUD)
    fill_circle(815, 170, 40, CLOUD)
    # tiny fish dreaming in the cloud
    fill_ellipse(770, 195, 34, 16, TEAL)
    fill_polygon([(800, 195), (828, 178), (828, 212)], TEAL_DARK)
    fill_circle(752, 190, 4, BLACK)
    arc_line(770, 195, 22, 300, 60, 4, TEAL_DARK)
    # dream puffs trailing down to the cat
    fill_circle(560, 430, 16, CLOUD)
    fill_circle(610, 360, 22, CLOUD)
    fill_circle(665, 295, 28, CLOUD)

    # ---- pillow / blanket under the cat ----
    outlined_ellipse(650, 790, 330, 88, WHITE, edge=9)
    fill_ellipse(650, 782, 300, 70, (245, 250, 252))
    # blanket fold stripes
    thick_line(380, 790, 920, 790, 6, CLOUD_EDGE)

    # ---- cat tail wrapped around the ball (behind body, front tip) ----
    arc_line(660, 640, 252, 15, 165, 52, OUTLINE, step=6)
    arc_line(660, 640, 252, 15, 165, 38, ORANGE, step=6)
    arc_line(660, 640, 252, 120, 165, 38, ORANGE_DARK, step=6)
    fill_circle(905, 700, 26, OUTLINE)
    fill_circle(905, 700, 19, ORANGE)

    # ---- cat body: big curled sleep ball ----
    outlined_ellipse(660, 640, 272, 212, ORANGE, edge=10)
    # darker stripes on the back
    fill_ellipse(560, 470, 56, 18, ORANGE_DARK)
    fill_ellipse(680, 454, 64, 18, ORANGE_DARK)
    fill_ellipse(800, 478, 52, 18, ORANGE_DARK)
    fill_ellipse(500, 500, 44, 16, ORANGE_DARK)
    # cream belly patch
    fill_ellipse(710, 730, 150, 88, BELLY)
    # back paw peeking out at the bottom
    outlined_ellipse(820, 790, 52, 30, BELLY, edge=6)

    # ---- cat head (resting on its paws, facing the clock) ----
    # ears first (behind head)
    fill_polygon([(418, 540), (452, 452), (500, 528)], OUTLINE)
    fill_polygon([(428, 532), (454, 466), (488, 522)], ORANGE)
    fill_polygon([(440, 520), (456, 480), (474, 514)], PINK)
    fill_polygon([(548, 528), (582, 452), (616, 540)], OUTLINE)
    fill_polygon([(558, 522), (580, 466), (604, 532)], ORANGE)
    fill_polygon([(570, 514), (580, 480), (594, 520)], PINK)
    # head
    outlined_circle(515, 615, 118, ORANGE, edge=9)
    # forehead stripes
    fill_ellipse(470, 512, 34, 12, ORANGE_DARK)
    fill_ellipse(540, 505, 34, 12, ORANGE_DARK)
    # closed eyes: peaceful downward curves
    arc_line(465, 592, 30, 15, 165, 9, OUTLINE)
    arc_line(565, 592, 30, 15, 165, 9, OUTLINE)
    # nose + blissful smile
    fill_polygon([(500, 640), (530, 640), (515, 656)], PINK)
    arc_line(515, 648, 24, 15, 165, 8, OUTLINE)
    # whiskers
    thick_line(420, 640, 478, 652, 4, OUTLINE)
    thick_line(422, 668, 478, 662, 4, OUTLINE)
    thick_line(610, 652, 552, 652, 4, OUTLINE)
    thick_line(608, 668, 552, 662, 4, OUTLINE)
    # front paw tucked under the chin, one toe twitching up
    outlined_ellipse(450, 716, 58, 34, BELLY, edge=6)
    thick_line(470, 700, 500, 688, 5, OUTLINE)
    fill_circle(500, 686, 7, BELLY)

    # ---- alarm clock character (left, leaning into the cat) ----
    # stick legs
    thick_line(215, 700, 185, 838, 14, OUTLINE)
    thick_line(305, 700, 340, 838, 14, OUTLINE)
    fill_ellipse(185, 842, 26, 12, OUTLINE)
    fill_ellipse(340, 842, 26, 12, OUTLINE)
    # ringing bells on top
    outlined_circle(168, 452, 40, YELLOW, edge=7)
    outlined_circle(352, 452, 40, YELLOW, edge=7)
    fill_circle(168, 452, 10, YELLOW_DARK)
    fill_circle(352, 452, 10, YELLOW_DARK)
    # hammer between the bells
    thick_line(260, 440, 260, 408, 10, OUTLINE)
    fill_circle(260, 402, 12, OUTLINE)
    # motion arcs + impact stars around the bells
    arc_line(168, 452, 62, 200, 340, 8, TEAL)
    arc_line(352, 452, 62, 200, 340, 8, TEAL)
    arc_line(168, 452, 80, 210, 310, 6, YELLOW_DARK)
    arc_line(352, 452, 80, 230, 330, 6, YELLOW_DARK)
    star(108, 400, 22, 9, YELLOW)
    star(412, 400, 22, 9, YELLOW)
    star(260, 372, 18, 8, YELLOW)
    # clock body
    outlined_circle(260, 585, 148, RED, edge=10)
    # clock face
    outlined_circle(260, 585, 104, WHITE, edge=7)
    # panicked eyes looking at the cat (to the right)
    fill_ellipse(228, 560, 20, 28, OUTLINE)
    fill_ellipse(292, 560, 20, 28, OUTLINE)
    fill_ellipse(228, 560, 16, 24, WHITE)
    fill_ellipse(292, 560, 16, 24, WHITE)
    fill_circle(234, 562, 8, BLACK)
    fill_circle(298, 562, 8, BLACK)
    fill_circle(237, 559, 3, WHITE)
    fill_circle(301, 559, 3, WHITE)
    # raised panicked eyebrows
    thick_line(205, 522, 248, 508, 8, OUTLINE)
    thick_line(272, 508, 315, 522, 8, OUTLINE)
    # open shouting mouth (no text)
    fill_ellipse(260, 632, 30, 22, MOUTH)
    fill_ellipse(260, 640, 20, 12, TONGUE)
    # sweat drops flying off
    fill_polygon([(392, 470), (404, 492), (380, 492)], BLUE)
    fill_circle(392, 496, 9, BLUE)
    fill_polygon([(150, 500), (162, 522), (138, 522)], BLUE)
    fill_circle(150, 526, 9, BLUE)
    fill_polygon([(408, 560), (418, 580), (398, 580)], BLUE)
    fill_circle(408, 584, 8, BLUE)
    # arm 1: leaning in, poking the cat's cheek
    thick_line(392, 600, 452, 640, 16, OUTLINE)
    thick_line(392, 600, 452, 640, 10, RED_DARK)
    fill_circle(456, 642, 12, OUTLINE)
    fill_circle(456, 642, 8, RED_DARK)
    # arm 2: waving a tiny flag
    thick_line(128, 600, 96, 480, 16, OUTLINE)
    thick_line(128, 600, 96, 480, 10, RED_DARK)
    thick_line(96, 480, 96, 408, 8, OUTLINE)
    fill_polygon([(96, 404), (182, 430), (96, 458)], TEAL)
    # speed / effort lines around the clock
    thick_line(60, 640, 110, 640, 7, TEAL)
    thick_line(52, 680, 108, 680, 7, YELLOW_DARK)
    thick_line(64, 720, 112, 720, 7, TEAL)
    thick_line(400, 700, 420, 740, 6, TEAL)


def encode_png(path):
    raw = bytearray()
    for y in range(H):
        raw.append(0)
        raw += buf[y * W * 3:(y + 1) * W * 3]
    comp = zlib.compress(bytes(raw), 6)

    def chunk(tag, data):
        c = struct.pack(">I", len(data)) + tag + data
        c += struct.pack(">I", zlib.crc32(tag + data) & 0xFFFFFFFF)
        return c

    ihdr = struct.pack(">IIBBBBB", W, H, 8, 2, 0, 0, 0)
    png = b"\x89PNG\r\n\x1a\n"
    png += chunk(b"IHDR", ihdr)
    png += chunk(b"IDAT", comp)
    png += chunk(b"IEND", b"")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "wb") as f:
        f.write(png)


def main():
    draw()
    encode_png("/output/entry.png")


if __name__ == "__main__":
    main()
