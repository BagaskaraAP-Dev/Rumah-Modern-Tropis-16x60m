# Copyright (C) 2026 Bagaskara Amukti Palapa
# SPDX-License-Identifier: MIT
"""Tahap 3: Zona 3, denah lantai 2 + balkon + void tangga (X 46000..62000, Y 34000..59500)."""
from denah_lib import *
import denah_lib as DL

n0 = count()
SX, SY = 46000.0, 34000.0
DL.O[0], DL.O[1] = SX + P.HX, SY + P.HY
W = P.SITE_W


def S(x, y):
    return SX + x, SY + y


# ---------- konteks: batas kavling & pagar (penanda posisi) ----------
for x in (0, W):
    dashed(line(*S(x, 0), *S(x, 23000), "G-BATAS-KAVLING"), "PHANTOM", 30)
rect(*S(0, 25), *S(W, 175), "A-PAGAR")
text("pagar depan 16 m (detail di denah lantai 1)", SX + W / 2, SY + 450, 140, "A-PAGAR", just="c")
text("batas kavling", SX + 150, SY + 22600, 140, "G-BATAS-KAVLING")
cx0, cy0, cx1, cy1 = P.CARPORT
dash(rect(*S(cx0, cy0), *S(cx1, cy1), "L-LANSKAP"), 10)
text("carport (terbuka, tanpa atap)", SX + cx0 + 200, SY + cy0 + 300, 140, "L-LANSKAP")

# ---------- atap (di atas bidang potong: putus-putus) ----------
o = P.ROOF_OVH
dash(lrect(-o, P.L2_Y0 - o, 8000 + o, 8000 + o, "A-ATAP"), 10)
ltext("garis tritisan atap 0,6 m", -o, 8000 + o + 120, 130, "A-ATAP")
ltext("talang datar belakang ke talang tegak ke SR-1 / SR-2", 1800, 8000 + o + 120, 130, "A-ATAP")
for x in (0, 8000):
    lcircle(x, 8000 + o - 150, 90, "P-AIR-HUJAN")

# ---------- balkon ----------
lline(0, -P.CANT, 8000, -P.CANT, "A-DINDING")
lline(0, -P.CANT, 0, P.L2_Y0 - 75, "A-DINDING")
lline(8000, -P.CANT, 8000, P.L2_Y0 - 75, "A-DINDING")
for d in (50, 100):
    lline(d, -P.CANT + d, 8000 - d, -P.CANT + d, "A-PAGAR")
    lline(d, -P.CANT + d, d, P.L2_Y0 - 75, "A-PAGAR")
    lline(8000 - d, -P.CANT + d, 8000 - d, P.L2_Y0 - 75, "A-PAGAR")
ltext("BALKON DEPAN", 4000, 650, 180, just="c")
ltext("lantai granit outdoor, railing besi hollow + kaca", 4000, 400, 120, just="c")
lrect(2700, -300, 3700, 100, F)
ltext("pot", 3200, -170, 110, just="c")
elev(X(6500), Y(-150), "+3,18")
dash(lrect(2700, -1200, 5300, -P.CANT, "A-ATAP"), 8)
ltext("kanopi kaca teras foyer (di bawah)", 5400, -1050, 120, "A-ATAP")

# ---------- lantai 2 ----------
walls_floor(2)
columns(2)
kusen(2)
stair(2)
for (x1, y1, x2, y2) in P.RAILINGS_L2:
    if y1 == y2:
        lline(x1 + 75, y1 - 25, x2, y2 - 25, "A-PAGAR"); lline(x1 + 75, y1 + 25, x2, y2 + 25, "A-PAGAR")
    else:
        lline(x1 - 25, y1, x2 - 25, y2 - 75, "A-PAGAR"); lline(x1 + 25, y1, x2 + 25, y2 - 75, "A-PAGAR")
leader(X(400), Y(3400), X(-1600), Y(2950), "VOID TANGGA")
ltext("jendela tinggi J3", -1350, 2550, 120, just="r")
ltext("+5,60 s.d. +6,20", -1350, 2350, 120, just="r")
# perabot
lrect(75, 1900, 675, 2900, F)
chair(900, 2400, 420)
lrect(1600, 2650, 2900, 2925, F)
ltext("rak buku", 2250, 2730, 100, just="c")
bed(5100, 2950, 6900, 4925, "y2")
wardrobe(4075, 3100, 4675, 4900)
lrect(4700, 4500, 5050, 4900, F); lrect(6950, 4500, 7300, 4900, F)
bed(6700, 5900, 7900, 7900, "y2")
lrect(4100, 7425, 5100, 7925, F)
chair(4600, 7100, 400)
wardrobe(5300, 5075, 6500, 5675)
shower(75, 5075, 875, 5875)
kloset(75, 6000, 700, 6400, "x1")
wastafel(1100, 5075, 1600, 5475)
lrect(1700, 5875, 2300, 6425, F)
lcircle(2000, 6150, 220, F)
wardrobe(200, 7325, 1900, 7925)
room_labels(2)
grid_dims(2)
elev(X(6900), Y(2100), "+3,20")
elev(X(1800), Y(5250), "+3,18")
elev(X(3300), Y(7600), "+3,20")

for xa, side in ((-2000, -1), (10500, 1)):
    pl([(X(xa - 300), Y(3700)), (X(xa + 300), Y(3700))], "G-TEKS")
    arrow(X(xa), Y(3700), X(xa), Y(4400), "G-TEKS", 180)
    circle(X(xa + side * 650), Y(3700), 300, "G-TEKS")
    text("A", X(xa + side * 650), Y(3700), 260, just="mc")

zone_title(SX, SY + 25400, "DENAH LANTAI 2 + BALKON & VOID TANGGA",
           "SKALA 1:100 · luas lantai 2 = 50,00 m² (efektif 44,00 m²) · lantai +3,20", w=16000)
zoom(SX - 2000, SY + 8000, SX + W + 2000, SY + 26200)
refresh()
print("tahap 3 selesai, objek baru:", count() - n0)
