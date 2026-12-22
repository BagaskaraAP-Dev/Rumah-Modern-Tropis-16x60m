# Copyright (C) 2026 Bagaskara Amukti Palapa
# SPDX-License-Identifier: MIT
"""Tahap 1: setup gaya, bingkai lembar, dan Zona 1 siteplan 16 x 60 m (koordinat tapak = model space)."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lib import *
import lib as _lib
import proyek as P

n0 = count()
setup()
for lt in ("DASHED", "HIDDEN", "CENTER", "DASHDOT", "PHANTOM"):
    try:
        R(lambda: doc.Linetypes.Item(lt))
    except pythoncom.com_error:
        R(lambda: doc.Linetypes.Load(lt, "acadiso.lin"))
    _lib._LT.add(lt)

# ---------- bingkai lembar ----------
rect(-2600, -3300, 63300, 62000, "G-KOP-FRAME")
rect(-2300, -3000, 63000, 61700, "G-KOP-FRAME")

W, D = P.SITE_W, P.SITE_D

# ---------- batas kavling, jalan, saluran ----------
b = rect(0, 0, W, D, "G-BATAS-KAVLING")
dashed(b, "PHANTOM", 40)
setp(b, "ConstantWidth", 40.0)
line(-1500, -700, W + 400, -700, "L-LANSKAP")
line(0, -120, W, -120, "P-AIR-HUJAN")
line(0, -520, W, -520, "P-AIR-HUJAN")
text("saluran depan 30/40 + plat beton", 300, -430, 150, "P-AIR-HUJAN")
text("JALAN LINGKUNGAN", W + 600, -450, 250)
text("as jalan = datum elevasi tapak", W + 600, -800, 160)

# ---------- zonasi ----------
for _, _, y0, y1 in P.ZONES[1:]:
    dashed(line(0, y0, W, y0, "G-ZONA"), "DASHED", 30)
for k, nm, y0, y1 in P.ZONES:
    line(W + 400, y0 + 150, W + 400, y1 - 150, "G-ZONA")
    line(W + 250, y0 + 150, W + 550, y0 + 150, "G-ZONA")
    line(W + 250, y1 - 150, W + 550, y1 - 150, "G-ZONA")
    ym = (y0 + y1) / 2
    text(f"ZONA {k}", W + 800, ym + 300, 400, "G-ZONA")
    text(nm.upper(), W + 800, ym - 100, 220, "G-ZONA")
    text(f"Y {y0 // 1000}–{y1 // 1000} m  ({(y1 - y0) // 1000} x 16 m = {(y1 - y0) * W // 1000000} m²)",
         W + 800, ym - 450, 170, "G-ZONA")

# ---------- pagar depan 16 m ----------
pil = []
for x in P.FENCE_PILLARS:
    x0 = 0 if x == 0 else (W - 200 if x == W else x - 100)
    rect(x0, 0, x0 + 200, 200, "A-PAGAR")
    pil.append((x0, x0 + 200))
    if x in P.LAMP_PILLARS:
        circle(x0 + 100, 100, 50, "E-LISTRIK")
openings = [P.GATE, P.PED]
for (a0, a1), (b0, b1) in zip(pil, pil[1:]):
    if any(abs(a1 - (o[0] + 100)) < 1 and abs(b0 - (o[1] - 100)) < 1 for o in openings):
        continue
    rect(a1, 25, b0, 175, "A-PAGAR")
for x in P.FENCE_JOINTS:
    line(x - 10, 25, x - 10, 175, "A-PAGAR")
g0, g1 = P.GATE
rect(g0 + 100, 70, g1 + 200, 130, "A-PAGAR")
dashed(rect(P.GATE_PARK[0], 230, P.GATE_PARK[1], 290, "A-PAGAR"), "HIDDEN", 8)
dashed(line(g0 + 100, 100, P.GATE_PARK[1], 100, "A-PAGAR"), "DASHED", 8)
text("SLIDING GATE 4,2 m", (g0 + g1) / 2, 450, 180, "A-PAGAR", just="c")
text("posisi parkir daun gerbang", (P.GATE_PARK[0] + P.GATE_PARK[1]) / 2, 420, 140, "A-PAGAR", just="c")
door(P.PED[0] + 100, 100, 800, 0, 90, "A-PAGAR")
text("PINTU PEDESTRIAN 1,0 m", P.PED[0] - 200, 1200, 150, "A-PAGAR", just="r")
rect(11600, 200, 12100, 500, "A-PAGAR")
text("PARCEL BOX + kWh PLN", 12200, 300, 140, "A-PAGAR")
for xa, xb in ((5450, 10300), (12250, 15750)):
    x = xa
    while x <= xb:
        circle(x, 650, 200, "L-POHON")
        x += 450
text("pagar hidup pucuk merah", 6000, 950, 150, "L-POHON")

# ---------- carport & taman depan ----------
cx0, cy0, cx1, cy1 = P.CARPORT
rect(cx0, cy0, cx1, cy1, "L-LANSKAP")
grid(cx0, cy0, cx1, cy1, 500, "L-LANSKAP")
rect(g0, 200, g1, cy0, "L-LANSKAP")
grid(g0, 200, g1, cy0, 500, "L-LANSKAP")
car(1950, 6000)
car(4550, 6000)
text("CARPORT 2 MOBIL 5,5 x 6,0 m", cx0 + 150, cy1 + 450, 200)
text("grass block 40x40 resapan", cx0 + 150, cy1 + 150, 150)
elev(1500, 2400, "-0,37 (thd lt.1)")
for (x, y) in P.TAMAN_DEPAN_POHON:
    tree(x, y, 900 if x > 14000 else 1100, "L-POHON")
text("TAMAN TROPIS DEPAN", 7600, 3900, 200, "L-LANSKAP")
text("ketapang kencana + tabebuya", 7600, 3600, 150, "L-LANSKAP")
for (x, y) in P.STEP_PED + P.STEP_CARPORT:
    rectc(x, y, 800, 400, "L-LANSKAP")
text("stepping stone andesit 80x40", 11500, 4000, 150, "L-LANSKAP")
tx0, ty0, tx1, ty1 = P.TERAS_FOYER
rect(tx0, ty0, tx1, ty1, "L-LANSKAP")
dash(rect(tx0 - 100, ty0 - 100, tx1 + 100, ty1, "A-ATAP"), 10)
text("TERAS FOYER", tx0 + 150, ty0 + 250, 150)

# ---------- rumah (atap, dak balkon, tapak lantai 1) ----------
hx, hy = P.HX, P.HY
hid = rect(hx, hy, hx + P.HW, hy + P.HD, "A-DINDING")
dashed(hid, "HIDDEN", 12)
o = P.ROOF_OVH
rect(hx - o, hy + P.L2_Y0 - o, hx + P.HW + o, hy + P.HD + o, "A-ATAP")
rect(hx, hy - P.CANT, hx + P.HW, hy + P.L2_Y0, "A-ATAP")
for k in range(1, 6):
    y = hy + P.L2_Y0 - o + k * 1200
    line(hx - o, y, hx + P.HW + o, y, "A-ARSIR")
arrow(hx + 6800, hy + 3500, hx + 6800, hy + 7600, "A-ATAP", 250)
text("ATAP SKILLION 10°", hx + 400, hy + 5900, 250, "A-ATAP")
text("turun ke belakang, talang → SR-1 / SR-2", hx + 400, hy + 5500, 160, "A-ATAP")
text("RUMAH 2 LANTAI · LB 114 m²", hx + 400, hy + 4300, 260)
text("±0,00 lt.1 = +0,45 dari as jalan", hx + 400, hy + 3900, 170)
text("DAK BALKON +3,20", hx + 300, hy + 400, 170, "A-ATAP")
for x in (hx, hx + P.HW):
    circle(x, hy + P.HD, 90, "P-AIR-HUJAN")

# ---------- zona C ----------
x0_, y0_, x1_, y1_ = P.TERAS_BELAKANG
rect(x0_, y0_, x1_, y1_, "L-LANSKAP")
text("TERAS DUDUK BELAKANG", x0_ + 2200, y0_ + 1500, 180)
x0_, y0_, x1_, y1_ = P.AREA_JEMUR
rect(x0_, y0_, x1_, y1_, "L-LANSKAP")
pl([(x0_, y0_), (x0_, y1_), (x1_, y1_)], "A-PAGAR")
pl([(x0_ + 120, y0_), (x0_ + 120, y1_ - 120), (x1_, y1_ - 120)], "A-PAGAR")
text("AREA CUCI", x0_ + 400, y0_ + 2300, 160)
text("& JEMUR", x0_ + 400, y0_ + 2000, 160)
text("roster 1,8 m", x0_ + 400, y0_ + 1600, 130)
x0_, y0_, x1_, y1_ = P.ZONA_TUMBUH
dash(rect(x0_, y0_, x1_, y1_, "G-ZONA"), 15)
text("CADANGAN RUMAH TUMBUH TAHAP 2", x0_ + 500, y0_ + 3400, 200, "G-ZONA")
text("8 x 6 m, sementara rumput backyard", x0_ + 500, y0_ + 3000, 160, "G-ZONA")

# ---------- utilitas ----------
x0_, y0_, x1_, y1_ = P.MENARA_TANDON
rect(x0_, y0_, x1_, y1_, "P-PLUMBING")
line(x0_, y0_, x1_, y1_, "P-PLUMBING"); line(x0_, y1_, x1_, y0_, "P-PLUMBING")
text("MENARA TANDON", 300, y1_ + 650, 150, "P-PLUMBING")
text("1.000 L, dasar +7,50", 300, y1_ + 350, 140, "P-PLUMBING")
bx, by = P.SUMUR_BOR
circle(bx, by, 250, "P-PLUMBING")
line(bx - 250, by, bx + 250, by, "P-PLUMBING"); line(bx, by - 250, bx, by + 250, "P-PLUMBING")
text("SUMUR BOR 30 m", bx - 1700, by - 700, 150, "P-PLUMBING")
text("+ pompa 250 W", bx - 1700, by - 950, 140, "P-PLUMBING")
for i, (x, y) in enumerate(P.SUMUR_RESAPAN):
    circle(x, y, 500, "P-AIR-HUJAN"); circle(x, y, 650, "P-AIR-HUJAN")
    text(f"SR-{i + 1}", x, y, 200, "P-AIR-HUJAN", just="mc")
    text("Ø1,0 m dalam 2,5 m", x, y - 950, 140, "P-AIR-HUJAN", just="c")
sx, sy = P.SEPTIC
rectc(sx, sy, 1200, 1800, "P-PLUMBING")
circle(sx, sy + 400, 250, "P-PLUMBING")
text("BIO-", sx, sy - 250, 150, "P-PLUMBING", just="c")
text("SEPTIC", sx, sy - 500, 150, "P-PLUMBING", just="c")
text("1.200 L", sx, sy - 750, 130, "P-PLUMBING", just="c")
x0_, y0_, x1_, y1_ = P.BIDANG_RESAPAN
rect(x0_, y0_, x1_, y1_, "P-PLUMBING")
hatch(x0_, y0_, x1_, y1_, 250, "P-PLUMBING", 45)
text("bidang resapan", x0_ - 100, y0_ - 300, 130, "P-PLUMBING", just="r")
gx, gy = P.GREASE_TRAP
rectc(gx, gy, 400, 400, "P-PLUMBING")
text("GT", gx + 300, gy - 60, 140, "P-PLUMBING")
for nm, x, y in P.BAK_KONTROL:
    rectc(x, y, 400, 400, "P-PLUMBING")
    text(nm, x + 280, y + 60, 130, "P-PLUMBING")
for path in P.PIPA_LIMBAH:
    pl(path, "P-PLUMBING")
for path in P.PIPA_BEKAS:
    dashed(pl(path, "P-PLUMBING"), "DASHED", 8)
for path in P.PIPA_HUJAN:
    dashed(pl(path, "P-AIR-HUJAN"), "DASHED", 8)
for path in P.PIPA_BERSIH:
    dashed(pl(path, "P-PLUMBING"), "DASHDOT", 8)
for (x, y) in P.BIOPORI:
    circle(x, y, 100, "P-AIR-HUJAN")
for (x, y) in P.LAMPU_TAMAN:
    circle(x, y, 120, "E-LISTRIK")
    line(x - 120, y, x + 120, y, "E-LISTRIK"); line(x, y - 120, x, y + 120, "E-LISTRIK")

# ---------- zona D: kebun buah + bioswale ----------
for k, y in enumerate(P.ORCHARD_Y):
    for x in P.ORCHARD_X:
        tree(x, y, 1200, "L-POHON", spokes=8)
    text(P.POHON_BUAH[k], P.ORCHARD_X[0] + 1300, y + 1350, 160, "L-POHON")
x0_, y0_, x1_, y1_ = P.BIOSWALE
rect(x0_, y0_, x1_, y1_, "L-LANSKAP")
waves(x0_, y0_, x1_, y1_, "L-LANSKAP", dx=500, dy=700, r=90)
text("BIOSWALE 1,5 x 27 m (koral + akar wangi)", x0_ + 750, 36000, 200, "L-LANSKAP", rot=90, just="c")
for y in (40500, 48500, 55500):
    arrow(8000, y, 8000, y + 1600, "P-AIR-HUJAN", 220)
text("MINI URBAN ORCHARD · 28 pohon, grid 4 x 4 m", 300, 32500, 220, "L-POHON")

# ---------- drainase & elevasi ----------
for x, ya, yb in ((1000, 12000, 15500), (15000, 12000, 15500), (4500, 33000, 36000), (11500, 33000, 36000)):
    arrow(x, ya, x, yb, "P-AIR-HUJAN", 220)
    text("i = 1,2%", x + 120, (ya + yb) / 2, 150, "P-AIR-HUJAN", rot=90, just="c")
for x, y, lab in ((13300, 2600, "+0,15 muka tanah depan"), (1500, 10300, "+0,03"),
                  (12600, 21000, "-0,09"), (4400, 31300, "-0,23"), (4400, 59300, "-0,57 (titik terendah)")):
    elev(x, y, lab)

# ---------- titik sondir ----------
for lab, (x, y) in (("S-1", (8000, 10500)), ("S-2", (8000, 20500))):
    circle(x, y, 220, "S-TANAH")
    pl([(x, y + 220), (x - 190, y - 110), (x + 190, y - 110)], "S-TANAH", True)
    text(lab + " sondir", x + 300, y + 200, 150, "S-TANAH")

# ---------- dimensi ----------
chain_v([0, 10000, 20000, 32000, 60000], 0, -900)
dimv(0, 60000, 0, -1800)
chain_h([0, 1050, 5250, 10500, 11500, 16000], 0, -1300)
dimh(0, 16000, 0, -2200)
chain_h([0, 4000, 12000, 16000], 29000, 30500)

# ---------- utara, legenda, judul ----------
north(20500, 57600)
text("muka kavling menghadap selatan (jalan)", 18200, 56200, 150)
ly = 55200
text("LEGENDA SITEPLAN", 16800, ly, 260)
items = [("solid", "P-PLUMBING", "Pipa air limbah PVC Ø4\" → bio-septic"),
         ("DASHED", "P-PLUMBING", "Pipa air bekas PVC Ø3\" → saluran depan"),
         ("DASHED", "P-AIR-HUJAN", "Pipa air hujan Ø4\" → sumur resapan"),
         ("DASHDOT", "P-PLUMBING", "Pipa air bersih sumur bor → tandon → rumah"),
         ("box", "P-PLUMBING", "Bak kontrol 40x40 / grease trap"),
         ("circle", "P-AIR-HUJAN", "Sumur resapan / lubang biopori"),
         ("lamp", "E-LISTRIK", "Lampu taman & lampu pilar pagar"),
         ("arrow", "P-AIR-HUJAN", "Arah aliran drainase tapak"),
         ("sondir", "S-TANAH", "Titik uji sondir S-1, S-2")]
for i, (kind, L, lab) in enumerate(items):
    y = ly - 600 - i * 520
    if kind == "solid":
        line(16800, y + 60, 17900, y + 60, L)
    elif kind in ("DASHED", "DASHDOT"):
        dashed(line(16800, y + 60, 17900, y + 60, L), kind, 8)
    elif kind == "box":
        rectc(17350, y + 60, 300, 300, L)
    elif kind == "circle":
        circle(17350, y + 60, 180, L)
    elif kind == "lamp":
        circle(17350, y + 60, 120, L)
        line(17230, y + 60, 17470, y + 60, L); line(17350, y - 60, 17350, y + 180, L)
    elif kind == "arrow":
        arrow(16800, y + 60, 17900, y + 60, L, 180)
    else:
        circle(17350, y + 60, 160, L)
    text(lab, 18100, y, 150)
zone_title(0, 61000, "SITEPLAN & MASTERPLAN ZONASI KAVLING 16 x 60 m",
           "SKALA 1:100 · luas lahan 960 m² · RTH 81,5% · zero runoff", w=16000, h=420)
zoom(-2600, -3300, 24000, 62000)
refresh()
print("tahap 1 selesai, objek baru:", count() - n0)
