# Copyright (C) 2026 Bagaskara Amukti Palapa
# SPDX-License-Identifier: MIT
"""Tahap 2: Zona 2, denah lantai 1 + pagar depan 16 m + carport (X 24000..40000, Y 34000..59500)."""
from denah_lib import *
import denah_lib as DL

n0 = count()
SX, SY = 24000.0, 34000.0
DL.O[0], DL.O[1] = SX + P.HX, SY + P.HY
W = P.SITE_W


def S(x, y):
    return SX + x, SY + y


def srect(x1, y1, x2, y2, L):
    return rect(SX + x1, SY + y1, SX + x2, SY + y2, L)


def stext(s, x, y, h, L="G-TEKS", just="l", rot=0.0):
    return text(s, SX + x, SY + y, h, L, rot=rot, just=just)


# ---------- konteks tapak ----------
for x in (0, W):
    dashed(line(*S(x, 0), *S(x, 23000), "G-BATAS-KAVLING"), "PHANTOM", 30)
line(*S(-600, -700), *S(W + 600, -700), "L-LANSKAP")
line(*S(0, -120), *S(W, -120), "P-AIR-HUJAN")
line(*S(0, -520), *S(W, -520), "P-AIR-HUJAN")
stext("saluran depan 30/40", 8000, -470, 110, "P-AIR-HUJAN", just="c")
stext("JALAN LINGKUNGAN", W / 2, -1050, 200, just="c")
stext("batas kavling", 150, 22600, 140, "G-BATAS-KAVLING")

# ---------- pagar 16 m ----------
pil = []
for x in P.FENCE_PILLARS:
    x0 = 0 if x == 0 else (W - 200 if x == W else x - 100)
    srect(x0, 0, x0 + 200, 200, "A-PAGAR")
    srect(x0 + 20, 20, x0 + 180, 180, "A-PAGAR")
    pil.append((x0, x0 + 200))
    if x in P.LAMP_PILLARS:
        circle(*S(x0 + 100, 100), 50, "E-LISTRIK")
for (a0, a1), (b0, b1) in zip(pil, pil[1:]):
    if any(abs(a1 - (o[0] + 100)) < 1 and abs(b0 - (o[1] - 100)) < 1 for o in (P.GATE, P.PED)):
        continue
    srect(a1, 25, b0, 175, "A-PAGAR")
for x in P.FENCE_JOINTS:
    line(*S(x - 10, 25), *S(x - 10, 175), "A-PAGAR")
    line(*S(x + 10, 25), *S(x + 10, 175), "A-PAGAR")
    stext("DL", x, 330, 120, "A-PAGAR", just="c")
g0, g1 = P.GATE
srect(g0 + 100, 70, g1 + 200, 130, "A-PAGAR")
dashed(srect(P.GATE_PARK[0], 230, P.GATE_PARK[1], 290, "A-PAGAR"), "HIDDEN", 6)
dashed(line(*S(g0 + 100, 100), *S(P.GATE_PARK[1], 100), "A-PAGAR"), "DASHED", 6)
stext("SLIDING GATE 4,2 m (rel + roda, siap motor)", (g0 + g1) / 2, -330, 140, "A-PAGAR", just="c")
stext("daun gerbang parkir di balik dinding", (P.GATE_PARK[0] + P.GATE_PARK[1]) / 2, 950, 130, "A-PAGAR", just="c")
door(*S(P.PED[0] + 100, 100), 800, 0, 90, "A-PAGAR")
stext("PINTU PEDESTRIAN 1,0 m", P.PED[0] + 500, -330, 140, "A-PAGAR", just="c")
srect(11600, 200, 12100, 500, "A-PAGAR")
stext("parcel box", 12200, 280, 120, "A-PAGAR")
stext("DL = dilatasi 20 mm", 13300, -330, 130, "A-PAGAR")
for xa, xb in ((5450, 10300), (12250, 15750)):
    x = xa
    while x <= xb:
        circle(*S(x, 650), 200, "L-POHON")
        x += 450

# ---------- carport, taman, teras ----------
cx0, cy0, cx1, cy1 = P.CARPORT
srect(cx0, cy0, cx1, cy1, "L-LANSKAP")
srect(g0, 200, g1, cy0, "L-LANSKAP")
for gx_ in range(1000, 6000, 500):
    line(*S(gx_, cy0), *S(gx_, cy1), "A-ARSIR")
for gy_ in range(3500, 9000, 500):
    line(*S(cx0, gy_), *S(cx1, gy_), "A-ARSIR")
car(SX + 1950, SY + 6000)
car(SX + 4550, SY + 6000)
stext("CARPORT 2 MOBIL", (g0 + g1) / 2, 1950, 200, just="c")
stext("5,5 x 6,0 m, grass block 40x40", (g0 + g1) / 2, 1600, 140, just="c")
elev(*S(5300, 2400), "-0,37")
for (x, y) in P.TAMAN_DEPAN_POHON:
    tree(*S(x, y), 900 if x > 14000 else 1100, "L-POHON")
stext("TAMAN TROPIS DEPAN", 7300, 4100, 180, "L-LANSKAP")
for (x, y) in P.STEP_PED + P.STEP_CARPORT:
    rectc(*S(x, y), 800, 400, "L-LANSKAP")
tx0, ty0, tx1, ty1 = P.TERAS_FOYER
srect(tx0, ty0, tx1, ty1, "L-LANSKAP")
dash(srect(tx0 - 100, ty0 - 100, tx1 + 100, ty1, "A-ATAP"), 8)
stext("kanopi kaca", tx0 + 120, ty0 - 330, 130, "A-ATAP")
x0_, y0_, x1_, y1_ = P.TERAS_BELAKANG
srect(x0_, y0_, x1_, y1_, "L-LANSKAP")
stext("TERAS DUDUK BELAKANG", (x0_ + x1_) / 2 + 1400, y0_ + 1700, 170, just="c")
stext("granit tekstur outdoor", (x0_ + x1_) / 2 + 1400, y0_ + 1450, 130, just="c")

# ---------- rumah lantai 1 ----------
walls_floor(1)
columns(1)
kusen(1)
stair(1)
# perabot
bed(300, 925, 1900, 2925, "y2")
lrect(1950, 2500, 2350, 2900, F)
wardrobe(2400, 1950, 2925, 2925)
lrect(4625, 1050, 4925, 1925, F)
ltext("rak sepatu", 4560, 1150, 110, rot=90)
counter(7325, 2675, 7925, 4925)
counter(6500, 2075, 7925, 2675)
lrect(7425, 3200, 7825, 3800, F)
lcircle(7625, 4200, 120, F); lcircle(7625, 4600, 120, F)
counter(5600, 3900, 7000, 4600)
ltext("island", 6300, 4180, 120, just="c")
lrect(5075, 2075, 5775, 2775, F)
ltext("kulkas", 5425, 2370, 110, just="c")
counter(5075, 600, 5675, 1925)
lrect(6050, 1550, 6400, 1900, F)
wastafel(6600, 75, 7100, 475)
kloset(7300, 150, 7925, 550, "x2")
shower(7325, 1325, 7925, 1925)
lrect(100, 5500, 550, 7500, F)
ltext("kabinet TV", 330, 6500, 110, just="mc", rot=90)
lrect(2500, 5650, 3400, 7400, F)
lline(3150, 5850, 3150, 7200, F)
lrect(2500, 5650, 3400, 5850, F); lrect(2500, 7200, 3400, 7400, F)
lrect(1300, 6100, 1900, 6700, F)
lrect(5400, 6050, 7200, 6950, F)
for cx in (5700, 6300, 6900):
    chair(cx, 5725); chair(cx, 7275)
chair(1200, 9200, 600); chair(2300, 9200, 600)
lcircle(1750, 9950, 350, F)
room_labels(1)
grid_dims(1)
for x, y, lab in ((1000, 7750, "±0,00"), (6600, 9900, "-0,05"), (4950, -900, "-0,03")):
    elev(X(x), Y(y), lab)

# ---------- garis potongan A-A (y lokal 3700) ----------
for xa, side in ((-2000, -1), (10500, 1)):
    pl([(X(xa - 300), Y(3700)), (X(xa + 300), Y(3700))], "G-TEKS")
    arrow(X(xa), Y(3700), X(xa), Y(4400), "G-TEKS", 180)
    circle(X(xa + side * 650), Y(3700), 300, "G-TEKS")
    text("A", X(xa + side * 650), Y(3700), 260, just="mc")

zone_title(SX, SY + 25400, "DENAH LANTAI 1 + PAGAR DEPAN 16 m & CARPORT",
           "SKALA 1:100 · luas lantai 1 = 64,00 m² · ±0,00 = +0,45 dari as jalan", w=16000)
zoom(SX - 2000, SY - 2500, SX + W + 2000, SY + 26200)
refresh()
print("tahap 2 selesai, objek baru:", count() - n0)
