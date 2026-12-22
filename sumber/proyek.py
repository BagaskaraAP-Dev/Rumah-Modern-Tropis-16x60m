# Copyright (C) 2026 Bagaskara Amukti Palapa
# SPDX-License-Identifier: MIT
"""Data induk proyek simulasi Modern Tropical Residence 2 Lantai, kavling 16 x 60 m.

Semua ukuran geometri dalam milimeter. Koordinat tapak: X = 0..16000 (lebar, sejajar
jalan), Y = 0..60000 (dari batas depan ke belakang). Koordinat rumah memakai sistem
lokal x = 0..8000, y = 0..8000 dengan y = 0 di dinding depan; ubah ke tapak lewat
site(x, y). Elevasi dalam meter terhadap lantai 1 (+-0.00 = +0.45 m dari as jalan).
"""

NAMA_PROYEK = "MODERN TROPICAL RESIDENCE 2F"
SUBJUDUL = "Rumah Modern Tropis Minimalis 2 Lantai, Kavling 16 x 60 m"
PERENCANA = "Bagaskara Amukti Palapa"
NIM = "261420008"
SITUS = "mooncrust.my.id"
TAHUN = 2026

# ---------------- tapak ----------------
SITE_W, SITE_D = 16000, 60000
ZONES = [  # kode, nama, y0, y1
    ("A", "Publik & Fasad", 0, 10000),
    ("B", "Massa Utama Rumah 2 Lantai", 10000, 20000),
    ("C", "Taman Keluarga & Ekspansi", 20000, 32000),
    ("D", "Lanskap Produktif (Mini Orchard)", 32000, 60000),
]
ELEV_JALAN_DEPAN = 0.15      # tanah di batas depan terhadap as jalan (m)
SLOPE_TAPAK = 0.012          # kemiringan drainase ke belakang
PEIL_LANTAI = 0.45           # lantai 1 terhadap as jalan (m)

# ---------------- rumah ----------------
HX, HY = 4000, 11500         # pojok kiri-depan rumah di tapak
HW, HD = 8000, 8000          # lantai 1
L2_Y0 = 1750                 # lantai 2 mulai dari y lokal ini sampai 8000
CANT = 500                   # kantilever pelat balkon di depan dinding lantai 1
GRID_X = [("A", 0), ("B", 3000), ("C", 5000), ("D", 8000)]
GRID_Y = [("1", 0), ("2", 1750), ("3", 5000), ("4", 8000)]
WALL_T = 150

EL_L1 = 0.00
EL_L2 = 3.20
EL_RB_BELAKANG = 6.20        # ring balk dinding belakang lantai 2
ROOF_PITCH_DEG = 10.0
ROOF_OVH = 600               # tritisan atap
EL_PLAFON_L1 = 2.90
EL_PLAFON_L2 = 2.90          # tinggi plafon dari lantai 2 (sisi belakang)
TANGGA_NAIK = 18             # jumlah anak tangga (2 x 9)
TANGGA_OPTRADE = 3200 / 18   # 177.8 mm
TANGGA_ANTRADE = 250


def site(x, y):
    return HX + x, HY + y


def roof_el(y_local):
    """Elevasi bidang atap (m) pada y lokal; atap miring satu arah turun ke belakang."""
    import math
    t = math.tan(math.radians(ROOF_PITCH_DEG))
    y_back = HD + ROOF_OVH
    return EL_RB_BELAKANG + 0.10 + (y_back - y_local) / 1000.0 * t


# ruang: lantai, nama, x0, y0, x1, y1, fungsi singkat
ROOMS = [
    (1, "Kamar Tidur Bawah (Tamu/Kerja)", 0, 0, 3000, 3000, "kasur queen, meja kerja, lemari"),
    (1, "Foyer", 3000, 0, 5000, 2000, "pintu utama, rak sepatu, cermin"),
    (1, "Ruang Tengah / Hall", 3000, 2000, 5000, 5000, "sirkulasi ke tangga, dapur, ruang keluarga"),
    (1, "Tangga + Gudang Bawah Tangga", 0, 3000, 3000, 5000, "tangga beton U 2 x 9 anak tangga"),
    (1, "Dapur", 5000, 2000, 8000, 5000, "kitchen set L, island, kompor, kulkas"),
    (1, "Pantry", 5000, 0, 6500, 2000, "lemari bahan, dispenser"),
    (1, "Kamar Mandi Bawah", 6500, 0, 8000, 2000, "shower, kloset, wastafel"),
    (1, "Ruang Keluarga & Ruang Makan (Open Plan)", 0, 5000, 8000, 8000, "sofa, TV, meja makan 6 kursi"),
    (2, "Sudut Kerja/Baca", 0, 1750, 3000, 3000, "meja kerja menghadap balkon"),
    (2, "Void Tangga", 0, 3000, 3000, 5000, "bukaan tangga + jendela tinggi (stack effect)"),
    (2, "Kamar Mandi Atas", 0, 5000, 3000, 6500, "shower, kloset, wastafel, mesin cuci"),
    (2, "Linen & Ruang Setrika", 0, 6500, 3000, 8000, "lemari linen, meja setrika"),
    (2, "Hall Lantai 2", 3000, 1750, 4000, 8000, "koridor penghubung semua ruang"),
    (2, "Master Bedroom", 4000, 1750, 8000, 5000, "kasur king, lemari, akses balkon"),
    (2, "Kamar Tidur Anak", 4000, 5000, 8000, 8000, "kasur single, meja belajar, lemari"),
]

OUTDOOR = [  # nama, x0, y0, x1, y1 (lokal rumah), keterangan
    ("Balkon Depan (di atas pelat lantai 1)", 0, -CANT, 8000, L2_Y0, "railing kaca + besi hollow"),
    ("Teras Foyer", 2700, -1200, 5300, 0, "kanopi kaca 1,2 m di atas pintu utama"),
    ("Teras Duduk Belakang", 0, 8000, 8000, 10500, "lantai granit tekstur outdoor"),
]

# dinding as (lantai, x1, y1, x2, y2)
WALLS = {
    1: [(0, 0, 8000, 0), (8000, 0, 8000, 8000), (8000, 8000, 0, 8000), (0, 8000, 0, 0),
        (3000, 0, 3000, 4000), (0, 3000, 3000, 3000), (5000, 0, 5000, 5000),
        (6500, 0, 6500, 2000), (6500, 2000, 8000, 2000)],
    2: [(0, L2_Y0, 8000, L2_Y0), (8000, L2_Y0, 8000, 8000), (8000, 8000, 0, 8000), (0, 8000, 0, L2_Y0),
        (4000, L2_Y0, 4000, 8000), (3000, 5000, 3000, 8000), (0, 6500, 3000, 6500),
        (4000, 5000, 8000, 5000), (0, 5000, 3000, 5000)],
}
RAILINGS_L2 = [(0, 3000, 3000, 3000), (3000, 4000, 3000, 5000)]

# kusen: kode -> (lebar, tinggi, ambang, uraian, material)
KUSEN = {
    "P1": (1000, 2400, 0, "Pintu utama", "Kayu merbau solid, handle + smart door lock"),
    "P2": (800, 2200, 0, "Pintu kamar & linen", "Kusen aluminium 4\", daun HPL"),
    "P3": (700, 2100, 0, "Pintu kamar mandi", "Aluminium + panel ACP tahan air"),
    "P4": (600, 1800, 0, "Pintu gudang bawah tangga", "Panel HPL, engsel tersembunyi"),
    "PG1": (2400, 2400, 0, "Pintu geser kaca ke teras belakang", "Aluminium, kaca tempered 8 mm, 2 panel"),
    "PG2": (1800, 2400, 0, "Pintu geser kaca ke balkon", "Aluminium, kaca tempered 8 mm, 2 panel"),
    "J1": (1500, 1500, 900, "Jendela kamar & ruang", "Aluminium, kaca 5 mm, casement + mati"),
    "J2": (1000, 1000, 1100, "Jendela dapur, pantry, bordes, linen", "Aluminium, kaca 5 mm, casement"),
    "J3": (2000, 600, 2400, "Jendela tinggi void (stack effect)", "Aluminium, jalusi kaca 5 mm motorized-ready"),
    "BV": (600, 400, 1800, "Boven/jalusi kamar mandi", "Aluminium, kaca es 5 mm"),
}
# bukaan: lantai, kode, dinding ("x"/"y" konstanta), nilai konstanta, a, b (rentang pada dinding)
OPENINGS = [
    (1, "P1", "y", 0, 3500, 4500), (1, "J1", "y", 0, 750, 2250), (1, "J2", "y", 0, 5250, 6250),
    (1, "BV", "y", 0, 6950, 7550), (1, "J1", "x", 0, 750, 2250), (1, "J2", "x", 0, 3500, 4500),
    (1, "J1", "x", 0, 5750, 7250), (1, "PG1", "y", 8000, 750, 3150), (1, "PG1", "y", 8000, 5000, 7400),
    (1, "J2", "x", 8000, 3000, 4000), (1, "J1", "x", 8000, 5750, 7250),
    (1, "P2", "x", 3000, 1000, 1800), (1, "P3", "x", 6500, 1150, 1850), (1, "P4", "x", 3000, 3200, 3800),
    (2, "PG2", "y", L2_Y0, 600, 2400), (2, "PG2", "y", L2_Y0, 5100, 6900), (2, "J1", "x", 8000, 2600, 4100),
    (2, "J1", "x", 8000, 5750, 7250), (2, "J1", "y", 8000, 5250, 6750), (2, "BV", "x", 0, 5450, 6050),
    (2, "J2", "x", 0, 6750, 7750), (2, "J3", "x", 0, 3000, 5000),
    (2, "P2", "x", 4000, 2050, 2850), (2, "P2", "x", 4000, 5300, 6100), (2, "P3", "x", 3000, 5500, 6200),
    (2, "P2", "x", 3000, 6950, 7750),
]

# ---------------- struktur ----------------
COLUMNS = [(gx, gy) for _, gx in GRID_X for _, gy in GRID_Y]          # 16 x K1
COL_FRONT_LOW = [(gx, 0) for _, gx in GRID_X]                          # hanya sampai pelat lantai 2
KP_L1 = [(6500, 0), (6500, 2000), (0, 3000), (3000, 3000), (3000, 4000), (0, 6500),
         (8000, 6500), (8000, 3500), (1500, 8000), (6500, 8000)]
KP_L2 = [(4000, L2_Y0), (4000, 5000), (4000, 8000), (0, 6500), (3000, 6500), (0, 3000),
         (6500, L2_Y0), (6000, 8000), (1500, 8000), (8000, 3375)]
STRUCT = {
    # kode: (uraian, b mm, h mm, tulangan pokok, sengkang)
    "FP1": ("Footplat", 1000, 250, "D13-150 dua arah", "-"),
    "SL1": ("Sloof", 200, 300, "4D13", "D8-150"),
    "K1": ("Kolom utama", 250, 250, "8D13", "D8-150 (tumpuan D8-100)"),
    "KP": ("Kolom praktis", 150, 150, "4D10", "D8-150"),
    "B1": ("Balok induk lantai 2", 200, 350, "3D13 atas, 3D13 bawah", "D8-100 / D8-150"),
    "B2": ("Balok anak", 150, 250, "2D13 atas, 2D13 bawah", "D8-150"),
    "BK": ("Balok kantilever balkon", 150, 300, "3D13 atas, 2D13 bawah", "D8-100"),
    "PL": ("Pelat lantai 2 & balkon", 1000, 120, "D10-150 dua arah, dua lapis di tumpuan", "-"),
    "RB1": ("Ring balk", 150, 200, "4D10", "D8-150"),
    "TG": ("Tangga beton", 1000, 120, "D10-150 + D10-200 bagi", "-"),
    "FPG": ("Footplat kolom pagar", 600, 200, "D10-150 dua arah", "-"),
    "KPG": ("Kolom pagar", 200, 200, "4D10", "D8-150"),
    "SLP": ("Sloof pagar", 150, 200, "4D10", "D8-150"),
}
FP_DEPTH = 1.50
MUTU_BETON = 25      # fc' MPa
FY_ULIR = 420
FY_POLOS = 280

# ---------------- pagar depan ----------------
FENCE_H = 1800
GATE = (1050, 5250)          # sliding gate 4,2 m
GATE_PARK = (5250, 9650)     # area parkir daun gerbang di balik dinding
PED = (10500, 11500)         # pintu pedestrian 1,0 m
FENCE_PILLARS = [0, 1050, 5250, 7900, 10500, 11500, 13750, 16000]
FENCE_JOINTS = [7900, 13750] # dilatasi / control joint
LAMP_PILLARS = [0, 1050, 5250, 10500, 11500, 16000]
PARCEL_BOX = 11500           # menempel pilar kanan pintu pedestrian

# ---------------- tapak: elemen ----------------
CARPORT = (500, 3000, 6000, 9000)          # 5,5 x 6,0 m, grass block
TERAS_FOYER = (6700, 10300, 9300, 11500)   # di tapak
TERAS_BELAKANG = (4000, 19500, 12000, 22000)
AREA_JEMUR = (12500, 19500, 15500, 23500)
ZONA_TUMBUH = (4000, 23000, 12000, 29000)  # cadangan rumah tumbuh tahap 2
BIOSWALE = (7250, 32000, 8750, 59000)
SUMUR_BOR = (2000, 21000)
MENARA_TANDON = (1250, 17800, 2750, 19300) # 1,5 x 1,5 m, dasar tandon +7,50 m
SEPTIC = (14300, 8000)                     # bio-septictank 1200 L, dekat jalan untuk penyedotan
SUMUR_RESAPAN = [(2000, 25000), (14000, 25000)]
GREASE_TRAP = (12600, 14500)
BAK_KONTROL = [("BK-1", 12350, 16500), ("BK-2", 12350, 12500), ("BK-3", 12350, 10300),
               ("BK-4", 12900, 11000), ("BK-5", 12900, 1200)]
PIPA_LIMBAH = [[(12000, 16650), (12350, 16500), (12350, 12500), (12350, 10300), (14300, 8000)],
               [(12000, 12100), (12350, 12500)]]
PIPA_BEKAS = [[(12000, 15000), (12600, 14500), (12900, 14000), (12900, 11000), (12900, 1200), (12900, -600)]]
PIPA_HUJAN = [[(4000, 19500), (2000, 25000)], [(12000, 19500), (14000, 25000)]]
PIPA_BERSIH = [[(2000, 21000), (2000, 19300)], [(2000, 17800), (2000, 17200), (4000, 17200)]]
BIDANG_RESAPAN = (13800, 5000, 15200, 7000)  # efluen bio-septic
BIOPORI = [(800 + i * 1400, 10600) for i in range(2)] + [(13000 + i * 900, 10600) for i in range(3)] + \
          [(8000 + i * 1200, 9000) for i in range(3)] + [(15200, 9500), (15200, 4000)]
ORCHARD_X = [2000, 6000, 10000, 14000]
ORCHARD_Y = [34000, 38000, 42000, 46000, 50000, 54000, 58000]
POHON_BUAH = ["Mangga", "Jambu air", "Alpukat", "Jeruk", "Kelengkeng", "Rambutan", "Sawo"]
TAMAN_DEPAN_POHON = [(9000, 2500), (15000, 2300), (7400, 6800), (9800, 6200)]
STEP_PED = [(11000, 600 + i * 700) for i in range(12)] + [(10300, 9300), (9700, 9800)]
STEP_CARPORT = [(6300, 9500), (6600, 10000)]

# ---------------- MEP (koordinat lokal rumah) ----------------
LAMPU = {  # lantai: [(x, y, jenis)]; DL = downlight 12 W 1.100 lm, DLK = 18 W 1.700 lm, WL = lampu dinding 6 W
    1: [(1500, 1000, "DLK"), (1500, 2100, "DLK"), (4000, 1000, "DL"), (4000, 3500, "DLK"),
        (1000, 4000, "DLK"), (5750, 1000, "DL"), (6000, 3000, "DLK"), (7200, 3000, "DLK"),
        (6000, 4300, "DL"), (7200, 4300, "DL"), (7250, 1000, "DLK"), (1200, 6000, "DLK"),
        (3200, 6000, "DLK"), (2200, 7300, "DLK"), (5500, 6500, "DLK"), (7000, 6500, "DLK"),
        (2800, -100, "WL"), (2000, 8100, "WL"), (6000, 8100, "WL"), (-100, 1500, "WL")],
    2: [(1000, 2375, "DL"), (2000, 2375, "DL"), (1800, 5750, "DLK"), (700, 5750, "DL"),
        (1500, 7250, "DLK"), (3500, 2500, "DL"), (3500, 6800, "DL"), (5300, 3375, "DLK"),
        (6700, 3375, "DLK"), (6000, 4500, "DL"), (5300, 6500, "DLK"), (6700, 6500, "DLK"),
        (6000, 7500, "DL"), (1500, 1650, "WL"), (6000, 1650, "WL")],
}
LAMPU_TAMAN = [(600, 2600), (6200, 2600), (600, 9300), (6200, 8200), (10400, 4000), (11600, 7000),
               (3000, 20800), (13000, 20800), (8000, 24000), (8000, 31500)]
STOP_KONTAK = {
    1: [(150, 2600), (2850, 1500), (4850, 1600), (5150, 3200), (7850, 3500), (7850, 4600),
        (5150, 4600), (7850, 1000), (150, 7000), (2500, 7850), (4500, 7850), (7850, 7500),
        (3150, 4800)],
    2: [(150, 2000), (2850, 2600), (4150, 3000), (7850, 2200), (7850, 4600), (150, 5800),
        (2850, 7000), (4150, 7600), (7850, 6200), (7850, 7600)],
}
AC_UNIT = {1: [(1500, 150, "1/2 PK")], 2: [(6000, 4850, "3/4 PK"), (6000, 7850, "3/4 PK")]}
PANEL = (3150, 200)          # MCB box di foyer (lantai 1)
ROUTER = (3150, 7700)        # ONT + router + switch PoE + NVR (rak kecil ruang keluarga)
MESH_L2 = (3500, 4800)       # mesh node lantai 2 (hall), backhaul Cat6
CCTV = [  # kode, lokasi, titik di tapak (X, Y), arah pandang (derajat, 90 = ke +Y)
    ("CAM-1", "Gerbang pagar depan 16 m", (11500, 250), 135),
    ("CAM-2", "Carport & foyer", (6200, 11350), 225),
    ("CAM-3", "Taman samping kanan", (12000, 18000), 300),
    ("CAM-4", "Taman belakang", (4300, 19650), 60),
]

# ---------------- simulasi umum ----------------
PENGHUNI = 5
KEBUTUHAN_AIR_LPOH = 170     # liter/orang/hari
TANDON_L = 1000
SEPTIC_L = 1200
SR_DIAM, SR_DALAM = 1.0, 2.5
R24 = 120.0                  # curah hujan harian maksimum simulasi (mm)
TC_MENIT = 10.0
MAT = 3.20                   # muka air tanah (m di bawah muka tanah)
DAYA_PLN = 3500
BUDGET_MIN, BUDGET_MAX = 500_000_000, 600_000_000
MINGGU = 22
