# Copyright (C) 2026 Bagaskara Amukti Palapa
# SPDX-License-Identifier: MIT
"""Bagian denah yang dipakai lantai 1 dan lantai 2: grid, dinding, kusen, kolom, tangga, perabot, label, dimensi."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lib import *
import proyek as P

O = [0.0, 0.0]   # titik (0,0) lokal rumah di model space


def X(x):
    return O[0] + x


def Y(y):
    return O[1] + y


def lrect(x1, y1, x2, y2, L):
    return rect(X(x1), Y(y1), X(x2), Y(y2), L)


def lline(x1, y1, x2, y2, L):
    return line(X(x1), Y(y1), X(x2), Y(y2), L)


def ltext(s, x, y, h, L="G-TEKS", just="l", rot=0.0):
    return text(s, X(x), Y(y), h, L, rot=rot, just=just)


def lcircle(x, y, r, L):
    return circle(X(x), Y(y), r, L)


# ---------- grid & dimensi ----------
def grid_dims(fl):
    top = 10500 + 500 if fl == 1 else 8000 + 1400
    for lab, gx in P.GRID_X:
        e = lline(gx, -900 if fl == 1 else -1300, gx, top + 1500, "A-GRID")
        center_lt(e, 12)
        bubble(X(gx), Y(top + 1850), lab)
    for lab, gy in P.GRID_Y:
        e = lline(-3200, gy, 8700, gy, "A-GRID")
        center_lt(e, 12)
        bubble(X(-3550), Y(gy), lab)
    xs = [X(g) for _, g in P.GRID_X]
    ys = [Y(g) for _, g in P.GRID_Y]
    chain_h(xs, Y(8000), Y(top))
    dimh(xs[0], xs[-1], Y(8000), Y(top + 700))
    chain_v(ys, X(0), X(-650))
    dimv(ys[0], ys[-1], X(0), X(-1200))
    chain_v(ys, X(8000), X(8900))
    # rangkai bukaan dinding kanan & depan
    xo = sorted({0, 8000} | {v for (f, k, ax, c, a, b) in P.OPENINGS if f == fl and ax == "x" and c == 8000 for v in (a, b)})
    chain_v([Y(v) for v in xo], X(8000), X(9700))
    yfront = 0 if fl == 1 else P.L2_Y0
    fo = sorted({0, 8000} | {v for (f, k, ax, c, a, b) in P.OPENINGS if f == fl and ax == "y" and c == yfront for v in (a, b)})
    chain_h([X(v) for v in fo], Y(yfront), Y(-2700 if fl == 1 else -1300))


# ---------- dinding, kolom, kusen ----------
def walls_floor(fl):
    segs = [(X(a), Y(b), X(c), Y(d)) for (a, b, c, d) in P.WALLS[fl]]
    cuts = []
    for (f, k, ax, c, a, b) in P.OPENINGS:
        if f != fl:
            continue
        if ax == "y":
            cuts.append((X(a), Y(c - 80), X(b), Y(c + 80)))
        else:
            cuts.append((X(c - 80), Y(a), X(c + 80), Y(b)))
    walls(segs, cuts)


def columns(fl):
    cols = [c for c in P.COLUMNS if not (fl == 2 and c in P.COL_FRONT_LOW)]
    for (x, y) in cols:
        lrect(x - 125, y - 125, x + 125, y + 125, "S-STRUKTUR")
        lline(x - 125, y - 125, x + 125, y + 125, "S-STRUKTUR")
        lline(x - 125, y + 125, x + 125, y - 125, "S-STRUKTUR")
    for (x, y) in (P.KP_L1 if fl == 1 else P.KP_L2):
        lrect(x - 75, y - 75, x + 75, y + 75, "S-STRUKTUR")
        lline(x - 75, y - 75, x + 75, y + 75, "S-STRUKTUR")


DOOR_DIR = {(1, "P2", 3000): 180, (1, "P3", 6500): 0, (1, "P4", 3000): 0,
            (2, "P2", 4000): 0, (2, "P3", 3000): 180}


def kusen(fl):
    for (f, k, ax, c, a, b) in P.OPENINGS:
        if f != fl:
            continue
        w = b - a
        if k.startswith("PG"):
            sliding(X(a), X(b), Y(c))
            ltext(k, (a + b) / 2, c + (300 if c == 8000 else -420), 150, "A-KUSEN", just="c")
        elif k.startswith("P"):
            if ax == "y":
                door(X(a), Y(c), w, 0, 90)
                ltext(k, a + w / 2, c - 380, 150, "A-KUSEN", just="c")
            else:
                op = DOOR_DIR.get((f, k, c), 180)
                door(X(c), Y(a), w, 90, op)
                ltext(k, c + (180 if op == 180 else -180), (a + b) / 2, 140, "A-KUSEN", just="mc", rot=90)
        else:
            if ax == "y":
                win_h(X(a), X(b), Y(c))
                ltext(k, (a + b) / 2, c + (280 if c == 8000 else -400), 150, "A-KUSEN", just="c")
            else:
                win_v(Y(a), Y(b), X(c))
                off = -420 if c == 0 else 420
                ltext(k, c + off, (a + b) / 2, 150, "A-KUSEN", just="mc", rot=90)


# ---------- tangga U ----------
def stair(fl):
    L = "A-TANGGA"
    lrect(1000, 4000, 3000, 5000, L)
    lrect(1000, 3000, 3000, 4000, L)
    lline(1000, 3950, 3000, 3950, L); lline(1000, 4050, 3000, 4050, L)
    for k in range(1, 8):
        xa = 1000 + 250 * k
        e1 = lline(xa, 4000, xa, 5000, L)
        e2 = lline(xa, 3000, xa, 4000, L)
        if fl == 1:
            if xa < 2000:
                hidden_lt(e1, 6)
            hidden_lt(e2, 6)
    if fl == 1:
        pl([(X(2050), Y(4000)), (X(1950), Y(4450)), (X(2100), Y(4550)), (X(2000), Y(5000))], L)
        arrow(X(2900), Y(4500), X(2250), Y(4500), L, 150)
        ltext("NAIK", 2350, 4650, 140, L)
        lline(1000, 4950, 3000, 4950, L)
        ltext("GUDANG", 1350, 3350, 150)
        ltext("bawah tangga", 1350, 3120, 120)
    else:
        arrow(X(2900), Y(3500), X(1150), Y(3500), L, 150)
        lline(1150, 3500, 1150, 4500, L)
        arrow(X(1150), Y(4500), X(2900), Y(4500), L, 150)
        ltext("TURUN", 1800, 3600, 140, L)
    ltext("bordes +1,60", 500, 3300, 120, L, rot=90, just="l")


# ---------- perabot ----------
F = "A-PERABOT"


def bed(x1, y1, x2, y2, head="y2"):
    lrect(x1, y1, x2, y2, F)
    if head == "y2":
        lline(x1, y2 - 500, x2, y2 - 500, F)
        w = (x2 - x1 - 300) / 2
        lrect(x1 + 100, y2 - 450, x1 + 100 + w, y2 - 100, F)
        lrect(x2 - 100 - w, y2 - 450, x2 - 100, y2 - 100, F)
    else:  # kepala di x2
        lline(x2 - 500, y1, x2 - 500, y2, F)
        lrect(x2 - 450, y1 + 100, x2 - 100, y2 - 100, F)


def chair(cx, cy, s=450):
    lrect(cx - s / 2, cy - s / 2, cx + s / 2, cy + s / 2, F)


def wardrobe(x1, y1, x2, y2):
    lrect(x1, y1, x2, y2, F)
    lline(x1, y1, x2, y2, F)
    lline(x1, y2, x2, y1, F)


def kloset(x1, y1, x2, y2, tank="x1"):
    lrect(x1, y1, x2, y2, F)
    if tank == "x1":
        lrect(x1, y1 + 50, x1 + 180, y2 - 50, F)
        ellipse(X((x1 + 180 + x2) / 2), Y((y1 + y2) / 2), (x2 - x1 - 220) / 2, (y2 - y1 - 120) / 2, F)
    else:
        lrect(x2 - 180, y1 + 50, x2, y2 - 50, F)
        ellipse(X((x1 + x2 - 180) / 2), Y((y1 + y2) / 2), (x2 - x1 - 220) / 2, (y2 - y1 - 120) / 2, F)


def wastafel(x1, y1, x2, y2):
    lrect(x1, y1, x2, y2, F)
    ellipse(X((x1 + x2) / 2), Y((y1 + y2) / 2), (x2 - x1) / 2 - 70, (y2 - y1) / 2 - 70, F)


def shower(x1, y1, x2, y2):
    lrect(x1, y1, x2, y2, F)
    lline(x1, y1, x2, y2, F); lline(x1, y2, x2, y1, F)
    lcircle((x1 + x2) / 2, (y1 + y2) / 2, 60, F)


def counter(x1, y1, x2, y2):
    lrect(x1, y1, x2, y2, F)


# ---------- label ruang & elevasi ----------
SHORT = {
    "Kamar Tidur Bawah (Tamu/Kerja)": ("KAMAR TIDUR", "tamu / kerja"),
    "Foyer": ("FOYER", ""), "Ruang Tengah / Hall": ("HALL", ""),
    "Tangga + Gudang Bawah Tangga": (None, ""), "Dapur": ("DAPUR", "+ island"),
    "Pantry": ("PANTRY", ""), "Kamar Mandi Bawah": ("KM", ""),
    "Ruang Keluarga & Ruang Makan (Open Plan)": ("R. KELUARGA & R. MAKAN", "open plan"),
    "Sudut Kerja/Baca": ("SUDUT KERJA", ""), "Void Tangga": (None, ""),
    "Kamar Mandi Atas": ("KM ATAS", ""), "Linen & Ruang Setrika": ("LINEN & SETRIKA", ""),
    "Hall Lantai 2": (None, ""), "Master Bedroom": ("MASTER BEDROOM", ""),
    "Kamar Tidur Anak": ("KAMAR ANAK", ""),
}
LABEL_POS = {"Ruang Tengah / Hall": (4000, 3000), "Foyer": (4000, 1650), "Kamar Mandi Bawah": (7000, 850),
             "Pantry": (6050, 1000), "Dapur": (6200, 3500), "Kamar Tidur Bawah (Tamu/Kerja)": (1500, 400),
             "Ruang Keluarga & Ruang Makan (Open Plan)": (4200, 5300), "Sudut Kerja/Baca": (1950, 2250),
             "Master Bedroom": (6000, 2350), "Kamar Tidur Anak": (5800, 6500),
             "Kamar Mandi Atas": (1200, 6200), "Linen & Ruang Setrika": (1300, 6950)}


def room_labels(fl):
    for (f, nm, x0, y0, x1, y1, _) in P.ROOMS:
        if f != fl:
            continue
        s1, s2 = SHORT[nm]
        if not s1:
            continue
        cx, cy = LABEL_POS.get(nm, ((x0 + x1) / 2, (y0 + y1) / 2))
        area = (x1 - x0) * (y1 - y0) / 1e6
        h = 150 if (x1 - x0) < 2000 else 180
        ltext(s1, cx, cy, h, just="c")
        ltext(f"{area:.2f} m²".replace(".", ","), cx, cy - 260, 130, just="c")
