# Copyright (C) 2026 Bagaskara Amukti Palapa
# SPDX-License-Identifier: MIT
"""Tahap 6: Zona 6 (X 46000..63000, Y -3000..15000): skema MEP tapak depan + titik lantai 2 + kop gambar."""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lib import *
import lib as _lib
import proyek as PR

n0 = count()
EL, DT, UD = "E-LISTRIK", "E-DATA-CCTV", "M-UDARA"
K = 0.5
SX, SY = 46300.0, 1300.0
YMAX = 22000


def S(x, y):
    return SX + x * K, SY + y * K


def H(x, y):  # koordinat lokal rumah -> tapak -> model
    return S(PR.HX + x, PR.HY + y)


def spl(pts, L):
    return pl([S(*p) for p in pts], L)


# ---------- simbol ----------
def sym_dl(x, y, big=False, r=None):
    r = r or (110 if big else 85)
    circle(x, y, r, EL)
    d = r * 0.7
    line(x - d, y - d, x + d, y + d, EL); line(x - d, y + d, x + d, y - d, EL)
    if big:
        circle(x, y, r * 0.45, EL)


def sym_wl(x, y, r=85):
    arc(x, y, r, 0, 180, EL); line(x - r, y, x + r, y, EL)


def sym_sk(x, y, s=70):
    circle(x, y, s, EL); line(x - s, y, x + s, y, EL)
    line(x - s * 0.4, y, x - s * 0.4, y + s * 0.8, EL); line(x + s * 0.4, y, x + s * 0.4, y + s * 0.8, EL)


def sym_ac(x, y, lab=None, w=320, h=110):
    rect(x - w / 2, y - h / 2, x + w / 2, y + h / 2, UD)
    for k in (-0.25, 0, 0.25):
        line(x + w * k, y - h / 2, x + w * k, y + h / 2, UD)
    if lab:
        text(lab, x, y + h / 2 + 50, 75, UD, just="c")


def sym_cam(x, y, ang, fov, rng, lab):
    a = math.radians(ang)
    ux, uy = math.cos(a), math.sin(a)
    rect(x - 70, y - 70, x + 70, y + 70, DT)
    line(x, y, x + ux * 180, y + uy * 180, DT)
    r = 1600.0  # wedge digambar 3,2 m; jangkauan asli ada di label
    a1, a2 = ang - fov / 2, ang + fov / 2
    for aa in (a1, a2):
        dash(line(x, y, x + r * math.cos(math.radians(aa)), y + r * math.sin(math.radians(aa)), DT), 4)
    arc(x, y, r, a1, a2, DT)
    tx, ty = x + ux * (r * 0.55), y + uy * (r * 0.55)
    text(lab, tx, ty + 40, 110, DT, just="c")
    text(f"{fov}%%d, {rng} m", tx, ty - 120, 90, DT, just="c")


def sym_ground(x, y, s=120):
    line(x, y, x, y - s, EL)
    for i, w in enumerate((s, s * 0.65, s * 0.3)):
        line(x - w, y - s - i * 45, x + w, y - s - i * 45, EL)


def sym_box(x, y, lab, w=260, h=150, L=EL):
    rect(x - w / 2, y - h / 2, x + w / 2, y + h / 2, L)
    text(lab, x, y, 70, L, just="mc")


# =====================================================================
# A. SKEMA TAPAK DEPAN (Y 0..22 m) SKALA 1:200
# =====================================================================
x0, y0 = S(0, 0); x1, y1 = S(PR.SITE_W, YMAX)
pl([(x0, y1), (x0, y0), (x1, y0), (x1, y1)], "G-BATAS-KAVLING")
dash(pl([(x0, y1), (x0 + 1500, y1), (x0 + 1700, y1 + 150), (x0 + 1900, y1 - 150), (x0 + 2100, y1), (x1, y1)], "G-BATAS-KAVLING"), 6)
text("kavling berlanjut s.d. Y 60 m (siteplan Z1)", x0 + 2300, y1 + 90, 90)
# pagar depan + pilar
for a, b in ((0, PR.GATE[0]), (PR.GATE[1], PR.PED[0]), (PR.PED[1], PR.SITE_W)):
    r_ = rect(*S(a, 0), *S(b, 200), "A-PAGAR")
for xp in PR.FENCE_PILLARS:
    xa = min(max(xp - 100, 0), PR.SITE_W - 200)
    rect(*S(xa, 0), *S(xa + 200, 200), "A-PAGAR")
text("pagar depan 16 m", *S(13000, -650), 90, "A-PAGAR")
text("JALAN LINGKUNGAN", *S(4000, -1400), 120)
# carport, teras, rumah
dash(rect(*S(PR.CARPORT[0], PR.CARPORT[1]), *S(PR.CARPORT[2], PR.CARPORT[3]), "L-LANSKAP"), 6)
text("carport", *S(3250, 6000), 100, "L-LANSKAP", just="c")
segs = [(*H(a, b), *H(c, d)) for (a, b, c, d) in PR.WALLS[1]]
walls(segs, [], "A-DINDING", t=150 * K)
dash(rect(*S(PR.TERAS_BELAKANG[0], PR.TERAS_BELAKANG[1]), *S(PR.TERAS_BELAKANG[2], min(PR.TERAS_BELAKANG[3], YMAX)), "L-LANSKAP"), 6)
text("teras belakang", *S(8000, 21000), 90, "L-LANSKAP", just="c")
# titik lampu & stop kontak lantai 1
for (x, y, j) in PR.LAMPU[1]:
    px, py = H(x, y)
    if j == "WL":
        sym_wl(px, py)
    else:
        sym_dl(px, py, big=(j == "DLK"))
for (x, y) in PR.STOP_KONTAK[1]:
    sym_sk(*H(x, y))
for (x, y, pk) in PR.AC_UNIT[1]:
    sym_ac(*H(x, y), lab=f"AC {pk}")
# panel, kWh, router
pbx, pby = H(*PR.PANEL)
rect(pbx - 150, pby - 60, pbx + 150, pby + 90, EL)
hatch(pbx - 150, pby - 60, pbx + 150, pby + 90, 40, EL, 45)
text("PB", pbx, pby + 170, 90, EL, just="c")
kx, ky = S(PR.PED[1] + 250, 330)
sym_box(kx, ky, "kWh")
rtx, rty = H(*PR.ROUTER)
sym_box(rtx, rty, "RAK", w=300, h=170, L=DT)
text("ONT, router, switch PoE, NVR", rtx + 220, rty + 120, 75, DT)
# kabel daya utama kWh -> PB
pl([(kx, ky + 75), S(PR.PED[1] + 250, 10200), S(PR.HX + PR.PANEL[0] + 250, 10200), (pbx + 125, pby - 60)], EL)
text("NYY dari kWh ke PB, tanam + pipa PVC", *S(8200, 10350), 80, EL)
# jalur lampu taman + pilar (G7, NYY 3x2,5 tanam)
gl = "E-LISTRIK"
dash(spl([(PR.HX + PR.PANEL[0] - 250, PR.HY), (6200, 10600), (6200, 2600), (600, 2600), (600, 400)], gl), 5)
dash(spl([(600, 400), (15900, 400)], gl), 5)
dash(spl([(10400, 400), (10400, 4000)], gl), 5)
dash(spl([(11600, 400), (11600, 7000)], gl), 5)
dash(spl([(PR.HX + 4000, PR.HY + PR.HD), (8000, 20800), (3000, 20800)], gl), 5)
dash(spl([(8000, 20800), (13000, 20800)], gl), 5)
for (x, y) in PR.LAMPU_TAMAN:
    if y <= YMAX:
        px, py = S(x, y)
        circle(px, py, 90, EL); circle(px, py, 35, EL)
for xp in PR.LAMP_PILLARS:
    px, py = S(min(max(xp, 100), PR.SITE_W - 100), 100)
    circle(px, py, 70, EL)
    hatch(px - 50, py - 50, px + 50, py + 50, 25, EL, 45)
text("G7: lampu taman + 6 lampu pilar, NYY 3x2,5 mm² tanam, photocell + timer", *S(700, 1000), 80, EL)
# Cat6 PoE ke 4 kamera (konduit tanam)
dash(pl([(rtx - 150, rty), H(-300, PR.ROUTER[1]), S(4300, PR.HY + PR.ROUTER[1]), S(4300, 19650)], DT), 3)
dash(pl([(rtx + 150, rty), S(12000, PR.HY + PR.ROUTER[1]), S(12000, 18000)], DT), 3)
dash(pl([(rtx, rty - 85), H(2900, 300), S(PR.HX + 2900, 11350), S(6200, 11350)], DT), 3)
dash(pl([S(PR.HX + 2900, 11350), S(PR.HX + 2900, 9900), S(11900, 9900), S(11900, 450), S(11500, 250)], DT), 3)
text("Cat6 PoE, konduit 20 mm", *S(12100, 9300), 75, DT)
cams = {"CAM-1": (98, 6), "CAM-2": (98, 7), "CAM-3": (85, 8), "CAM-4": (98, 10)}
for (kd, lok, (cx, cy), ang) in PR.CCTV:
    fov, rng = cams[kd]
    sym_cam(*S(cx, cy), ang, fov, rng, kd)
# grounding + penangkal petir
gx, gy = S(PR.HX - 500, PR.HY - 400)
line(pbx - 150, pby, gx, pby, EL); line(gx, pby, gx, gy, EL)
sym_ground(gx, gy)
text("grounding PB 3,07 ohm", gx - 1350, gy - 330, 80, EL)
px_, py_ = H(8000, 0)
circle(px_, py_, 60, EL)
line(px_, py_, px_ + 250, py_, EL)
line(px_ + 250, py_, px_ + 250, py_ - 300, EL)
sym_ground(px_ + 250, py_ - 300)
text("PP splitzen", px_ + 420, py_ + 250, 80, EL)
text("BC 50 mm², arde", px_ + 420, py_ + 100, 80, EL)
zone_title(SX, 14700, "SKEMA MEP: LISTRIK, DATA & CCTV", "SKALA 1:200 - tapak depan Y 0 s.d. 22 m, titik lantai 1", w=11400)

# =====================================================================
# B. TITIK LANTAI 2 (skala 1:400)
# =====================================================================
K2 = 0.25
LX, LY = 55000.0, 9600.0


def L2(x, y):
    return LX + x * K2, LY + y * K2


walls([(*L2(a, b), *L2(c, d)) for (a, b, c, d) in PR.WALLS[2]], [], "A-DINDING", t=150 * K2)
for (x, y, j) in PR.LAMPU[2]:
    px, py = L2(x, y)
    if j == "WL":
        sym_wl(px, py, r=50)
    else:
        sym_dl(px, py, r=(65 if j == "DLK" else 50), big=False)
for (x, y) in PR.STOP_KONTAK[2]:
    sym_sk(*L2(x, y), s=40)
for (x, y, pk) in PR.AC_UNIT[2]:
    sym_ac(*L2(x, y), w=200, h=70)
mx, my = L2(*PR.MESH_L2)
sym_box(mx, my, "MESH", w=300, h=120, L=DT)
text("TITIK LANTAI 2", LX, 12550, 150)
text("SKALA 1:400 - 13 lampu, 10 stop kontak", LX, 12320, 85)
text("2 AC 3/4 PK, mesh node (Cat6 backhaul)", LX, 12150, 85)

# =====================================================================
# C. LEGENDA + REKAP
# =====================================================================
lx, ly = 54700.0, 9000.0
text("LEGENDA MEP", lx, ly, 150)
line(lx, ly - 70, lx + 3000, ly - 70, "G-TEKS")
rows = [
    (lambda x, y: sym_dl(x, y, big=False), "downlight DL 12 W"),
    (lambda x, y: sym_dl(x, y, big=True), "downlight DLK 18 W"),
    (lambda x, y: sym_wl(x, y), "lampu dinding WL 6 W"),
    (lambda x, y: (circle(x, y, 90, EL), circle(x, y, 35, EL)), "lampu taman"),
    (lambda x, y: circle(x, y, 70, EL), "lampu pilar pagar 10 W"),
    (lambda x, y: sym_sk(x, y), "stop kontak"),
    (lambda x, y: sym_ac(x, y, w=260, h=90), "unit AC"),
    (lambda x, y: (rect(x - 150, y - 60, x + 150, y + 90, EL)), "panel MCB (PB), 8 grup"),
    (lambda x, y: sym_box(x, y, "kWh"), "kWh meter PLN di pilar"),
    (lambda x, y: (rect(x - 70, y - 70, x + 70, y + 70, DT)), "kamera IP PoE 4 MP"),
    (lambda x, y: dash(line(x - 200, y, x + 200, y, DT), 3), "kabel UTP Cat6 PoE"),
    (lambda x, y: dash(line(x - 200, y, x + 200, y, EL), 5), "kabel NYY taman/pagar"),
    (lambda x, y: line(x - 200, y, x + 200, y, EL), "kabel daya kWh ke PB"),
    (lambda x, y: sym_ground(x, y + 80, s=70), "grounding / arde"),
]
for i, (fn, lab) in enumerate(rows):
    yy = ly - 380 - i * 330
    fn(lx + 220, yy)
    text(lab, lx + 550, yy - 40, 95)
yr = ly - 380 - len(rows) * 330 - 80
text("REKAP (sheet 06 & 08)", lx, yr, 120)
for i, s_ in enumerate(("Daya PLN 3.500 VA, MCB utama 16 A", "Beban puncak 3.361 VA",
                        "ELCB 30 mA, grounding 3,07 ohm", "4 kamera, NVR + HDD 2 TB",
                        "rekaman ±44 hari (mode pintar)")):
    text(s_, lx, yr - 230 - i * 190, 90)

# =====================================================================
# D. KOP GAMBAR (X 58000..63000, Y -3000..15000)
# =====================================================================
KX0, KX1, KY0, KY1 = 58000.0, 63000.0, -3000.0, 15000.0
F = "G-KOP-FRAME"
rect(KX0, KY0, KX1, KY1, F)
rect(KX0 + 60, KY0 + 60, KX1 - 60, KY1 - 60, F)
m = KX0 + 250


def hl(y):
    line(KX0 + 60, y, KX1 - 60, y, F)


text("MODERN TROPICAL", m, 14300, 300)
text("RESIDENCE 2F", m, 13850, 300)
text("KAVLING 16 x 60 m", m, 13400, 220)
text("Rumah tinggal 2 lantai, LB 114 m²", m, 13050, 120)
text("DED arsitektur, struktur & MEP", m, 12820, 120)
hl(12600)
text("PERENCANA", m, 12300, 100)
text("BAGASKARA AMUKTI PALAPA", m, 11900, 185)
text("NIM 261420008", m, 11550, 150)
text("mooncrust.my.id", m, 11220, 150)
hl(10950)
text("STATUS DATA", m, 10650, 100)
text("Data dummy, simulasi studi kasus", m, 10370, 120)
text("rumah impian, bukan untuk konstruksi", m, 10150, 120)
hl(9900)
text("DAFTAR GAMBAR", m, 9600, 100)
for i, s_ in enumerate(("Z1  Siteplan & zonasi 16 x 60 m", "Z2  Denah lt.1 + pagar & carport",
                        "Z3  Denah lt.2 + balkon & void", "Z4  Tampak pagar, tampak, potongan",
                        "Z5  Pondasi & detail struktur", "Z6  Skema MEP + kop gambar")):
    text(s_, m, 9300 - i * 250, 115)
hl(7750)
text("CATATAN UMUM", m, 7450, 100)
for i, s_ in enumerate(("1. Ukuran dalam mm, elevasi dalam m.", "2. ±0,00 = lantai 1 = tanah +0,40 m.",
                        "3. Beton fc' 25 MPa, baja BJTS 420B.", "4. Hitungan: Excel 01 (11 sheet).",
                        "5. Model 3D dan render: Blender 03.")):
    text(s_, m, 7150 - i * 230, 105)
hl(5900)
fields = [("SKALA", "1:100 (kecuali disebut)"), ("TANGGAL", "Desember 2026"),
          ("NO. LEMBAR", "01 / 01"), ("KODE GAMBAR", "DED-RMT-1660")]
for i, (k_, v) in enumerate(fields):
    yt = 5900 - i * 700
    text(k_, m, yt - 230, 95)
    text(v, m, yt - 550, 170)
    hl(yt - 700)
yb = 5900 - 4 * 700
for i, k_ in enumerate(("DIGAMBAR", "DIPERIKSA", "DISETUJUI")):
    yt = yb - i * 1500
    text(k_, m, yt - 230, 95)
    if i == 0:
        text("Bagaskara Amukti Palapa", m, yt - 1150, 130)
    else:
        line(m, yt - 1150, KX1 - 700, yt - 1150, F)
    hl(yt - 1500)
text("Hak cipta 2026 Bagaskara Amukti Palapa", m, KY0 + 420, 100)
text("mooncrust.my.id", m, KY0 + 200, 100)
zoom(45800, -3500, 63500, 15500)
refresh()
print("tahap 6 selesai, objek baru:", count() - n0)
