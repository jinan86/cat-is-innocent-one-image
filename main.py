#!/usr/bin/env python3
"""One Image: The Cat Is Innocent.

A serene, haloed cat sits in a perfect blameless pose while a bold trail
of muddy pawprints leads straight to its one still-dirty paw.
Pure stdlib: the PNG is written by hand with zlib + struct.
"""

import math
import os
import struct
import zlib

W = H = 1024

# Palette: flat, high contrast, thumbnail friendly.
WALL = (176, 216, 210)      # pale teal
FLOOR = (250, 238, 214)     # warm cream
RUG = (238, 196, 160)
CAT = (244, 141, 52)        # bold orange
CAT_DARK = (214, 105, 32)
CREAM = (255, 244, 224)
PINK = (244, 150, 160)
INK = (62, 40, 28)
MUD = (96, 58, 32)          # dark brown pawprints
MUD_LIGHT = (128, 84, 46)
GOLD = (250, 196, 60)

pixels = bytearray(W * H * 3)


def put(x, y, color):
    if 0 <= x < W and 0 <= y < H:
        i = (y * W + x) * 3
        pixels[i:i + 3] = bytes(color)


def rect(x0, y0, x1, y1, color):
    for y in range(max(0, y0), min(H, y1)):
        row = y * W * 3
        for x in range(max(0, x0), min(W, x1)):
            i = row + x * 3
            pixels[i:i + 3] = bytes(color)


def ellipse(cx, cy, rx, ry, color):
    for y in range(int(cy - ry), int(cy + ry) + 1):
        for x in range(int(cx - rx), int(cx + rx) + 1):
            if ((x - cx) / rx) ** 2 + ((y - cy) / ry) ** 2 <= 1.0:
                put(x, y, color)


def circle(cx, cy, r, color):
    ellipse(cx, cy, r, r, color)


def polygon(points, color):
    xs = [p[0] for p in points]
    ys = [p[1] for p in points]
    for y in range(int(min(ys)), int(max(ys)) + 1):
        for x in range(int(min(xs)), int(max(xs)) + 1):
            inside = False
            j = len(points) - 1
            for i in range(len(points)):
                xi, yi = points[i]
                xj, yj = points[j]
                if (yi > y) != (yj > y) and x < (xj - xi) * (y - yi) / (yj - yi) + xi:
                    inside = not inside
                j = i
            if inside:
                put(x, y, color)


def thick_line(x0, y0, x1, y1, width, color):
    steps = max(2, int(math.hypot(x1 - x0, y1 - y0) * 2))
    for s in range(steps + 1):
        t = s / steps
        circle(x0 + (x1 - x0) * t, y0 + (y1 - y0) * t, width / 2, color)


def arc(cx, cy, rx, ry, start_deg, end_deg, width, color):
    steps = 160
    for s in range(steps + 1):
        a = math.radians(start_deg + (end_deg - start_deg) * s / steps)
        circle(cx + rx * math.cos(a), cy + ry * math.sin(a), width / 2, color)


def pawprint(cx, cy, scale, angle_deg, color):
    """One muddy pawprint: big pad plus four toes, rotated to face travel."""
    a = math.radians(angle_deg)
    ca, sa = math.cos(a), math.sin(a)

    def place(dx, dy, rx, ry):
        # rotate the offset, draw an axis-aligned blob (flat style)
        x = cx + dx * ca - dy * sa
        y = cy + dx * sa + dy * ca
        ellipse(x, y, rx, ry, color)

    place(0, 10 * scale, 34 * scale, 27 * scale)          # main pad
    for dx, dy in ((-38, -22), (-14, -36), (14, -36), (38, -22)):
        place(dx * scale, dy * scale, 13 * scale, 17 * scale)


def draw():
    # Room: wall, floor, skirting line, rug.
    rect(0, 0, W, 640, WALL)
    rect(0, 640, W, H, FLOOR)
    rect(0, 628, W, 644, (146, 190, 182))
    ellipse(620, 905, 380, 95, RUG)
    ellipse(620, 905, 300, 68, (244, 210, 180))

    # The evidence: a bold muddy trail from bottom-left straight to the cat.
    trail = [
        (78, 968, 1.3, 52),
        (205, 888, 1.25, 50),
        (322, 828, 1.2, 47),
        (432, 862, 1.15, 38),
    ]
    for x, y, s, ang in trail:
        pawprint(x, y, s, ang, MUD)
    # Mud flecks kicked up along the way.
    for x, y, r in ((140, 935, 9), (268, 862, 8), (378, 800, 9), (492, 822, 7)):
        circle(x, y, r, MUD_LIGHT)

    cx = 640  # cat centre x

    # Sitting body: wide haunches tapering to the chest.
    ellipse(cx, 700, 205, 225, CAT)
    ellipse(cx, 735, 128, 175, CREAM)          # chest/belly
    ellipse(cx - 178, 845, 82, 62, CAT)        # haunches
    ellipse(cx + 178, 845, 82, 62, CAT)

    # Tail curled neatly around the front of the base, tip tucked at the side.
    arc(cx, 828, 252, 100, 18, 168, 50, CAT_DARK)
    arc(cx, 828, 252, 100, 18, 168, 36, CAT)
    circle(cx + 238, 862, 27, CREAM)           # tail tip, resting on the curl

    # Front legs held perfectly straight and prim.
    rect(cx - 86, 700, cx - 34, 905, CAT)
    rect(cx + 34, 700, cx + 86, 905, CAT)
    ellipse(cx - 60, 702, 26, 18, CAT)
    ellipse(cx + 60, 702, 26, 18, CAT)
    ellipse(cx - 60, 905, 56, 32, MUD)         # THE dirty paw, trail side
    ellipse(cx - 84, 890, 17, 11, MUD_LIGHT)
    ellipse(cx + 60, 905, 52, 30, CREAM)       # spotless other paw
    for dx in (-18, 0, 18):                    # toe lines on clean paw
        thick_line(cx + 60 + dx, 888, cx + 60 + dx, 902, 5, CAT_DARK)

    # Head: big, round, utterly blameless.
    polygon([(cx - 165, 395), (cx - 195, 215), (cx - 45, 300)], CAT)   # ears
    polygon([(cx + 165, 395), (cx + 195, 215), (cx + 45, 300)], CAT)
    polygon([(cx - 150, 372), (cx - 168, 262), (cx - 78, 315)], PINK)
    polygon([(cx + 150, 372), (cx + 168, 262), (cx + 78, 315)], PINK)
    circle(cx, 445, 190, CAT)
    ellipse(cx, 520, 105, 72, CREAM)           # muzzle patch

    # Forehead stripes.
    for dx in (-62, 0, 62):
        thick_line(cx + dx, 272, cx + dx, 312, 17, CAT_DARK)

    # Serene closed eyes: calm downward arcs, a touch too peaceful.
    arc(cx - 82, 438, 46, 34, 15, 165, 13, INK)
    arc(cx + 82, 438, 46, 34, 15, 165, 13, INK)

    # Tiny nose and a small, satisfied, innocent smile.
    polygon([(cx - 17, 498), (cx + 17, 498), (cx, 520)], PINK)
    arc(cx - 26, 522, 27, 20, 10, 150, 8, INK)
    arc(cx + 26, 522, 27, 20, 30, 170, 8, INK)

    # Cheek blush and whiskers.
    ellipse(cx - 128, 512, 34, 18, PINK)
    ellipse(cx + 128, 512, 34, 18, PINK)
    for side in (-1, 1):
        for dy, tilt in ((-16, -14), (2, 0), (20, 14)):
            thick_line(cx + side * 95, 505 + dy,
                       cx + side * 225, 505 + dy + tilt, 6, INK)

    # A halo. Obviously. It has done nothing wrong, ever.
    arc(cx, 205, 105, 30, 0, 360, 20, GOLD)


def write_png(path):
    raw = bytearray()
    stride = W * 3
    for y in range(H):
        raw.append(0)  # filter: none
        raw.extend(pixels[y * stride:(y + 1) * stride])

    def chunk(tag, data):
        c = struct.pack(">I", len(data)) + tag + data
        return c + struct.pack(">I", zlib.crc32(tag + data) & 0xFFFFFFFF)

    png = b"\x89PNG\r\n\x1a\n"
    png += chunk(b"IHDR", struct.pack(">IIBBBBB", W, H, 8, 2, 0, 0, 0))
    png += chunk(b"IDAT", zlib.compress(bytes(raw), 9))
    png += chunk(b"IEND", b"")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "wb") as f:
        f.write(png)


if __name__ == "__main__":
    draw()
    write_png("/output/entry.png")
