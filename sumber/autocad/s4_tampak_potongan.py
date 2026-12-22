# Copyright (C) 2026 Bagaskara Amukti Palapa
# SPDX-License-Identifier: MIT
"""Tahap 4: Zona 4 (X 24000..62000, Y 18000..31000): tampak pagar 16 m, tampak depan rumah, potongan A-A."""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lib import *
import lib as _lib
import proyek as P

n0 = count()


def fill(x1, y1, x2, y2, L="A-ARSIR", pattern="SOLID", scale=1.0, ang=0.0, outline=None):
    """Arsir AutoCAD asli di dalam persegi; batas ikut digambar di layer outline."""
    b = rect(x1, y1, x2, y2, outline or L)
    try:
        h = R(lambda: ms.AddHatch(0, pattern, True))
        h = setp(h, "Layer", L)
        if pattern != "SOLID":
            setp(h, "PatternScale", float(scale))
            setp(h, "PatternAngle", math.radians(ang))
        R(lambda: h.AppendOuterLoop(_lib._var_objs([b])))
        R(lambda: h.Evaluate())
    except Exception:
        hatch(x1, y1, x2, y2, 60, L)
    return b


def fill_poly(pts, L="A-ARSIR", pattern="SOLID", scale=1.0, outline=None):
    b = pl(pts, outline or L, True)
    try:
        h = R(lambda: ms.AddHatch(0, pattern, True))
        h = setp(h, "Layer", L)
        if pattern != "SOLID":
            setp(h, "PatternScale", float(scale))
        R(lambda: h.AppendOuterLoop(_lib._var_objs([b])))
        R(lambda: h.Evaluate())
    except Exception:
        pass
    return b


# =====================================================================
# A. TAMPAK DEPAN PAGAR 16 m  (X = 24000 + x, Y = 21000 + tinggi dari tanah)
# =====================================================================
FX = lambda x: 24000 + x
FY = lambda h: 21000 + h
pl([(FX(-500), FY(0)), (FX(16200), FY(0))], "A-TAMPAK")
hatch(FX(-500), FY(-300), FX(16200), FY(0), 250, "S-TANAH", 45)
WALL_TOP, KISI_TOP, PIL_TOP = 1080, 1800, 2000
for x in P.FENCE_PILLARS:
    x0 = 0 if x == 0 else (16000 - 200 if x == 16000 else x - 100)
    rect(FX(x0), FY(0), FX(x0 + 200), FY(PIL_TOP), "A-PAGAR")
    rect(FX(x0 - 30), FY(PIL_TOP), FX(x0 + 230), FY(PIL_TOP + 60), "A-PAGAR")
    if x in P.LAMP_PILLARS:
        rect(FX(x0 + 40), FY(PIL_TOP + 60), FX(x0 + 160), FY(PIL_TOP + 200), "E-LISTRIK")
        for a in (-40, 0, 40):
            line(FX(x0 + 100 + a * 0.3), FY(PIL_TOP + 230), FX(x0 + 100 + a * 2.5), FY(PIL_TOP + 420), "E-LISTRIK")
segs = [(200, 950), (5350, 7800), (8000, 10400), (11600, 13650), (13850, 15800)]
for a, b in segs:
    rect(FX(a), FY(0), FX(b), FY(WALL_TOP), "A-PAGAR")
    for hh in (300, 600, 900):
        line(FX(a), FY(hh), FX(b), FY(hh), "A-ARSIR")
    rect(FX(a), FY(WALL_TOP), FX(b), FY(WALL_TOP + 50), "A-PAGAR")
    line(FX(a), FY(KISI_TOP), FX(b), FY(KISI_TOP), "A-PAGAR")
    line(FX(a), FY(KISI_TOP - 40), FX(b), FY(KISI_TOP - 40), "A-PAGAR")
    x = a + 90
    while x < b - 60:
        rect(FX(x), FY(WALL_TOP + 50), FX(x + 40), FY(KISI_TOP - 40), "A-PAGAR")
        x += 130
g0, g1 = P.GATE[0] + 100, P.GATE[1] - 100
rect(FX(g0), FY(80), FX(g1), FY(KISI_TOP), "A-PAGAR")
rect(FX(g0 + 60), FY(140), FX(g1 - 60), FY(KISI_TOP - 60), "A-PAGAR")
line(FX(g0), FY(900), FX(g1), FY(900), "A-PAGAR")
x = g0 + 160
while x < g1 - 100:
    line(FX(x), FY(140), FX(x), FY(KISI_TOP - 60), "A-PAGAR")
    x += 130
for wx in (g0 + 400, g1 - 400):
    circle(FX(wx), FY(60), 55, "A-PAGAR")
line(FX(P.GATE[0]), FY(5), FX(P.GATE_PARK[1]), FY(5), "A-PAGAR")
p0, p1 = P.PED[0] + 100, P.PED[1] - 100
rect(FX(p0 + 20), FY(50), FX(p1 - 20), FY(KISI_TOP), "A-PAGAR")
x = p0 + 120
while x < p1 - 80:
    line(FX(x), FY(110), FX(x), FY(KISI_TOP - 60), "A-PAGAR")
    x += 130
rect(FX(p1 - 160), FY(950), FX(p1 - 120), FY(1150), "A-PAGAR")
rect(FX(11700), FY(700), FX(12200), FY(1050), "A-PAGAR")
line(FX(11760), FY(980), FX(12140), FY(980), "A-PAGAR")
rect(FX(12350), FY(450), FX(12750), FY(950), "E-LISTRIK")
text("kWh", FX(12550), FY(650), 130, "E-LISTRIK", just="c")
rect(FX(11440), FY(PIL_TOP + 220), FX(11600), FY(PIL_TOP + 320), "E-DATA-CCTV")
line(FX(11500), FY(PIL_TOP + 60), FX(11500), FY(PIL_TOP + 220), "E-DATA-CCTV")
text("No. 16", FX(11500), FY(1450), 110, "A-PAGAR", just="c", rot=90)
# label
leader(FX(3200), FY(1200), FX(2600), FY(2700), "sliding gate 4,2 m, hollow galvanis 40x60 hitam doff")
leader(FX(6500), FY(450), FX(6100), FY(-900), "dinding bata plester tali air, cat abu gelap")
leader(FX(9200), FY(1450), FX(9900), FY(3200), "kisi hollow 20x40 jarak 130 mm")
leader(FX(11000), FY(1300), FX(10300), FY(-1300), "pintu pedestrian 1,0 m")
leader(FX(11950), FY(880), FX(13200), FY(-900), "parcel box built-in")
leader(FX(11520), FY(PIL_TOP + 280), FX(12300), FY(2700), "CAM-1 + lampu pilar 10 W")
for x in P.FENCE_JOINTS:
    text("dilatasi", FX(x), FY(-650), 120, "A-PAGAR", just="c")
chain_h([FX(v) for v in P.FENCE_PILLARS], FY(0), FY(-1750))
dimh(FX(0), FX(16000), FY(0), FY(-2350))
chain_v([FY(0), FY(WALL_TOP), FY(KISI_TOP), FY(PIL_TOP)], FX(0), FX(-700))
zone_title(FX(0), 30500, "TAMPAK DEPAN PAGAR 16 m", "SKALA 1:100 · dilihat dari jalan", w=16000)
mtext("SPESIFIKASI PAGAR DEPAN\\P"
      "1. Pilar beton 20/20 di atas footplat 60x60x20 cm; jarak pilar maks. 4,2 m.\\P"
      "2. Dinding bawah bata plester tali air setinggi 1,08 m, cat eksterior abu gelap.\\P"
      "3. Kisi besi hollow galvanis 20x40 hitam doff di atas dinding sampai +1,80 m.\\P"
      "4. Sliding gate 4,2 m dengan rel dan roda; pipa kabel cadangan untuk motor gerbang.\\P"
      "5. Pintu pedestrian 1,0 m; parcel box dan kWh meter menempel di pilar kanan.\\P"
      "6. Lampu indirect 10 W di 6 pilar memakai photocell + timer; CAM-1 di pilar pedestrian.\\P"
      "7. Dilatasi (control joint) 20 mm di pilar X 7,90 m dan X 13,75 m.",
      FX(0), 28800, 15500, 200)

# =====================================================================
# B. TAMPAK DEPAN RUMAH  (X = 42100 + x lokal, Y = 21400 + elevasi*1000)
# =====================================================================
HX = lambda x: 42100 + x
HZ = lambda e: 21400 + e * 1000
o = P.ROOF_OVH
pl([(HX(-1300), HZ(-0.40)), (HX(9300), HZ(-0.40))], "A-TAMPAK")
hatch(HX(-1300), HZ(-0.70), HX(9300), HZ(-0.40), 250, "S-TANAH", 45)
rect(HX(0), HZ(-0.40), HX(8000), HZ(0.0), "A-TAMPAK")
stone(HX(0), HZ(-0.40), HX(2700), HZ(0.0), "A-ARSIR", seed=3, hmin=90, hmax=150, wmin=200, wmax=450)
stone(HX(5300), HZ(-0.40), HX(8000), HZ(0.0), "A-ARSIR", seed=4, hmin=90, hmax=150, wmin=200, wmax=450)
rect(HX(2700), HZ(-0.40), HX(5300), HZ(-0.03), "A-TAMPAK")
line(HX(2700), HZ(-0.22), HX(5300), HZ(-0.22), "A-TAMPAK")
line(HX(0), HZ(0), HX(0), HZ(3.05), "A-TAMPAK")
line(HX(8000), HZ(0), HX(8000), HZ(3.05), "A-TAMPAK")
stone(HX(2380), HZ(0.0), HX(3380), HZ(3.05), "A-ARSIR", seed=11)
rect(HX(2380), HZ(0.0), HX(3380), HZ(3.05), "A-TAMPAK")


def elev_window(x1, x2, z1, z2, mull=True):
    rect(HX(x1), HZ(z1), HX(x2), HZ(z2), "A-KUSEN")
    rect(HX(x1 + 50), HZ(z1 + 0.05), HX(x2 - 50), HZ(z2 - 0.05), "A-KUSEN")
    if mull:
        xm = (x1 + x2) / 2
        line(HX(xm), HZ(z1 + 0.05), HX(xm), HZ(z2 - 0.05), "A-KUSEN")
    w = x2 - x1
    line(HX(x1 + w * 0.15), HZ(z2 - 0.25), HX(x1 + w * 0.30), HZ(z2 - 0.10), "A-KUSEN")
    line(HX(x1 + w * 0.15), HZ(z2 - 0.40), HX(x1 + w * 0.40), HZ(z2 - 0.15), "A-KUSEN")


for (f, k, ax, c, a, b) in P.OPENINGS:
    if ax != "y" or c not in (0, P.L2_Y0):
        continue
    w, h, sill = P.KUSEN[k][:3]
    base = 0.0 if f == 1 else P.EL_L2
    z1, z2 = base + sill / 1000, base + (sill + h) / 1000
    if k == "P1":
        rect(HX(a), HZ(0), HX(b), HZ(2.4), "A-KUSEN")
        rect(HX(a + 60), HZ(0), HX(b - 60), HZ(2.34), "A-KUSEN")
        boards(HX(a + 60), HZ(0), HX(b - 60), HZ(2.34), 110, "A-ARSIR", vertical=True)
        rect(HX(b - 180), HZ(0.95), HX(b - 140), HZ(1.25), "A-KUSEN")
    else:
        elev_window(a, b, z1, z2, mull=(w >= 1500))
# kanopi kaca + tie rod
rect(HX(2700), HZ(2.60), HX(5300), HZ(2.68), "A-ATAP")
for xr in (2900, 5100):
    line(HX(xr), HZ(2.68), HX(xr), HZ(3.0), "A-ATAP")
rect(HX(2750), HZ(2.2), HX(2850), HZ(2.35), "E-LISTRIK")
# pelat balkon + railing
rect(HX(0), HZ(3.05), HX(8000), HZ(3.35), "A-TAMPAK")
line(HX(0), HZ(3.10), HX(8000), HZ(3.10), "A-TAMPAK")
rect(HX(0), HZ(4.40), HX(8000), HZ(4.45), "A-PAGAR")
line(HX(0), HZ(3.45), HX(8000), HZ(3.45), "A-PAGAR")
for xp in range(0, 8001, 1000):
    xa = min(max(xp - 20, 0), 7960)
    rect(HX(xa), HZ(3.35), HX(xa + 40), HZ(4.40), "A-PAGAR")
    if xp < 8000:
        line(HX(xp + 250), HZ(3.75), HX(xp + 450), HZ(4.05), "A-PAGAR")
# dinding lantai 2 (mundur 1,75 m) + bukaan
rect(HX(0), HZ(3.35), HX(8000), HZ(7.31), "A-TAMPAK")
boards(HX(2550), HZ(3.45), HX(4950), HZ(7.25), 150, "A-ARSIR", vertical=True)
rect(HX(2550), HZ(3.45), HX(4950), HZ(7.25), "A-TAMPAK")
# lisplang atap skillion (sisi tinggi di depan)
rect(HX(-o), HZ(7.31), HX(8000 + o), HZ(7.61), "A-ATAP")
line(HX(-o), HZ(7.36), HX(8000 + o), HZ(7.36), "A-ATAP")
line(HX(4000), HZ(7.61), HX(4000), HZ(8.40), "E-LISTRIK")
pl([(HX(3960), HZ(8.40)), (HX(4000), HZ(8.55)), (HX(4040), HZ(8.40))], "E-LISTRIK", True)
for x, z, lab in ((-o, 7.61, "+7,61 puncak lisplang"), (-o, 7.31, "+7,31 ring balk depan"),
                  (0, 3.20, "+3,20 lantai 2"), (0, 0.0, "±0,00 lantai 1"), (0, -0.40, "-0,40 muka tanah")):
    elev_flag(HX(x) - 150, HZ(z), lab, side=-1)
leader(HX(1500), HZ(7.5), HX(1200), HZ(8.7), "lisplang GRC motif kayu")
leader(HX(4050), HZ(8.3), HX(5300), HZ(8.75), "penangkal petir (splitzen)")
leader(HX(4500), HZ(6.5), HX(6000), HZ(8.2), "panel kayu WPC")
leader(HX(1000), HZ(4.2), HX(-200), HZ(5.0), "railing hollow + kaca")
leader(HX(2900), HZ(1.7), HX(-200), HZ(1.2), "batu alam")
leader(HX(4800), HZ(2.64), HX(6200), HZ(2.95), "kanopi kaca")
leader(HX(500), HZ(2.6), HX(-200), HZ(2.7), "cat putih tulang")
for lab, gx in P.GRID_X:
    e = line(HX(gx), HZ(-0.6), HX(gx), HZ(-1.3), "A-GRID")
    bubble(HX(gx), HZ(-1.65), lab, r=300)
chain_h([HX(g) for _, g in P.GRID_X], HZ(-0.40), HZ(-0.95))
zone_title(HX(-o), 30500, "TAMPAK DEPAN RUMAH", "SKALA 1:100 · tanpa pagar · atap skillion 10%%d", w=9200)

# =====================================================================
# C. POTONGAN A-A (y lokal 3.700, melihat ke belakang)  X = 53000 + x, Y = 21400 + e*1000
# =====================================================================
CX = lambda x: 53000 + x
CZ = lambda e: 21400 + e * 1000
GR = -0.40
pl([(CX(-1000), CZ(GR)), (CX(9000), CZ(GR))], "A-TAMPAK")
for a, b in ((-1000, -300), (300, 2700), (3300, 4700), (5300, 7700), (8300, 9000)):
    hatch(CX(a), CZ(-1.0), CX(b), CZ(GR), 220, "S-TANAH", 45)
# lantai kerja, pasir, rabat, lantai
fill(CX(75), CZ(-0.10), CX(7925), CZ(0.0), "A-ARSIR", "ANSI31", 18, 0, outline="A-DINDING")
line(CX(75), CZ(-0.17), CX(7925), CZ(-0.17), "S-PONDASI")
line(CX(75), CZ(-0.27), CX(7925), CZ(-0.27), "S-PONDASI")
for xw in (0, 3000, 5000, 8000):
    fill(CX(xw - 100), CZ(-0.40), CX(xw + 100), CZ(-0.10), "S-STRUKTUR", "ANSI31", 12, 0, outline="S-STRUKTUR")
    pl([(CX(xw - 150), CZ(-0.40)), (CX(xw + 150), CZ(-0.40)), (CX(xw + 300), CZ(-1.0)), (CX(xw - 300), CZ(-1.0))],
       "S-PONDASI", True)
    for k in range(3):
        line(CX(xw - 120 - k * 50), CZ(-0.55 - k * 0.15), CX(xw + 120 + k * 50), CZ(-0.50 - k * 0.15), "S-PONDASI")
    rect(CX(xw - 350), CZ(-1.15), CX(xw + 350), CZ(-1.0), "S-PONDASI")
    hidden_lt(rect(CX(xw - 500), CZ(-1.90), CX(xw + 500), CZ(-1.65), "S-PONDASI"), 6)
    hidden_lt(rect(CX(xw - 125), CZ(-1.65), CX(xw + 125), CZ(-0.40), "S-PONDASI"), 6)
text("FP1 100x100x25, dasar -1,90 (= -1,50 dari muka tanah), di belakang bidang potong", CX(-900), CZ(-2.30), 130, "S-PONDASI")
text("batu kali 1:5 + SL1 20/30", CX(5400), CZ(-1.40), 100, "S-PONDASI")
text("MAT -3,20 m dari muka tanah (1,70 m di bawah dasar FP1)", CX(-900), CZ(-2.60), 130, "S-TANAH")


def wall_cut(x, z1, z2, gaps=()):
    """Dinding terpotong tebal 150 di as x, dari z1 sampai z2, dengan celah bukaan (za, zb)."""
    pts = [z1]
    for za, zb in sorted(gaps):
        pts += [za, zb]
    pts.append(z2)
    for za, zb in zip(pts[0::2], pts[1::2]):
        if zb - za > 0.01:
            fill(CX(x - 75), CZ(za), CX(x + 75), CZ(zb), "A-ARSIR", "SOLID", outline="A-DINDING")
    for za, zb in sorted(gaps):
        line(CX(x - 75), CZ(za), CX(x + 75), CZ(za), "A-KUSEN")
        line(CX(x - 75), CZ(zb), CX(x + 75), CZ(zb), "A-KUSEN")
        line(CX(x), CZ(za), CX(x), CZ(zb), "A-KUSEN")


ROOF_TOP = P.roof_el(3700)
ROOF_BOT = ROOF_TOP - 0.15
RB = ROOF_BOT - 0.20
wall_cut(0, 0.0, 3.08, [(2.00, 3.00)])
wall_cut(3000, 0.0, 3.08, [(0.0, 1.80)])
wall_cut(5000, 0.0, 3.08)
wall_cut(8000, 0.0, 3.08, [(1.10, 2.10)])
wall_cut(0, 3.20, RB, [(5.60, 6.20)])
wall_cut(4000, 3.20, ROOF_BOT)
wall_cut(8000, 3.20, RB, [(4.10, 5.60)])
for xw in (0, 8000):
    fill(CX(xw - 75), CZ(RB), CX(xw + 75), CZ(ROOF_BOT), "S-STRUKTUR", "ANSI31", 8, 0, outline="S-STRUKTUR")
# pelat lantai 2 (void x 0..3000 tanpa pelat)
fill(CX(3000), CZ(3.08), CX(8075), CZ(3.20), "S-STRUKTUR", "ANSI31", 10, 0, outline="S-STRUKTUR")
fill(CX(-75), CZ(3.08), CX(75), CZ(3.20), "S-STRUKTUR", "ANSI31", 10, 0, outline="S-STRUKTUR")
# atap (dipotong melintang: bidang datar pada y 3,70)
fill(CX(-o), CZ(ROOF_BOT), CX(8000 + o), CZ(ROOF_TOP), "A-ATAP", "ANSI31", 6, 0, outline="A-ATAP")
line(CX(-o), CZ(ROOF_BOT + 0.03), CX(8000 + o), CZ(ROOF_BOT + 0.03), "M-UDARA")
rect(CX(-o - 30), CZ(ROOF_BOT - 0.05), CX(-o), CZ(ROOF_TOP + 0.05), "A-ATAP")
rect(CX(8000 + o), CZ(ROOF_BOT - 0.05), CX(8000 + o + 30), CZ(ROOF_TOP + 0.05), "A-ATAP")
# plafon
line(CX(3075), CZ(2.90), CX(4925), CZ(2.90), "A-TAMPAK")
line(CX(5075), CZ(2.90), CX(7925), CZ(2.90), "A-TAMPAK")
line(CX(3000), CZ(6.10), CX(3925), CZ(6.10), "A-TAMPAK")
line(CX(4075), CZ(6.10), CX(7925), CZ(6.10), "A-TAMPAK")
# tangga: flight 2 terpotong (x 1000 -> 3000, +1,60 -> +3,20), bordes, flight 1 terlihat
R_ = 3.2 / 18
fill(CX(75), CZ(1.48), CX(1000), CZ(1.60), "S-STRUKTUR", "ANSI31", 10, 0, outline="S-STRUKTUR")
prof = [(1000, 1.60)]
for k in range(9):
    x0 = 1000 + 250 * k
    z = 1.60 + R_ * (k + 1)
    prof.append((x0, z))
    if k < 8:
        prof.append((x0 + 250, z))
waist = [(3000, 3.08), (1000 + 150, 1.48)]
fill_poly([(CX(x), CZ(z)) for x, z in prof] + [(CX(x), CZ(z)) for x, z in waist] + [(CX(1000), CZ(1.48))],
          "S-STRUKTUR", "ANSI31", 10, outline="A-TANGGA")
pl([(CX(1000), CZ(2.50)), (CX(3000), CZ(4.10))], "A-TANGGA")
prof1 = [(3000, 0.0)]
for k in range(9):
    x0 = 3000 - 250 * k
    z = R_ * (k + 1)
    prof1.append((x0, z))
    if k < 8:
        prof1.append((x0 - 250, z))
pl([(CX(x), CZ(z)) for x, z in prof1], "A-TAMPAK")
pl([(CX(1000), CZ(1.60)), (CX(3000), CZ(0.0))], "A-TAMPAK")
line(CX(3000), CZ(3.20), CX(3000), CZ(4.30), "A-PAGAR")
line(CX(3000), CZ(4.30), CX(3900), CZ(4.30), "A-PAGAR")
for x, z, lab in ((1300, 0.9, "TANGGA / GUDANG"), (4000, 1.2, "HALL"), (6500, 1.2, "DAPUR"),
                  (1500, 4.3, "VOID"), (3500, 5.0, "HALL"), (6000, 4.0, "MASTER BEDROOM")):
    text(lab, CX(x), CZ(z), 170, just="c")
# stack effect
U = "M-UDARA"
arrow(CX(9600), CZ(1.6), CX(8150), CZ(1.6), U, 200)
dash(pl([(CX(7850), CZ(1.6)), (CX(5600), CZ(1.8)), (CX(3600), CZ(2.3)), (CX(2200), CZ(2.6))], U), 6)
arrow(CX(9600), CZ(4.85), CX(8150), CZ(4.85), U, 200)
dash(pl([(CX(7850), CZ(4.85)), (CX(4300), CZ(5.0)), (CX(2800), CZ(5.3))], U), 6)
for xa in (1100, 1800):
    arrow(CX(xa), CZ(2.9), CX(xa), CZ(5.4), U, 200)
arrow(CX(700), CZ(5.6), CX(150), CZ(5.9), U, 160)
arrow(CX(-100), CZ(5.9), CX(-1300), CZ(6.3), U, 200)
for xs in (1500, 4000, 6500):
    arrow(CX(xs - 500), CZ(8.35), CX(xs), CZ(ROOF_TOP + 0.15), "E-LISTRIK", 150)
text("udara sejuk masuk lewat J2 (ventilasi silang)", CX(5150), CZ(2.40), 110, U)
text("udara panas naik lewat void", CX(250), CZ(6.42), 120, U)
text("keluar di J3 (+5,60 s.d. +6,20)", CX(250), CZ(6.62), 110, U)
text("stack effect ±14 kali/jam", CX(250), CZ(6.82), 110, U)
text("panas matahari ditahan aluminium bubble foil (-73%)", CX(200), CZ(8.45), 130, "E-LISTRIK")
for z, lab in ((ROOF_TOP, f"+{ROOF_TOP:.2f} atap".replace(".", ",")), (6.10, "+6,10 plafon lt.2"),
               (3.20, "+3,20 lantai 2"), (2.90, "+2,90 plafon lt.1"), (0.0, "±0,00 lantai 1"),
               (GR, "-0,40 muka tanah"), (-1.90, "-1,90 dasar FP1")):
    elev_flag(CX(8000 + o) + 250, CZ(z), lab, side=1)
chain_v([CZ(-1.90), CZ(0.0), CZ(3.20), CZ(ROOF_TOP)], CX(-1000), CX(-1500))
zone_title(CX(-1000), 30500, "POTONGAN A-A + STACK EFFECT VOID", "SKALA 1:100 · lihat garis A-A di denah", w=10000)
zoom(23000, 17500, 63000, 31500)
refresh()
print("tahap 4 selesai, objek baru:", count() - n0)
