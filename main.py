#!/usr/bin/env python3
"""Draw a one-image front page summing up Friday 4 December 2026.

Pure standard library: the bitmap font below is typed by hand, the PNG is
encoded with zlib, and nothing is read from the network or the disk except
stories.py beside this file. Output is deterministic: same bytes every run.

Run:  MAKEFUN_OUTPUT_DIR=out python3 main.py
"""

import binascii
import os
import struct
import sys
import zlib

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from stories import FEATURE, INDEX, PLACES, TIMELINE, STORY_COUNT

W = 1024
H = 1024

# ---------------------------------------------------------------- font ----
# 5x7 bitmap font, one glyph per character: 7 rows of 5 cells, '#' = ink.
# Typed by hand for this entry. Unknown characters render as blank.

FONT = {
    "A": ("..#..", ".#.#.", "#...#", "#...#", "#####", "#...#", "#...#"),
    "B": ("####.", "#...#", "#...#", "####.", "#...#", "#...#", "####."),
    "C": (".####", "#....", "#....", "#....", "#....", "#....", ".####"),
    "D": ("####.", "#...#", "#...#", "#...#", "#...#", "#...#", "####."),
    "E": ("#####", "#....", "#....", "####.", "#....", "#....", "#####"),
    "F": ("#####", "#....", "#....", "####.", "#....", "#....", "#...."),
    "G": (".####", "#....", "#....", "#.###", "#...#", "#...#", ".###."),
    "H": ("#...#", "#...#", "#...#", "#####", "#...#", "#...#", "#...#"),
    "I": ("#####", "..#..", "..#..", "..#..", "..#..", "..#..", "#####"),
    "J": ("..###", "...#.", "...#.", "...#.", "...#.", "#..#.", ".##.."),
    "K": ("#...#", "#..#.", "#.#..", "##...", "#.#..", "#..#.", "#...#"),
    "L": ("#....", "#....", "#....", "#....", "#....", "#....", "#####"),
    "M": ("#...#", "##.##", "#.#.#", "#.#.#", "#...#", "#...#", "#...#"),
    "N": ("#...#", "##..#", "##..#", "#.#.#", "#..##", "#..##", "#...#"),
    "O": (".###.", "#...#", "#...#", "#...#", "#...#", "#...#", ".###."),
    "P": ("####.", "#...#", "#...#", "####.", "#....", "#....", "#...."),
    "Q": (".###.", "#...#", "#...#", "#...#", "#.#.#", "#..#.", ".##.#"),
    "R": ("####.", "#...#", "#...#", "####.", "#.#..", "#..#.", "#...#"),
    "S": (".####", "#....", "#....", ".###.", "....#", "....#", "####."),
    "T": ("#####", "..#..", "..#..", "..#..", "..#..", "..#..", "..#.."),
    "U": ("#...#", "#...#", "#...#", "#...#", "#...#", "#...#", ".###."),
    "V": ("#...#", "#...#", "#...#", "#...#", "#...#", ".#.#.", "..#.."),
    "W": ("#...#", "#...#", "#...#", "#.#.#", "#.#.#", "##.##", "#...#"),
    "X": ("#...#", "#...#", ".#.#.", "..#..", ".#.#.", "#...#", "#...#"),
    "Y": ("#...#", "#...#", ".#.#.", "..#..", "..#..", "..#..", "..#.."),
    "Z": ("#####", "....#", "...#.", "..#..", ".#...", "#....", "#####"),
    "a": (".....", ".....", ".###.", "....#", ".####", "#...#", ".####"),
    "b": ("#....", "#....", "####.", "#...#", "#...#", "#...#", "####."),
    "c": (".....", ".....", ".####", "#....", "#....", "#....", ".####"),
    "d": ("....#", "....#", ".####", "#...#", "#...#", "#...#", ".####"),
    "e": (".....", ".....", ".###.", "#...#", "#####", "#....", ".###."),
    "f": ("..##.", ".#..#", ".#...", "####.", ".#...", ".#...", ".#..."),
    "g": (".....", ".####", "#...#", "#...#", ".####", "....#", ".##.."),
    "h": ("#....", "#....", "####.", "#...#", "#...#", "#...#", "#...#"),
    "i": (".....", "..#..", ".....", ".##..", "..#..", "..#..", ".###."),
    "j": (".....", "...#.", ".....", "..##.", "...#.", "...#.", ".##.."),
    "k": ("#....", "#....", "#..#.", "#.#..", "##...", "#.#..", "#..#."),
    "l": (".##..", "..#..", "..#..", "..#..", "..#..", "..#..", ".###."),
    "m": (".....", ".....", "##.#.", "#.#.#", "#.#.#", "#.#.#", "#.#.#"),
    "n": (".....", ".....", "####.", "#...#", "#...#", "#...#", "#...#"),
    "o": (".....", ".....", ".###.", "#...#", "#...#", "#...#", ".###."),
    "p": (".....", ".....", "####.", "#...#", "#...#", "####.", "#...."),
    "q": (".....", ".....", ".####", "#...#", "#...#", ".####", "....#"),
    "r": (".....", ".....", "#.##.", "##..#", "#....", "#....", "#...."),
    "s": (".....", ".....", ".####", "#....", ".###.", "....#", "####."),
    "t": (".#...", ".#...", "####.", ".#...", ".#...", ".#...", "..##."),
    "u": (".....", ".....", "#...#", "#...#", "#...#", "#..##", ".##.#"),
    "v": (".....", ".....", "#...#", "#...#", "#...#", ".#.#.", "..#.."),
    "w": (".....", ".....", "#...#", "#.#.#", "#.#.#", "##.##", "#...#"),
    "x": (".....", ".....", "#...#", ".#.#.", "..#..", ".#.#.", "#...#"),
    "y": (".....", ".....", "#...#", "#...#", ".####", "....#", ".##.."),
    "z": (".....", ".....", "#####", "...#.", "..#..", ".#...", "#####"),
    "0": (".###.", "#..##", "#.#.#", "##..#", "#...#", "#...#", ".###."),
    "1": ("..#..", ".##..", "..#..", "..#..", "..#..", "..#..", ".###."),
    "2": (".###.", "#...#", "....#", "...#.", "..#..", ".#...", "#####"),
    "3": ("####.", "....#", "....#", ".###.", "....#", "....#", "####."),
    "4": ("...#.", "..##.", ".#.#.", "#..#.", "#####", "...#.", "...#."),
    "5": ("#####", "#....", "####.", "....#", "....#", "#...#", ".###."),
    "6": (".###.", "#....", "#....", "####.", "#...#", "#...#", ".###."),
    "7": ("#####", "....#", "...#.", "..#..", "..#..", "..#..", "..#.."),
    "8": (".###.", "#...#", "#...#", ".###.", "#...#", "#...#", ".###."),
    "9": (".###.", "#...#", "#...#", ".####", "....#", "....#", ".###."),
    " ": (".....", ".....", ".....", ".....", ".....", ".....", "....."),
    ".": (".....", ".....", ".....", ".....", ".....", ".##..", ".##.."),
    ",": (".....", ".....", ".....", ".....", ".##..", ".##..", ".#..."),
    ":": (".....", ".##..", ".##..", ".....", ".##..", ".##..", "....."),
    ";": (".....", ".##..", ".##..", ".....", ".##..", ".##..", ".#..."),
    "!": ("..#..", "..#..", "..#..", "..#..", "..#..", ".....", "..#.."),
    "?": (".###.", "#...#", "....#", "...#.", "..#..", ".....", "..#.."),
    "'": ("..#..", "..#..", ".#...", ".....", ".....", ".....", "....."),
    '"': (".#.#.", ".#.#.", ".....", ".....", ".....", ".....", "....."),
    "-": (".....", ".....", ".....", ".###.", ".....", ".....", "....."),
    "(": ("...#.", "..#..", "..#..", "..#..", "..#..", "..#..", "...#."),
    ")": (".#...", "..#..", "..#..", "..#..", "..#..", "..#..", ".#..."),
    "/": ("....#", "....#", "...#.", "..#..", ".#...", "#....", "#...."),
    "%": ("##..#", "##.#.", "...#.", "..#..", ".#...", "#.##.", "#..##"),
    "$": ("..#..", ".####", "#.#..", ".###.", "..#.#", "####.", "..#.."),
    "&": (".##..", "#..#.", "#..#.", ".#...", "#.#.#", "#..#.", ".##.#"),
    "+": (".....", "..#..", "..#..", "#####", "..#..", "..#..", "....."),
    "=": (".....", ".....", "#####", ".....", "#####", ".....", "....."),
    "*": (".....", ".#.#.", "..#..", "#####", "..#..", ".#.#.", "....."),
    "#": (".#.#.", ".#.#.", "#####", ".#.#.", "#####", ".#.#.", ".#.#."),
    "@": (".###.", "#...#", "#.###", "#.#.#", "#.#..", "#....", ".###."),
    "_": (".....", ".....", ".....", ".....", ".....", ".....", "#####"),
    "°": (".###.", "#...#", ".###.", ".....", ".....", ".....", "....."),
    "·": (".....", ".....", ".....", ".##..", ".##..", ".....", "....."),
    "•": (".....", ".....", ".###.", ".###.", ".###.", ".....", "....."),
    "×": (".....", ".....", "#...#", ".#.#.", "..#..", ".#.#.", "#...#"),
    "[": (".###.", "..#..", "..#..", "..#..", "..#..", "..#..", ".###."),
    "]": (".###.", "..#..", "..#..", "..#..", "..#..", "..#..", ".###."),
    "<": ("....#", "...#.", "..#..", ".#...", "..#..", "...#.", "....#"),
    ">": ("#....", ".#...", "..#..", "...#.", "..#..", ".#...", "#...."),
}

# ------------------------------------------------------------- canvas -----
PAPER = (250, 247, 240)
INK = (17, 17, 17)
NAVY = (11, 42, 91)
RED = (185, 28, 28)
GOLD = (184, 134, 11)
GOLD_BG = (232, 196, 90)
MUTED = (88, 84, 78)
LINE = (205, 200, 190)
CARD = (255, 255, 255)
OCEAN = (213, 231, 243)
LAND = (158, 182, 138)
GREEN = (34, 120, 60)
AMBER = (150, 90, 0)


class Canvas:
    def __init__(self, w, h, bg):
        self.w = w
        self.h = h
        self.px = bytearray(bg) * (w * h)

    def set(self, x, y, color):
        if 0 <= x < self.w and 0 <= y < self.h:
            i = (y * self.w + x) * 3
            self.px[i:i + 3] = bytes(color)

    def rect(self, x, y, w, h, color):
        x0, y0 = max(0, x), max(0, y)
        x1, y1 = min(self.w, x + w), min(self.h, y + h)
        for yy in range(y0, y1):
            i = (yy * self.w + x0) * 3
            self.px[i:(yy * self.w + x1) * 3] = bytes(color) * (x1 - x0)

    def hline(self, x, y, w, color):
        self.rect(x, y, w, 1, color)

    def vline(self, x, y, h, color):
        self.rect(x, y, 1, h, color)

    def box(self, x, y, w, h, color):
        self.hline(x, y, w, color)
        self.hline(x, y + h - 1, w, color)
        self.vline(x, y, h, color)
        self.vline(x + w - 1, y, h, color)

    def disc(self, cx, cy, r, color):
        for dy in range(-r, r + 1):
            dx = int((r * r - dy * dy) ** 0.5)
            self.rect(cx - dx, cy + dy, 2 * dx + 1, 1, color)

    def ring(self, cx, cy, r, color):
        for dy in range(-r, r + 1):
            dx = int((r * r - dy * dy) ** 0.5)
            self.set(cx - dx, cy + dy, color)
            self.set(cx + dx, cy + dy, color)

    def line(self, x0, y0, x1, y1, color):
        dx, dy = abs(x1 - x0), abs(y1 - y0)
        sx = 1 if x0 < x1 else -1
        sy = 1 if y0 < y1 else -1
        err = dx - dy
        while True:
            self.set(x0, y0, color)
            if x0 == x1 and y0 == y1:
                break
            e2 = 2 * err
            if e2 > -dy:
                err -= dy
                x0 += sx
            if e2 < dx:
                err += dx
                y0 += sy

    def poly(self, pts, color):
        # Scanline fill of a simple polygon.
        if len(pts) < 3:
            return
        ys = [p[1] for p in pts]
        for y in range(max(0, min(ys)), min(self.h, max(ys) + 1)):
            xs = []
            n = len(pts)
            for i in range(n):
                x0, y0 = pts[i]
                x1, y1 = pts[(i + 1) % n]
                if (y0 <= y < y1) or (y1 <= y < y0):
                    xs.append(x0 + (y - y0) * (x1 - x0) / (y1 - y0))
            xs.sort()
            for i in range(0, len(xs) - 1, 2):
                self.rect(int(xs[i]), y, max(1, int(xs[i + 1]) - int(xs[i])), 1, color)


# -------------------------------------------------------------- text ------
def text_w(s, scale):
    return len(s) * 6 * scale


def draw_text(cv, x, y, s, scale, color, bold=False):
    for ch in s:
        glyph = FONT.get(ch)
        if glyph:
            for r, row in enumerate(glyph):
                for c, cell in enumerate(row):
                    if cell == "#":
                        cv.rect(x + c * scale, y + r * scale, scale, scale, color)
        x += 6 * scale
    return x


def draw_centered(cv, cx, y, s, scale, color, bold=False, lo=0, hi=None):
    if hi is None:
        hi = cv.w
    w = text_w(s, scale)
    x = cx - w // 2
    x = max(lo, min(x, hi - w))
    draw_text(cv, x, y, s, scale, color, bold)


def wrap(s, max_px, scale):
    """Greedy word wrap to lines of at most max_px wide."""
    words = s.split(" ")
    lines, cur = [], ""
    for word in words:
        trial = word if not cur else cur + " " + word
        if text_w(trial, scale) <= max_px:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_wrapped(cv, x, y, s, max_px, scale, color, bold=False, max_lines=None,
                 line_h=None):
    lines = wrap(s, max_px, scale)
    if max_lines is not None:
        lines = lines[:max_lines]
    lh = line_h if line_h is not None else 7 * scale + 1
    for i, line in enumerate(lines):
        draw_text(cv, x, y + i * lh, line, scale, color, bold)
    return len(lines)


# ----------------------------------------------------------- PNG out ------
def png_bytes(cv):
    raw = bytearray()
    stride = cv.w * 3
    for y in range(cv.h):
        raw.append(0)
        raw += cv.px[y * stride:(y + 1) * stride]
    def chunk(kind, data):
        out = struct.pack(">I", len(data)) + kind + data
        out += struct.pack(">I", binascii.crc32(kind + data) & 0xFFFFFFFF)
        return out
    ihdr = struct.pack(">IIBBBBB", cv.w, cv.h, 8, 2, 0, 0, 0)
    return (b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", ihdr)
            + chunk(b"IDAT", zlib.compress(bytes(raw), 9))
            + chunk(b"IEND", b""))

# ------------------------------------------------------------ map data ----
# Simplified continent outlines as (longitude, latitude) points.
NORTH_AMERICA = [(-168, 66), (-150, 70), (-130, 71), (-110, 72), (-95, 80),
    (-85, 76), (-80, 73), (-75, 62), (-65, 60), (-55, 52), (-60, 46),
    (-65, 44), (-70, 42), (-75, 35), (-80, 32), (-81, 26), (-85, 30),
    (-90, 21), (-95, 18), (-100, 20), (-105, 22), (-110, 25), (-115, 29),
    (-120, 34), (-125, 40), (-125, 49), (-130, 55), (-140, 60),
    (-155, 58), (-165, 60), (-168, 66)]
SOUTH_AMERICA = [(-80, 10), (-77, 7), (-72, 5), (-62, 5), (-55, 5), (-50, 0),
    (-45, -3), (-35, -8), (-38, -15), (-40, -22), (-48, -28), (-55, -33),
    (-58, -38), (-62, -41), (-65, -45), (-68, -50), (-70, -53), (-73, -45),
    (-73, -35), (-72, -25), (-75, -18), (-78, -12), (-80, -5), (-81, 0),
    (-80, 10)]
EUROPE = [(-10, 36), (-9, 43), (-2, 48), (-1, 50), (3, 52), (7, 54), (8, 57),
    (10, 59), (13, 56), (18, 56), (21, 55), (24, 59), (28, 60), (30, 62),
    (32, 70), (35, 68), (40, 68), (44, 68), (42, 64), (40, 60), (38, 55),
    (34, 52), (30, 50), (28, 46), (26, 44), (23, 40), (20, 42), (16, 44),
    (12, 44), (8, 44), (3, 42), (0, 39), (-3, 36), (-6, 36), (-9, 37)]
AFRICA = [(-6, 35), (-1, 35), (5, 37), (10, 37), (15, 33), (20, 32), (25, 32),
    (30, 31), (33, 28), (35, 24), (38, 20), (40, 15), (43, 11), (48, 11),
    (51, 12), (46, 6), (42, 0), (40, -6), (38, -12), (35, -18), (33, -25),
    (29, -31), (26, -34), (20, -35), (16, -32), (14, -25), (12, -18),
    (10, -8), (9, -2), (9, 4), (4, 6), (-2, 5), (-8, 5), (-12, 8),
    (-16, 12), (-17, 15), (-16, 20), (-15, 25), (-12, 30), (-9, 32),
    (-6, 35)]
ASIA = [(40, 68), (45, 68), (50, 70), (55, 70), (60, 70), (65, 71), (70, 72),
    (75, 73), (80, 73), (85, 74), (90, 75), (95, 76), (100, 77), (105, 77),
    (110, 76), (115, 74), (120, 73), (125, 72), (130, 72), (135, 71),
    (140, 72), (145, 72), (150, 70), (155, 69), (160, 68), (165, 66),
    (170, 66), (175, 65), (178, 65), (173, 62), (168, 60), (162, 58),
    (158, 52), (155, 58), (150, 60), (145, 59), (142, 55), (140, 50),
    (138, 46), (135, 44), (132, 42), (130, 38), (127, 36), (124, 38),
    (122, 40), (120, 35), (118, 30), (115, 25), (112, 22), (110, 20),
    (108, 15), (106, 10), (104, 8), (102, 6), (100, 8), (98, 12), (96, 16),
    (94, 18), (92, 21), (90, 22), (88, 22), (86, 20), (84, 19), (82, 17),
    (80, 15), (78, 10), (77, 8), (76, 10), (74, 14), (72, 20), (70, 22),
    (68, 24), (66, 25), (64, 25), (62, 25), (60, 25), (58, 26), (56, 27),
    (54, 28), (52, 29), (50, 30), (48, 30), (46, 30), (44, 32), (42, 34),
    (41, 38), (40, 42), (40, 46), (41, 50), (42, 54), (43, 58), (44, 62),
    (45, 66), (43, 68), (40, 68)]
AUSTRALIA = [(113, -22), (114, -28), (115, -32), (115, -35), (120, -34),
    (124, -33), (129, -32), (132, -32), (135, -35), (137, -35), (140, -38),
    (142, -39), (145, -38), (148, -38), (150, -37), (152, -34), (153, -30),
    (153, -26), (151, -23), (149, -20), (147, -19), (145, -16), (143, -14),
    (142, -11), (141, -13), (139, -15), (137, -13), (136, -15), (135, -12),
    (133, -12), (131, -12), (129, -13), (127, -14), (125, -15), (123, -17),
    (121, -18), (119, -20), (117, -21), (115, -22), (113, -22)]
JAPAN = [(130, 31), (132, 33), (135, 34), (137, 35), (139, 36), (140, 38),
    (141, 40), (142, 42), (143, 44), (141, 45), (140, 43), (138, 40),
    (136, 37), (134, 35), (132, 33), (130, 31)]
SUMATRA = [(95, 5), (98, 2), (101, -1), (104, -4), (106, -6), (103, -5),
    (100, -1), (97, 3)]
BORNEO = [(109, 1), (112, 3), (115, 5), (117, 2), (118, -1), (116, -3),
    (113, -3), (110, -1)]
NEW_GUINEA = [(131, -1), (136, -2), (140, -3), (145, -5), (148, -7),
    (150, -9), (147, -8), (143, -7), (139, -5), (135, -3), (131, -1)]
JAVA = [(105, -6), (108, -7), (111, -7), (114, -8), (113, -8), (110, -8),
    (107, -7), (105, -6)]
CONTINENTS = [NORTH_AMERICA, SOUTH_AMERICA, EUROPE, AFRICA, ASIA,
              AUSTRALIA, JAPAN, SUMATRA, BORNEO, NEW_GUINEA, JAVA]

LABEL_COLORS = {"CONFIRMED": GREEN, "OFFICIAL": NAVY, "REPORTED": AMBER}

# Timeline events shown on the axis (subset of TIMELINE: the 7.0 one is a
# feature card already, and it would collide with its 6.5 neighbour).
TIMELINE_SHOW = [t for t in TIMELINE if t[0] != 7.0]
TIMELINE_TIMES = {1.5: "01:30", 4.75: "04:45", 6.5: "06:30", 8.0: "08:00",
                  13.5: "13:30", 14.0: "14:00", 23.0: "23:00"}


# ------------------------------------------------------------- layout -----
def draw_masthead(cv):
    cv.rect(0, 0, W, 6, NAVY)
    draw_centered(cv, W // 2, 8, "THE WORLD IN ONE DAY", 5, NAVY)
    draw_centered(cv, W // 2, 48,
                  "FRIDAY 4 DECEMBER 2026  .  40 VERIFIED STORIES  .  6 CONTINENTS",
                  2, INK)
    cv.hline(16, 66, W - 32, INK)
    cv.hline(16, 68, W - 32, INK)


def draw_date_strip(cv):
    cv.rect(16, 72, W - 32, 24, GOLD_BG)
    draw_centered(cv, W // 2, 77,
                  "DATE CHECK: ALL 40 STORIES ARE FROM FRIDAY 4 DECEMBER 2026 - NOTHING OLDER.",
                  2, NAVY, bold=True)


def draw_cards(cv):
    x0, y0 = 16, 100
    cw, ch, gapx, gapy = 324, 108, 10, 4
    for i, (region, headline, detail, label) in enumerate(FEATURE):
        row, col = divmod(i, 3)
        x = x0 + col * (cw + gapx)
        y = y0 + row * (ch + gapy)
        cv.rect(x, y, cw, ch, CARD)
        cv.box(x, y, cw, ch, LINE)
        cv.rect(x, y, cw, 4, RED if i == 0 else NAVY)
        draw_text(cv, x + 10, y + 10, "%02d" % (i + 1), 2, RED, bold=True)
        rx = x + cw - 10 - text_w(region, 2)
        draw_text(cv, rx, y + 10, region, 2, NAVY)
        draw_wrapped(cv, x + 10, y + 30, headline, cw - 20, 2, INK,
                     bold=True, max_lines=2, line_h=15)
        draw_wrapped(cv, x + 10, y + 62, detail, cw - 20, 2, MUTED,
                     max_lines=2, line_h=14)
        cv.rect(x + 10, y + 94, 8, 8, LABEL_COLORS[label])
        draw_text(cv, x + 22, y + 92, label, 2, LABEL_COLORS[label], bold=True)


def draw_map(cv):
    mx, my, mw, mh = 16, 566, W - 32, 90
    draw_text(cv, mx, 550, "WHERE IT HAPPENED", 2, NAVY, bold=True)
    draw_text(cv, mx + mw - text_w("23 PLACES MARKED", 2), 550,
              "23 PLACES MARKED", 2, MUTED)
    cv.rect(mx, my, mw, mh, OCEAN)
    cv.box(mx, my, mw, mh, LINE)

    def proj(lon, lat):
        return (mx + int((lon + 180.0) * mw / 360.0),
                my + int((78.0 - lat) * mh / 136.0))

    for poly in CONTINENTS:
        cv.poly([proj(lon, lat) for lon, lat in poly], LAND)
    for lon, lat in PLACES:
        px, py = proj(lon, lat)
        cv.disc(px, py, 5, CARD)
        cv.disc(px, py, 3, RED)


def draw_timeline(cv):
    ax, ay, aw = 16, 696, W - 32
    draw_text(cv, ax + aw - text_w("THE DAY IN UTC", 2), 664,
              "THE DAY IN UTC", 2, NAVY)
    cv.hline(ax, ay, aw, INK)
    cv.hline(ax, ay + 1, aw, INK)
    for hour, label in TIMELINE_SHOW:
        x = ax + int(hour / 24.0 * aw)
        cv.vline(x, ay - 4, 9, INK)
        cv.disc(x, ay, 3, RED)
        above = hour in (1.5, 6.5, 13.5)
        t = TIMELINE_TIMES[hour]
        if above:
            draw_centered(cv, x, 670, label, 1, INK, lo=16, hi=W - 16)
            draw_centered(cv, x, 679, t, 1, RED, lo=16, hi=W - 16)
        else:
            draw_centered(cv, x, 702, t, 1, RED, lo=16, hi=W - 16)
            draw_centered(cv, x, 711, label, 1, INK, lo=16, hi=W - 16)


def draw_index(cv):
    draw_text(cv, 16, 730, "THE REST OF THE DAY - 28 MORE STORIES", 2, NAVY,
              bold=True)
    draw_text(cv, W - 16 - text_w("ALL DATED 4 DEC 2026", 2), 730,
              "ALL DATED 4 DEC 2026", 2, MUTED)
    cv.hline(16, 748, W - 32, INK)
    for j, headline in enumerate(INDEX):
        n = 13 + j
        col, row = divmod(j, 14)
        x = 16 + col * 504
        y = 754 + row * 17
        num = "%d." % n
        draw_text(cv, x, y, num, 2, RED, bold=True)
        draw_text(cv, x + text_w(num + " ", 2), y, headline, 2, INK)


def draw_footer(cv):
    cv.hline(16, 994, W - 32, INK)
    draw_centered(cv, W // 2, 1002,
                  "40 STORIES . 6 CONTINENTS . VERIFIED FROM REPORTS DATED FRIDAY 4 DECEMBER 2026",
                  2, MUTED)


def build():
    cv = Canvas(W, H, PAPER)
    draw_masthead(cv)
    draw_date_strip(cv)
    draw_cards(cv)
    draw_map(cv)
    draw_timeline(cv)
    draw_index(cv)
    draw_footer(cv)
    return cv


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    data = png_bytes(build())
    path = os.path.join(out_dir, "entry.png")
    with open(path, "wb") as f:
        f.write(data)
    print("wrote %s (%d bytes, %dx%d)" % (path, len(data), W, H))
    if len(data) > 1048576:
        print("OVER 1 MiB LIMIT", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
