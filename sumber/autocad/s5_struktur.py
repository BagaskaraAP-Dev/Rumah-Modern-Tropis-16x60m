# Copyright (C) 2026 Bagaskara Amukti Palapa
# SPDX-License-Identifier: MIT
"""Tahap 5: Zona 5 (X 24000..44000, Y 0..15000): denah pondasi & sloof + detail FP1, K1, B1, SL1, RB1, pagar."""
from denah_lib import *
import denah_lib as DL

n0 = count()
DL.O[0], DL.O[1] = 26400.0, 3000.0
S_ = "S-STRUKTUR"; T_ = "S-TULANGAN"; PD = "S-PONDASI"

# =====================================================================
# DENAH PONDASI & SLOOF
# =====================================================================
for lab, gx in P.GRID_X:
    center_lt(lline(gx, -800, gx, 9800, "A-GRID"), 12)
    bubble(X(gx), Y(10150), lab)
for lab, gy in P.GRID_Y:
    center_lt(lline(-1550, gy, 8600, gy, "A-GRID"), 12)
    bubble(X(-1900), Y(gy), lab)
segs = [(X(a), Y(b), X(c), Y(d)) for (a, b, c, d) in P.WALLS[1]]
for e in walls(segs, [], L=PD, t=600):
    hidden_lt(e, 6)
walls(segs, [], L=S_, t=200)
for (x, y) in P.COLUMNS:
    hidden_lt(lrect(x - 500, y - 500, x + 500, y + 500, PD), 6)
    lrect(x - 125, y - 125, x + 125, y + 125, S_)
    lline(x - 125, y - 125, x + 125, y + 125, S_); lline(x - 125, y + 125, x + 125, y - 125, S_)
for (x, y) in P.KP_L1:
    lrect(x - 75, y - 75, x + 75, y + 75, S_)
xs = [X(g) for _, g in P.GRID_X]
ys = [Y(g) for _, g in P.GRID_Y]
chain_h(xs, Y(8000), Y(8700))
dimh(xs[0], xs[-1], Y(8000), Y(9300))
chain_v(ys, X(0), X(-600))
dimv(ys[0], ys[-1], X(0), X(-1100))
chain_v(ys, X(8000), X(8700))
for (lab, x, y) in (("D1", 3000, 1750), ("D5", 1500, 0)):
    circle(X(x) + 420, Y(y) + 420, 230, "G-TEKS")
    text(lab, X(x) + 420, Y(y) + 420, 150, just="mc")
zone_title(X(-1900), 14700, "DENAH PONDASI & SLOOF",
           "SKALA 1:100 - tanah keras -1,50 m (sondir), daya dukung izin 1,35 kg/cm²", w=10600)
text("KETERANGAN", 24500, 1650, 150)
rect(24500, 1150, 24800, 1450, S_); line(24500, 1150, 24800, 1450, S_); line(24500, 1450, 24800, 1150, S_)
text("K1 25/25 (8D13) di atas FP1 100x100x25, 16 titik", 25000, 1240, 110)
rect(24575, 675, 24725, 825, S_)
text("KP 15/15 (4D10), kolom praktis", 25000, 690, 110)
hidden_lt(line(30300, 1300, 31000, 1300, PD), 6)
text("pondasi batu kali 1:5, lebar bawah 60 cm", 31200, 1240, 110)
line(30300, 790, 31000, 790, S_); line(30300, 690, 31000, 690, S_)
text("sloof SL1 20/30 di atas batu kali", 31200, 690, 110)


# =====================================================================
# helper detail berskala (koordinat nyata mm -> model, faktor k)
# =====================================================================
class Det:
    def __init__(self, ox, oy, k):
        self.ox, self.oy, self.k = ox, oy, k

    def p(self, x, z):
        return self.ox + x * self.k, self.oy + z * self.k

    def rect(self, x1, z1, x2, z2, L):
        return rect(*self.p(x1, z1), *self.p(x2, z2), L)

    def line(self, x1, z1, x2, z2, L):
        return line(*self.p(x1, z1), *self.p(x2, z2), L)

    def pl(self, pts, L, closed=False):
        return pl([self.p(x, z) for x, z in pts], L, closed)

    def bar(self, x, z, d, L=T_):
        return circle(*self.p(x, z), d / 2 * self.k, L)

    def soil(self, x1, z1, x2, z2):
        hatch(*self.p(x1, z1), *self.p(x2, z2), 90 * self.k, "S-TANAH", 45)

    def dimh(self, x1, x2, z, zl, txt):
        dimh(self.p(x1, 0)[0], self.p(x2, 0)[0], self.p(0, z)[1], self.p(0, zl)[1], txt=txt)

    def dimv(self, z1, z2, x, xl, txt):
        dimv(self.p(0, z1)[1], self.p(0, z2)[1], self.p(x, 0)[0], self.p(xl, 0)[0], txt=txt)

    def tag(self, n, x, z, tx, tz):
        line(*self.p(x, z), *self.p(tx, tz), "G-TEKS")
        circle(*self.p(tx, tz), 110, "G-TEKS")
        text(str(n), *self.p(tx, tz), 120, just="mc")

    def brk(self, x1, z1, x2, z2, L=S_):
        """garis potong (zigzag) dari (x1,z1) ke (x2,z2)."""
        xm, zm = (x1 + x2) / 2, (z1 + z2) / 2
        dx, dz = (x2 - x1), (z2 - z1)
        n = (-dz * 0.08, dx * 0.08)
        self.pl([(x1, z1), (xm - dx * 0.08 + n[0], zm - dz * 0.08 + n[1]),
                 (xm + dx * 0.08 - n[0], zm + dz * 0.08 - n[1]), (x2, z2)], L)


def legend(x, y, title, scale, items, w=3300):
    text(title, x, y, 220)
    line(x, y - 90, x + w, y - 90, "G-TEKS")
    text(scale, x, y - 330, 140)
    for i, s in enumerate(items):
        text(s, x, y - 600 - i * 230, 105)


def section_box(d, b, h, bars, bd, cover=40, sd=8):
    d.rect(-b / 2, 0, b / 2, h, S_)
    c = cover + sd / 2
    d.rect(-b / 2 + c, c, b / 2 - c, h - c, T_)
    d.line(-b / 2 + c, h - c - 60, -b / 2 + c + 60, h - c - 120, T_)
    d.line(-b / 2 + c + 60, h - c, -b / 2 + c + 120, h - c - 60, T_)
    for (x, z) in bars:
        d.bar(x, z, bd)


# ---------- D1 footplat FP1 (skala 1:50, k = 2) ----------
d = Det(37800, 9800, 2.0)
d.rect(-550, -50, 550, 0, PD)
d.rect(-500, 0, 500, 250, S_)
d.rect(-125, 250, 125, 1500, S_)
d.rect(-600, 1500, 600, 1800, S_)
d.rect(-125, 1800, 125, 2350, S_)
d.brk(-125, 2350, 125, 2350)
d.line(-650, 1500, -600, 1500, "A-TAMPAK"); d.line(600, 1500, 650, 1500, "A-TAMPAK")
d.soil(-650, 0, -550, 1500); d.soil(550, 0, 650, 1500)
d.soil(-500, 250, -125, 1450); d.soil(125, 250, 500, 1450)
d.pl([(-425, 175), (-425, 75), (425, 75), (425, 175)], T_)
for x in range(-450, 451, 150):
    d.bar(x, 88, 13)
for x in (-70, 0, 70):
    d.pl([(x, 2350), (x, 100), (x + (250 if x >= 0 else -250), 100)], T_)
for z in range(300, 2350, 150):
    if not 1500 <= z <= 1800:
        d.line(-85, z, 85, z, T_)
for z in (1545, 1755):
    d.line(-600, z, 600, z, T_)
for x in (-500, -350, -200, 200, 350, 500):
    d.line(x, 1545, x, 1755, T_)
d.dimh(-500, 500, 0, -250, "1000")
d.dimv(0, 250, -550, -700, "250")
d.dimv(250, 1500, -550, -700, "1250")
d.dimv(1500, 1800, -550, -700, "300")
d.tag(1, 70, 1100, 380, 1150)
d.tag(2, 60, 900, 380, 800)
d.tag(3, 300, 88, 420, 420)
d.tag(4, -350, 1650, -350, 2100)
d.tag(5, 450, -25, 620, -180)
legend(36200, 8950, "D1 - FOOTPLAT FP1", "SKALA 1:50 - dasar -1,90",
       ["1  stek kolom 8D13, kait 25 cm", "2  sengkang pedestal D8-150",
        "3  footplat D13-150 dua arah", "4  sloof SL1 20/30 (4D13, D8-150)",
        "5  lantai kerja K-100 t = 5 cm"], w=2900)


def cell(cx0, cy1, title, scale, notes, w=2600):
    text(title, cx0, cy1 - 170, 115)
    line(cx0, cy1 - 240, cx0 + w, cy1 - 240, "G-TEKS")
    text(scale, cx0, cy1 - 430, 100)
    for i, s_ in enumerate(notes):
        text(s_, cx0, cy1 - 2950 - i * 170, 85)


# sel kiri-atas: D2 kolom K1 (1:20, k = 5)
d = Det(40900, 12450, 5.0)
c = 125 - 40 - 8 - 6.5
section_box(d, 250, 250, [(-c, 54.5), (0, 54.5), (c, 54.5), (-c, 125), (c, 125),
                          (-c, 250 - 54.5), (0, 250 - 54.5), (c, 250 - 54.5)], 13)
d.dimh(-125, 125, 250, 300, "250")
d.dimv(0, 250, 125, 180, "250")
cell(39700, 15000, "D2 - KOLOM K1 25/25", "SKALA 1:20", ["8D13 BJTS 420B, selimut 40", "D8-100 tump. / D8-150 lap."])
# sel kanan-atas: D3 balok B1 + pelat (1:25, k = 3,5)
d = Det(43400, 12400, 3.5)
d.pl([(-225, 350), (225, 350), (225, 230), (100, 230), (100, 0), (-100, 0), (-100, 230), (-225, 230)], S_, True)
c = 100 - 40 - 8 - 6.5
cs = 40 + 4
d.rect(-100 + cs, cs, 100 - cs, 350 - cs, T_)
for x in (-c, 0, c):
    d.bar(x, 54.5, 13); d.bar(x, 350 - 54.5, 13)
d.line(-225, 330, 225, 330, T_); d.line(-225, 250, 225, 250, T_)
d.dimh(-100, 100, 0, -60, "200")
d.dimv(0, 350, 225, 290, "350")
cell(42400, 15000, "D3 - BALOK B1 20/35", "SKALA 1:25", ["3D13 atas + 3D13 bawah", "pelat t = 12 cm, D10-150"])
# sel kiri-bawah: D5 sloof SL1 (1:25, k = 4)
d = Det(40900, 9150, 4.0)
c = 100 - 40 - 8 - 6.5
section_box(d, 200, 300, [(-c, 54.5), (c, 54.5), (-c, 300 - 54.5), (c, 300 - 54.5)], 13)
d.dimh(-100, 100, 300, 350, "200")
d.dimv(0, 300, 100, 160, "300")
cell(39700, 11650, "D5 - SLOOF SL1 20/30", "SKALA 1:25", ["4D13 + sengkang D8-150", "selimut 40 mm"])
# sel kanan-bawah: D6 ring balk RB1 (1:25, k = 4)
d = Det(43400, 9350, 4.0)
c = 75 - 30 - 8 - 5
section_box(d, 150, 200, [(-c, 43), (c, 43), (-c, 200 - 43), (c, 200 - 43)], 10, cover=30)
d.dimh(-75, 75, 200, 250, "150")
d.dimv(0, 200, 75, 135, "200")
cell(42400, 11650, "D6 - RING BALK RB1 15/20", "SKALA 1:25", ["4D10 + sengkang D8-150", "selimut 30 mm"])

# ---------- D4 potongan pagar (skala 1:50, k = 2) ----------
d = Det(36650, 2400, 2.0)
d.line(-650, 0, -75, 0, "A-TAMPAK"); d.line(75, 0, 550, 0, "A-TAMPAK")
d.soil(-650, -1000, -300, 0); d.soil(300, -1000, 550, 0)
d.pl([(-125, -200), (125, -200), (250, -800), (-250, -800)], PD, True)
for k_ in range(3):
    d.line(-110 - k_ * 40, -330 - k_ * 150, 110 + k_ * 40, -300 - k_ * 150, PD)
d.rect(-300, -950, 300, -800, PD)
d.rect(-75, -200, 75, 0, S_)
for (x, z) in ((-38, -162), (38, -162), (-38, -38), (38, -38)):
    d.bar(x, z, 10)
d.rect(-75, 0, 75, 1080, "A-DINDING")
d.line(-90, 0, -90, 1080, "A-ARSIR"); d.line(90, 0, 90, 1080, "A-ARSIR")
d.rect(-115, 1080, 115, 1130, S_)
d.rect(-20, 1130, 20, 1800, "A-PAGAR")
d.rect(-30, 1800, 30, 1840, "A-PAGAR")
d.dimv(-950, -800, -300, -560, "150")
d.dimv(-800, -200, -300, -560, "600")
d.dimv(-200, 0, -300, -560, "200")
d.dimv(0, 1080, -300, -560, "1080")
d.dimv(1080, 1800, -300, -560, "720")
for (x, z, tz, s_) in ((20, 1500, 1650, "kisi hollow galvanis 20x40"),
                       (100, 1105, 1300, "meja beton 23 cm"),
                       (90, 700, 850, "bata 1/2 batu + plester tali air"),
                       (60, -100, 200, "sloof SLP 15/20, 4D10"),
                       (180, -500, -350, "batu kali 1:5, tinggi 60 cm"),
                       (250, -880, -700, "lantai kerja 15 cm")):
    line(*d.p(x, z), *d.p(600, tz), "G-TEKS")
    line(*d.p(600, tz), d.p(600, tz)[0] + 120, d.p(600, tz)[1], "G-TEKS")
    text(s_, d.p(600, tz)[0] + 170, d.p(600, tz)[1] - 50, 105)
text("muka tanah", d.p(320, 30)[0], d.p(320, 30)[1], 90)
legend(35300, 6900, "D4 - POTONGAN PAGAR", "SKALA 1:50 - segmen dinding antar-pilar", [], w=3600)

# ---------- tabel elemen struktur ----------
tx0, ty0 = 41500, 6400
cols = [("Kode", 450), ("Dimensi", 950), ("Tulangan pokok", 1350), ("Sengkang", 1050)]
rows = [("FP1", "100x100x25", "D13-150 2 arah", "-"), ("SL1", "20/30", "4D13", "D8-150"),
        ("K1", "25/25", "8D13", "D8-100/150"), ("KP", "15/15", "4D10", "D8-150"),
        ("B1", "20/35", "3D13 + 3D13", "D8-100/150"), ("B2", "15/25", "2D13 + 2D13", "D8-150"),
        ("BK", "15/30", "3D13 + 2D13", "D8-100"), ("PL", "t = 12", "D10-150 2 arah", "-"),
        ("RB1", "15/20", "4D10", "D8-150"), ("TG", "t = 12", "D10-150", "D10-200"),
        ("FPG", "60x60x20", "D10-150 2 arah", "-"), ("KPG", "20/20", "4D10", "D8-150"),
        ("SLP", "15/20", "4D10", "D8-150")]
W_ = sum(w for _, w in cols)
rh = 320
text("TABEL ELEMEN STRUKTUR", tx0, ty0 + 220, 180)
y = ty0
rect(tx0, y - rh * (len(rows) + 1), tx0 + W_, y, "G-KOP-FRAME")
x = tx0
for nm, w in cols:
    text(nm, x + 50, y - rh + 100, 90)
    x += w
    if x < tx0 + W_:
        line(x, y, x, y - rh * (len(rows) + 1), "G-KOP-FRAME")
for i, r in enumerate(rows):
    yy = y - rh * (i + 1)
    line(tx0, yy, tx0 + W_, yy, "G-KOP-FRAME")
    x = tx0
    for (nm, w), v in zip(cols, r):
        text(v, x + 50, yy - rh + 100, 85)
        x += w
yb = y - rh * (len(rows) + 1)
for i, s_ in enumerate(("Beton fc' 25 MPa (K-300).", "Baja BJTS 420B ulir, BJTP 280 polos.",
                        "Selimut 40 mm; RB1 30 mm; FP1 75 mm.")):
    text(s_, tx0, yb - 250 - i * 200, 95)
zoom(23800, -300, 45300, 15300)
refresh()
print("tahap 5 selesai, objek baru:", count() - n0)
