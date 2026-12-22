# Copyright (C) 2026 Bagaskara Amukti Palapa
# SPDX-License-Identifier: MIT
"""Membangun model 3D Rumah Modern Tropis 2 Lantai (kavling 16 x 60 m) skala 1:1 dalam meter.

Jalankan: blender --background --python build_scene.py -- <out.blend>
Koordinat: X = lebar kavling (0..16 m), Y = kedalaman dari jalan (0..60 m), Z = tinggi dari muka tanah.
Lantai 1 rumah (+-0,00) = Z 0,40.
"""
import math
import os
import random
import sys

import bpy
import bmesh
from mathutils import Vector

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import proyek as P

random.seed(16)
OUT = sys.argv[sys.argv.index("--") + 1] if "--" in sys.argv else os.path.join(os.path.dirname(__file__), "model.blend")

Z0 = 0.40                       # lantai 1 di atas muka tanah
ZL2 = Z0 + P.EL_L2              # lantai 2
SLAB = 0.12
ROOF_T = 0.15


def m(v):
    return v / 1000.0


def hx(x):
    return m(P.HX + x)


def hy(y):
    return m(P.HY + y)


def roof_top(y_local):
    return Z0 + P.roof_el(y_local)


# ---------------------------------------------------------------- reset
bpy.ops.wm.read_factory_settings(use_empty=True)
scene = bpy.context.scene
scene.unit_settings.system = "METRIC"
scene.unit_settings.scale_length = 1.0
scene.unit_settings.length_unit = "METERS"

# ---------------------------------------------------------------- koleksi
COLL_NAMES = ["01_Site_Landscape_16x60", "02_Modern_Front_Fence_16m", "03_Floor_1_Architecture",
              "04_Floor_2_Architecture", "05_Roof_and_Balcony", "06_Props_Trees_Car", "07_Lighting_Cameras"]
COLL = {}
for n in COLL_NAMES:
    c = bpy.data.collections.new(n)
    scene.collection.children.link(c)
    COLL[n[:2]] = c


# ---------------------------------------------------------------- material
def _inp(node, names, value):
    for n in names:
        if n in node.inputs:
            node.inputs[n].default_value = value
            return True
    return False


def new_mat(name):
    mat = bpy.data.materials.new(name)
    try:
        mat.use_nodes = True
    except Exception:
        pass
    nt = mat.node_tree
    bsdf = nt.nodes.get("Principled BSDF")
    return mat, nt, bsdf


def mat_basic(name, color, rough=0.5, metal=0.0, **kw):
    mat, nt, b = new_mat(name)
    _inp(b, ["Base Color"], (*color, 1.0))
    _inp(b, ["Roughness"], rough)
    _inp(b, ["Metallic"], metal)
    if "transmission" in kw:
        _inp(b, ["Transmission Weight", "Transmission"], kw["transmission"])
        _inp(b, ["IOR"], 1.5)
    if "emission" in kw:
        _inp(b, ["Emission Color", "Emission"], (*kw["emission"], 1.0))
        _inp(b, ["Emission Strength"], kw.get("estrength", 5.0))
    if "coat" in kw:
        _inp(b, ["Coat Weight", "Clearcoat"], kw["coat"])
    if "sss" in kw:
        _inp(b, ["Subsurface Weight", "Subsurface"], kw["sss"])
    return mat


def mat_noise(name, c1, c2, scale=8.0, rough=0.7, bump=0.15, detail=8.0, metal=0.0, coords="Object"):
    """Material prosedural: dua warna dicampur noise + bump halus (PBR sederhana)."""
    mat, nt, b = new_mat(name)
    N = nt.nodes; L = nt.links
    tc = N.new("ShaderNodeTexCoord")
    nz = N.new("ShaderNodeTexNoise")
    nz.inputs["Scale"].default_value = scale
    nz.inputs["Detail"].default_value = detail
    L.new(tc.outputs[coords], nz.inputs["Vector"])
    ramp = N.new("ShaderNodeValToRGB")
    ramp.color_ramp.elements[0].color = (*c1, 1)
    ramp.color_ramp.elements[1].color = (*c2, 1)
    L.new(nz.outputs["Fac"], ramp.inputs["Fac"])
    L.new(ramp.outputs["Color"], b.inputs["Base Color"])
    _inp(b, ["Roughness"], rough)
    _inp(b, ["Metallic"], metal)
    bp = N.new("ShaderNodeBump")
    bp.inputs["Strength"].default_value = bump
    L.new(nz.outputs["Fac"], bp.inputs["Height"])
    L.new(bp.outputs["Normal"], b.inputs["Normal"])
    return mat


def mat_brick(name, c1, c2, mortar, scale=4.0, bw=0.5, rh=0.25, rough=0.8, bump=0.3, mortar_size=0.015):
    """Pola bata/ubin/batu potong: ShaderNodeTexBrick + bump di nat."""
    mat, nt, b = new_mat(name)
    N = nt.nodes; L = nt.links
    tc = N.new("ShaderNodeTexCoord")
    br = N.new("ShaderNodeTexBrick")
    br.inputs["Color1"].default_value = (*c1, 1)
    br.inputs["Color2"].default_value = (*c2, 1)
    br.inputs["Mortar"].default_value = (*mortar, 1)
    br.inputs["Scale"].default_value = scale
    br.inputs["Mortar Size"].default_value = mortar_size
    br.inputs["Brick Width"].default_value = bw
    br.inputs["Row Height"].default_value = rh
    L.new(tc.outputs["Object"], br.inputs["Vector"])
    L.new(br.outputs["Color"], b.inputs["Base Color"])
    _inp(b, ["Roughness"], rough)
    bp = N.new("ShaderNodeBump")
    bp.inputs["Strength"].default_value = bump
    bp.invert = True
    L.new(br.outputs["Fac"], bp.inputs["Height"])
    L.new(bp.outputs["Normal"], b.inputs["Normal"])
    return mat


def mat_wood(name, c1, c2, scale=6.0, rough=0.45, stretch=12.0):
    mat, nt, b = new_mat(name)
    N = nt.nodes; L = nt.links
    tc = N.new("ShaderNodeTexCoord")
    mp = N.new("ShaderNodeMapping")
    mp.inputs["Scale"].default_value = (1.0, 1.0, stretch)
    L.new(tc.outputs["Object"], mp.inputs["Vector"])
    wv = N.new("ShaderNodeTexWave")
    wv.inputs["Scale"].default_value = scale
    wv.inputs["Distortion"].default_value = 6.0
    wv.inputs["Detail"].default_value = 3.0
    L.new(mp.outputs["Vector"], wv.inputs["Vector"])
    ramp = N.new("ShaderNodeValToRGB")
    ramp.color_ramp.elements[0].color = (*c1, 1)
    ramp.color_ramp.elements[1].color = (*c2, 1)
    L.new(wv.outputs["Fac"], ramp.inputs["Fac"])
    L.new(ramp.outputs["Color"], b.inputs["Base Color"])
    _inp(b, ["Roughness"], rough)
    bp = N.new("ShaderNodeBump")
    bp.inputs["Strength"].default_value = 0.08
    L.new(wv.outputs["Fac"], bp.inputs["Height"])
    L.new(bp.outputs["Normal"], b.inputs["Normal"])
    return mat


MAT = {
    "rumput": mat_noise("Rumput_Gajah_Mini", (0.10, 0.24, 0.05), (0.22, 0.38, 0.09), scale=3.0, rough=0.9, bump=0.35),
    "rumput_luar": mat_noise("Rumput_Lahan_Sekitar", (0.16, 0.25, 0.08), (0.27, 0.33, 0.12), scale=1.2, rough=0.95, bump=0.2),
    "aspal": mat_noise("Aspal_Jalan", (0.07, 0.07, 0.075), (0.13, 0.13, 0.135), scale=40.0, rough=0.85, bump=0.25),
    "beton": mat_noise("Beton_Ekspos", (0.48, 0.47, 0.45), (0.60, 0.59, 0.57), scale=6.0, rough=0.8, bump=0.1),
    "plester_putih": mat_noise("Cat_Putih_Tulang", (0.84, 0.81, 0.74), (0.88, 0.86, 0.79), scale=20.0, rough=0.75, bump=0.03),
    "abu_gelap": mat_noise("Cat_Abu_Gelap_Pagar", (0.085, 0.09, 0.095), (0.11, 0.115, 0.12), scale=20.0, rough=0.7, bump=0.04),
    "besi_hitam": mat_basic("Besi_Hollow_Hitam_Doff", (0.025, 0.025, 0.027), rough=0.45, metal=0.7),
    "alu": mat_basic("Kusen_Aluminium_Hitam", (0.04, 0.04, 0.045), rough=0.35, metal=0.85),
    "kaca": mat_basic("Kaca_Tempered", (0.80, 0.88, 0.90), rough=0.02, transmission=1.0),
    "kaca_gelap": mat_basic("Kaca_Jendela_Gelap", (0.05, 0.07, 0.08), rough=0.05, metal=0.4),
    "kayu_merbau": mat_wood("Kayu_Merbau_Pintu", (0.18, 0.08, 0.035), (0.30, 0.15, 0.07)),
    "wpc": mat_wood("Panel_WPC_Kayu", (0.30, 0.17, 0.08), (0.45, 0.28, 0.14), scale=4.0, rough=0.55),
    "grc_kayu": mat_wood("Lisplang_GRC_Motif_Kayu", (0.26, 0.15, 0.07), (0.38, 0.23, 0.11), scale=3.0, rough=0.6),
    "andesit": mat_brick("Batu_Alam_Andesit", (0.22, 0.22, 0.21), (0.32, 0.31, 0.29), (0.12, 0.12, 0.12), scale=3.0, bw=0.6, rh=0.2, bump=0.5),
    "granit": mat_brick("Granit_Tekstur_Outdoor", (0.42, 0.40, 0.37), (0.48, 0.46, 0.42), (0.30, 0.29, 0.27), scale=1.6, bw=0.6, rh=0.6, rough=0.55, bump=0.2, mortar_size=0.006),
    "grassblock": mat_brick("Grass_Block_40x40", (0.50, 0.49, 0.46), (0.45, 0.44, 0.41), (0.14, 0.30, 0.07), scale=2.5, bw=0.4, rh=0.4, rough=0.85, bump=0.4, mortar_size=0.06),
    "paving": mat_brick("Paving_Jalur_Jemur", (0.40, 0.36, 0.32), (0.46, 0.42, 0.37), (0.25, 0.24, 0.22), scale=5.0, bw=0.5, rh=0.25),
    "kerikil": mat_noise("Kerikil_Bioswale", (0.30, 0.29, 0.27), (0.55, 0.53, 0.50), scale=60.0, rough=0.9, bump=0.8),
    "atap": mat_noise("Atap_Metal_Pasir_Abu", (0.10, 0.105, 0.11), (0.14, 0.145, 0.15), scale=30.0, rough=0.55, bump=0.15, metal=0.3),
    "plafon": mat_basic("Plafon_Putih", (0.85, 0.85, 0.83), rough=0.8),
    "lantai_dalam": mat_brick("Lantai_HT_60x60", (0.70, 0.68, 0.64), (0.72, 0.70, 0.66), (0.55, 0.54, 0.52), scale=1.66, bw=0.5, rh=0.5, rough=0.35, bump=0.05, mortar_size=0.004),
    "daun": mat_noise("Daun_Tropis", (0.035, 0.12, 0.025), (0.09, 0.24, 0.05), scale=12.0, rough=0.6, bump=0.6),
    "daun_muda": mat_noise("Daun_Pohon_Buah", (0.06, 0.17, 0.03), (0.16, 0.32, 0.07), scale=14.0, rough=0.6, bump=0.6),
    "batang": mat_noise("Batang_Pohon", (0.12, 0.08, 0.05), (0.22, 0.16, 0.10), scale=25.0, rough=0.9, bump=0.6),
    "tanah": mat_noise("Tanah_Taman", (0.18, 0.12, 0.07), (0.26, 0.18, 0.11), scale=15.0, rough=0.95, bump=0.4),
    "lampu": mat_basic("Lampu_Hangat", (1.0, 0.85, 0.6), rough=0.4, emission=(1.0, 0.72, 0.42), estrength=12.0),
    "lampu_dalam": mat_basic("Lampu_Dalam_Hangat", (1.0, 0.9, 0.7), rough=0.4, emission=(1.0, 0.78, 0.5), estrength=4.0),
    "cat_mobil": mat_basic("Cat_Mobil_Putih_Mutiara", (0.82, 0.82, 0.80), rough=0.25, metal=0.2, coat=1.0),
    "karet": mat_basic("Karet_Ban", (0.02, 0.02, 0.02), rough=0.8),
    "velg": mat_basic("Velg_Alloy", (0.55, 0.56, 0.58), rough=0.25, metal=1.0),
    "tandon": mat_basic("Tandon_Air_Biru", (0.08, 0.22, 0.50), rough=0.35),
    "kain": mat_basic("Kain_Bantal_Abu", (0.30, 0.30, 0.29), rough=0.9),
    "buah_kuning": mat_basic("Buah_Mangga", (0.85, 0.55, 0.08), rough=0.4),
    "buah_merah": mat_basic("Buah_Rambutan_Jambu", (0.70, 0.07, 0.06), rough=0.4),
    "buah_hijau": mat_basic("Buah_Alpukat_Jeruk", (0.30, 0.50, 0.08), rough=0.4),
    "buah_coklat": mat_basic("Buah_Sawo_Kelengkeng", (0.45, 0.30, 0.15), rough=0.6),
    "tembok_tetangga": mat_noise("Tembok_Tetangga_Existing", (0.62, 0.61, 0.58), (0.70, 0.69, 0.66), scale=10.0, rough=0.85, bump=0.05),
    "trotoar": mat_brick("Tutup_Saluran_Beton", (0.55, 0.54, 0.51), (0.52, 0.51, 0.48), (0.30, 0.30, 0.29), scale=1.0, bw=1.0, rh=0.6, rough=0.85, mortar_size=0.01),
}


# ---------------------------------------------------------------- geometri dasar
def link(obj, key):
    COLL[key].objects.link(obj)
    return obj


def box(name, x0, y0, z0, x1, y1, z1, mat, key, bevel=0.0):
    xa, xb = sorted((x0, x1)); ya, yb = sorted((y0, y1)); za, zb = sorted((z0, z1))
    me = bpy.data.meshes.new(name)
    v = [(xa, ya, za), (xb, ya, za), (xb, yb, za), (xa, yb, za), (xa, ya, zb), (xb, ya, zb), (xb, yb, zb), (xa, yb, zb)]
    f = [(0, 3, 2, 1), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)]
    me.from_pydata(v, [], f)
    me.update()
    ob = bpy.data.objects.new(name, me)
    ob.data.materials.append(mat)
    if bevel > 0:
        md = ob.modifiers.new("Bevel", "BEVEL")
        md.width = bevel
        md.segments = 2
        md.limit_method = "ANGLE"
    return link(ob, key)


def prism(name, pts, z0, ztop, mat, key):
    """Prisma dari poligon 2D (CCW) dengan tinggi atas per titik: ztop bisa angka atau fungsi (x, y)."""
    n = len(pts)
    v = [(x, y, z0) for x, y in pts] + [(x, y, ztop(x, y) if callable(ztop) else ztop) for x, y in pts]
    f = [tuple(range(n - 1, -1, -1)), tuple(range(n, 2 * n))]
    for i in range(n):
        j = (i + 1) % n
        f.append((i, j, n + j, n + i))
    me = bpy.data.meshes.new(name)
    me.from_pydata(v, [], f)
    me.update()
    ob = bpy.data.objects.new(name, me)
    ob.data.materials.append(mat)
    return link(ob, key)


def cyl(name, x, y, z0, z1, r, mat, key, verts=24):
    bm = bmesh.new()
    bmesh.ops.create_cone(bm, cap_ends=True, segments=verts, radius1=r, radius2=r, depth=z1 - z0)
    me = bpy.data.meshes.new(name)
    bm.to_mesh(me); bm.free()
    ob = bpy.data.objects.new(name, me)
    ob.location = (x, y, (z0 + z1) / 2)
    ob.data.materials.append(mat)
    for p in me.polygons:
        p.use_smooth = True
    return link(ob, key)


def sphere(name, x, y, z, r, mat, key, sub=2, sx=1.0, sy=1.0, sz=1.0):
    bm = bmesh.new()
    bmesh.ops.create_icosphere(bm, subdivisions=sub, radius=r)
    me = bpy.data.meshes.new(name)
    bm.to_mesh(me); bm.free()
    ob = bpy.data.objects.new(name, me)
    ob.location = (x, y, z)
    ob.scale = (sx, sy, sz)
    ob.data.materials.append(mat)
    for p in me.polygons:
        p.use_smooth = True
    return link(ob, key)


# ================================================================ 01 SITE & LANSKAP
K = "01"
box("Tanah_Sekitar_Utara", -400, 0.0, -0.06, 400, 400, -0.005, MAT["rumput_luar"], K)
box("Tanah_Sekitar_Selatan", -400, -400, -0.12, 400, -12.0, -0.06, MAT["rumput_luar"], K)
box("Kavling_Rumput_16x60", 0, 0.2, -0.05, 16, 60, 0.0, MAT["rumput"], K)
box("Jalan_Lingkungan_Aspal", -150, -9.0, -0.20, 166, -1.0, -0.15, MAT["aspal"], K)
box("Tutup_Saluran_Depan", -150, -1.0, -0.15, 166, 0.0, -0.05, MAT["trotoar"], K)
box("Bahu_Jalan_Seberang", -150, -12.0, -0.15, 166, -9.0, -0.05, MAT["trotoar"], K)
for i in range(-20, 24):
    box(f"Marka_Jalan_{i}", i * 6.0, -5.06, -0.149, i * 6.0 + 3.0, -4.94, -0.148, MAT["plester_putih"], K)
# carport grass block, jalur, teras
cx0, cy0, cx1, cy1 = [m(v) for v in P.CARPORT]
box("Carport_Grass_Block", cx0, 0.2, -0.02, cx1, cy1, 0.03, MAT["grassblock"], K)
box("Jalur_Mobil_Gerbang", m(P.GATE[0]), 0.2, -0.02, m(P.GATE[1]), cy0, 0.025, MAT["grassblock"], K)
for i, (x, y) in enumerate(P.STEP_PED + P.STEP_CARPORT):
    box(f"Batu_Pijak_{i:02d}", m(x) - 0.30, m(y) - 0.22, -0.02, m(x) + 0.30, m(y) + 0.22, 0.04, MAT["granit"], K)
tb = P.TERAS_BELAKANG
box("Teras_Belakang_Granit", m(tb[0]), m(tb[1]), 0.0, m(tb[2]), m(tb[3]), Z0 - 0.05, MAT["granit"], K)
aj = P.AREA_JEMUR
box("Area_Jemur_Paving", m(aj[0]), m(aj[1]), -0.02, m(aj[2]), m(aj[3]), 0.03, MAT["paving"], K)
bs = P.BIOSWALE
box("Bioswale_Kerikil", m(bs[0]), m(bs[1]), -0.10, m(bs[2]), m(bs[3]), 0.005, MAT["kerikil"], K)
for i in range(40):
    sphere(f"Batu_Bioswale_{i:02d}", random.uniform(m(bs[0]) + 0.2, m(bs[2]) - 0.2), random.uniform(m(bs[1]), m(bs[3])),
           0.02, random.uniform(0.08, 0.18), MAT["andesit"], K, sub=1, sz=0.5)
# bedeng tanah di bawah pohon buah
for row, y in enumerate(P.ORCHARD_Y):
    for x in P.ORCHARD_X:
        cyl(f"Bedeng_Pohon_{x}_{y}", m(x), m(y), -0.02, 0.04, 1.0, MAT["tanah"], K, verts=20)
# utilitas
sx, sy = P.SEPTIC
box("Tutup_Bio_Septictank", m(sx) - 0.6, m(sy) - 0.6, -0.02, m(sx) + 0.6, m(sy) + 0.6, 0.06, MAT["beton"], K)
for i, (x, y) in enumerate(P.SUMUR_RESAPAN):
    cyl(f"Tutup_Sumur_Resapan_{i+1}", m(x), m(y), -0.02, 0.06, 0.55, MAT["beton"], K)
for i, (x, y) in enumerate(P.BIOPORI):
    cyl(f"Biopori_{i+1}", m(x), m(y), -0.01, 0.03, 0.08, MAT["beton"], K, verts=12)
bx, by = P.SUMUR_BOR
box("Sumur_Bor_Pompa", m(bx) - 0.3, m(by) - 0.3, 0, m(bx) + 0.3, m(by) + 0.3, 0.5, MAT["beton"], K)
mt = [m(v) for v in P.MENARA_TANDON]
for (lx, ly) in ((mt[0], mt[1]), (mt[2] - 0.2, mt[1]), (mt[0], mt[3] - 0.2), (mt[2] - 0.2, mt[3] - 0.2)):
    box("Kolom_Menara_Tandon", lx, ly, 0, lx + 0.2, ly + 0.2, 7.5, MAT["beton"], K)
for zb in (2.5, 5.0):
    box("Balok_Menara_Tandon", mt[0], mt[1], zb, mt[2], mt[3], zb + 0.2, MAT["beton"], K)
box("Pelat_Menara_Tandon", mt[0] - 0.1, mt[1] - 0.1, 7.35, mt[2] + 0.1, mt[3] + 0.1, 7.5, MAT["beton"], K)
cyl("Tandon_Air_1000L", (mt[0] + mt[2]) / 2, (mt[1] + mt[3]) / 2, 7.5, 8.75, 0.55, MAT["tandon"], K)
# tembok tetangga existing (konteks)
box("Konteks_Tembok_Tetangga_Kiri", -0.15, 0.2, 0, 0.0, 60, 1.6, MAT["tembok_tetangga"], K)
box("Konteks_Tembok_Tetangga_Kanan", 16.0, 0.2, 0, 16.15, 60, 1.6, MAT["tembok_tetangga"], K)
box("Konteks_Tembok_Belakang", -0.15, 60, 0, 16.15, 60.15, 1.6, MAT["tembok_tetangga"], K)

# ================================================================ 02 PAGAR DEPAN 16 m
K = "02"
WT, KT, PT = 1.08, 1.80, 2.00
for x in P.FENCE_PILLARS:
    x0 = 0 if x == 0 else (16.0 - 0.2 if x == 16000 else m(x) - 0.1)
    box(f"Pilar_Pagar_X{x/1000:.2f}", x0, 0.0, 0, x0 + 0.2, 0.2, PT, MAT["andesit"], K)
    box(f"Topi_Pilar_X{x/1000:.2f}", x0 - 0.03, -0.03, PT, x0 + 0.23, 0.23, PT + 0.06, MAT["beton"], K)
    if x in P.LAMP_PILLARS:
        box(f"Lampu_Pilar_X{x/1000:.2f}", x0 + 0.04, 0.04, PT + 0.06, x0 + 0.16, 0.16, PT + 0.20, MAT["besi_hitam"], K)
        box(f"Lampu_Pilar_Cahaya_X{x/1000:.2f}", x0 + 0.05, 0.05, PT + 0.20, x0 + 0.15, 0.15, PT + 0.215, MAT["lampu"], K)
SEGS = [(0.2, 0.95), (5.35, 7.8), (8.0, 10.4), (11.6, 13.65), (13.85, 15.8)]
for i, (a, b) in enumerate(SEGS):
    box(f"Dinding_Bawah_Pagar_{i+1}", a, 0.03, 0, b, 0.17, WT, MAT["abu_gelap"], K)
    box(f"Meja_Beton_Pagar_{i+1}", a, 0.0, WT, b, 0.2, WT + 0.05, MAT["beton"], K)
    box(f"Rel_Atas_Kisi_{i+1}", a, 0.08, KT - 0.04, b, 0.12, KT, MAT["besi_hitam"], K)
    x = a + 0.09
    while x < b - 0.06:
        box(f"Kisi_Hollow_{i+1}", x, 0.08, WT + 0.05, x + 0.04, 0.12, KT - 0.04, MAT["besi_hitam"], K)
        x += 0.13
g0, g1 = m(P.GATE[0]) + 0.1, m(P.GATE[1]) - 0.1
box("Sliding_Gate_Tiang_Kiri", g0, -0.07, 0.08, g0 + 0.06, 0.01, KT, MAT["besi_hitam"], K)
box("Sliding_Gate_Tiang_Kanan", g1 - 0.06, -0.07, 0.08, g1, 0.01, KT, MAT["besi_hitam"], K)
for zz in (0.08, 0.9, KT - 0.06):
    box("Sliding_Gate_Rel", g0, -0.07, zz, g1, 0.01, zz + 0.06, MAT["besi_hitam"], K)
x = g0 + 0.10
while x < g1 - 0.06:
    box("Sliding_Gate_Kisi", x, -0.07, 0.14, x + 0.06, 0.01, KT - 0.06, MAT["besi_hitam"], K)
    x += 0.13
box("Rel_Sliding_Gate", m(P.GATE[0]), -0.1, 0.0, m(P.GATE_PARK[1]), 0.02, 0.02, MAT["besi_hitam"], K)
p0, p1 = m(P.PED[0]) + 0.1, m(P.PED[1]) - 0.1
for zz in (0.05, KT - 0.06):
    box("Pintu_Pedestrian_Rel", p0 + 0.02, 0.06, zz, p1 - 0.02, 0.14, zz + 0.06, MAT["besi_hitam"], K)
x = p0 + 0.06
while x < p1 - 0.04:
    box("Pintu_Pedestrian_Kisi", x, 0.07, 0.05, x + 0.04, 0.13, KT - 0.06, MAT["besi_hitam"], K)
    x += 0.13
box("Parcel_Box", 11.7, -0.06, 0.70, 12.2, 0.17, 1.05, MAT["besi_hitam"], K)
box("Box_kWh_Meter", 12.35, -0.04, 0.45, 12.75, 0.05, 0.95, MAT["plester_putih"], K)
box("Kamera_CAM1", 11.44, 0.06, PT + 0.22, 11.6, 0.2, PT + 0.32, MAT["plester_putih"], K)
box("Pagar_Tanaman_Dalam", 11.8, 0.35, 0, 15.8, 0.85, 0.75, MAT["daun"], K, bevel=0.12)

# ================================================================ 03/04 RUMAH
def openings_on(fl, ax, c, s0, s1):
    out = []
    for (f, k, a_, cc, a, b) in P.OPENINGS:
        if f == fl and a_ == ax and cc == c and min(s0, s1) - 1 <= a and b <= max(s0, s1) + 1:
            w, h, sill = P.KUSEN[k][:3]
            out.append((a, b, sill, sill + h, k))
    return sorted(out)


def wall_floor(fl, key, zbot, ztop_fn, mat_out, mat_in):
    t = P.WALL_T / 2
    for (x1, y1, x2, y2) in P.WALLS[fl]:
        if y1 == y2:  # dinding sejajar X
            ax, c, s0, s1 = "y", y1, min(x1, x2), max(x1, x2)
        else:
            ax, c, s0, s1 = "x", x1, min(y1, y2), max(y1, y2)
        ops = openings_on(fl, ax, c, s0, s1)
        pieces = []  # (a, b, z_lo_rel or None, z_hi_rel or None)
        ext_h = ax == "y" and c in ({0, 8000} if fl == 1 else {P.L2_Y0, 8000})
        cur = s0 - t if ext_h else s0 + t
        for (a, b, sill, head, k) in ops:
            pieces.append((cur, a, None, None))
            if sill > 0:
                pieces.append((a, b, None, sill))
            pieces.append((a, b, head, None))
            cur = b
        pieces.append((cur, s1 + t if ext_h else s1 - t, None, None))
        ext = (fl == 1 and c in (0, 8000) and ax == "y") or (ax == "x" and c in (0, 8000)) or (fl == 2 and ax == "y" and c in (P.L2_Y0, 8000))
        mat = mat_out if ext else mat_in
        for j, (a, b, zl, zh) in enumerate(pieces):
            if b - a < 1:
                continue
            if ax == "y":
                pts = [(hx(a), hy(c - t * 1)), (hx(b), hy(c - t)), (hx(b), hy(c + t)), (hx(a), hy(c + t))]
            else:
                pts = [(hx(c - t), hy(a)), (hx(c + t), hy(a)), (hx(c + t), hy(b)), (hx(c - t), hy(b))]
            z_lo = zbot + (m(zl) if zl is not None else 0.0)
            if zh is not None:
                top = zbot + m(zh)
            else:
                top = ztop_fn
            prism(f"Dinding_L{fl}_{ax}{c}_{j}", pts, z_lo, top, mat, key)
        for (a, b, sill, head, k) in ops:
            kusen(fl, key, ax, c, a, b, zbot + m(sill), zbot + m(head), k)


def kusen(fl, key, ax, c, a, b, z0, z1, k):
    """Kusen aluminium hitam + kaca, atau daun pintu."""
    f = 0.05
    def rect_in_wall(u0, u1, w0, w1, d0, d1, mat, name):
        if ax == "y":
            return box(name, hx(u0), hy(c + d0), w0, hx(u1), hy(c + d1), w1, mat, key)
        return box(name, hx(c + d0), hy(u0), w0, hx(c + d1), hy(u1), w1, mat, key)
    nm = f"Kusen_{k}_L{fl}_{ax}{c}_{a}"
    fm = f * 1000
    rect_in_wall(a, b, z0, z0 + f, -40, 40, MAT["alu"], nm + "_bawah")
    rect_in_wall(a, b, z1 - f, z1, -40, 40, MAT["alu"], nm + "_atas")
    rect_in_wall(a, a + fm, z0, z1, -40, 40, MAT["alu"], nm + "_kiri")
    rect_in_wall(b - fm, b, z0, z1, -40, 40, MAT["alu"], nm + "_kanan")
    if k == "P1":
        rect_in_wall(a + fm, b - fm, z0, z1 - f, -25, 25, MAT["kayu_merbau"], nm + "_daun")
        return
    if k in ("P2", "P3", "P4"):
        rect_in_wall(a + fm, b - fm, z0, z1 - f, -20, 20, MAT["plester_putih"], nm + "_daun")
        return
    if k in ("PG1", "PG2") or (b - a) >= 1500:
        mid = (a + b) / 2
        rect_in_wall(mid - 25, mid + 25, z0, z1, -40, 40, MAT["alu"], nm + "_tengah")
    if k == "J3":
        for zz in (z0 + 0.2, z0 + 0.4):
            rect_in_wall(a, b, zz - 0.01, zz + 0.01, -30, 30, MAT["alu"], nm + "_jalusi")
    rect_in_wall(a + fm, b - fm, z0 + f, z1 - f, -6, 6, MAT["kaca"] if k in ("PG1", "PG2") else MAT["kaca_gelap"], nm + "_kaca")


K = "03"
TOP_L1 = ZL2 - SLAB
# alas rumah (plint) + lantai dalam
box("Plint_Lantai_1", hx(-75), hy(-75), 0, hx(8075), hy(8075), Z0 - 0.02, MAT["beton"], K)
box("Lantai_Dalam_L1", hx(75), hy(75), Z0 - 0.02, hx(7925), hy(7925), Z0, MAT["lantai_dalam"], K)
box("Plint_Batu_Kiri", hx(-90), hy(-95), 0, hx(2700), hy(60), Z0, MAT["andesit"], K)
box("Plint_Batu_Kanan", hx(5300), hy(-95), 0, hx(8090), hy(60), Z0, MAT["andesit"], K)
box("Teras_Foyer", hx(2700), hy(-1200), 0, hx(5300), hy(0), Z0 - 0.03, MAT["granit"], K)
box("Anak_Tangga_Teras", hx(2900), hy(-1500), 0, hx(5100), hy(-1200), 0.18, MAT["granit"], K)
box("Plafon_L1", hx(75), hy(75), Z0 + P.EL_PLAFON_L1, hx(7925), hy(7925), Z0 + P.EL_PLAFON_L1 + 0.01, MAT["plafon"], K)
wall_floor(1, K, Z0, TOP_L1, MAT["plester_putih"], MAT["plester_putih"])
# kolom batu alam di samping pintu utama (fasad)
box("Kolom_Batu_Alam_Fasad", hx(2380), hy(-145), Z0, hx(3380), hy(-70), ZL2 - SLAB, MAT["andesit"], K)
# lampu dalam (biar kaca terlihat hidup)
for i, (lx, ly) in enumerate([(1500, 1500), (4000, 3500), (6500, 3500), (4000, 6500)]):
    L = bpy.data.lights.new(f"Lampu_Dalam_L1_{i}", "POINT")
    L.energy = 60; L.color = (1.0, 0.82, 0.6); L.shadow_soft_size = 0.0
    o = bpy.data.objects.new(f"Lampu_Dalam_L1_{i}", L); o.location = (hx(lx), hy(ly), Z0 + 2.6)
    o.visible_camera = False; o.visible_transmission = False; o.visible_glossy = False
    COLL["03"].objects.link(o)

K = "04"
box("Pelat_Lantai_2_dan_Balkon", hx(-75), hy(-P.CANT), ZL2 - SLAB, hx(8075), hy(8075), ZL2, MAT["plester_putih"], K)
box("Lantai_Dalam_L2", hx(75), hy(P.L2_Y0 + 75), ZL2, hx(7925), hy(7925), ZL2 + 0.01, MAT["lantai_dalam"], K)
box("Lantai_Balkon_Granit", hx(0), hy(-P.CANT), ZL2, hx(8000), hy(P.L2_Y0 - 75), ZL2 + 0.01, MAT["granit"], K)
box("Lisplang_Pelat_Balkon", hx(-20), hy(-P.CANT - 20), ZL2 - SLAB - 0.08, hx(8020), hy(-P.CANT + 60), ZL2 + 0.02, MAT["plester_putih"], K)


def top_l2(x, y):
    yl = (y - m(P.HY)) * 1000.0
    return roof_top(yl) - ROOF_T


wall_floor(2, K, ZL2, top_l2, MAT["plester_putih"], MAT["plester_putih"])
# panel kayu WPC vertikal di fasad lantai 2 (di antara dua PG2)
x = 2550
while x < 4950:
    box("Panel_WPC_Vertikal", hx(x), hy(P.L2_Y0 - 120), ZL2 + 0.05, hx(x + 110), hy(P.L2_Y0 - 75), top_l2(0, hy(P.L2_Y0)) - 0.05, MAT["wpc"], K)
    x += 150
for i, (lx, ly) in enumerate([(5500, 3300), (5500, 6500), (1500, 4000)]):
    L = bpy.data.lights.new(f"Lampu_Dalam_L2_{i}", "POINT")
    L.energy = 45; L.color = (1.0, 0.82, 0.6); L.shadow_soft_size = 0.0
    o = bpy.data.objects.new(f"Lampu_Dalam_L2_{i}", L); o.location = (hx(lx), hy(ly), ZL2 + 2.4)
    o.visible_camera = False; o.visible_transmission = False; o.visible_glossy = False
    COLL["04"].objects.link(o)

# ================================================================ 05 ATAP & BALKON
K = "05"
o = P.ROOF_OVH
yf, yb = P.L2_Y0 - o, 8000 + o
roof_pts = [(hx(-o), hy(yf)), (hx(8000 + o), hy(yf)), (hx(8000 + o), hy(yb)), (hx(-o), hy(yb))]
prism("Atap_Skillion_10deg", roof_pts, 0, lambda X, Y: top_l2(X, Y) + ROOF_T, MAT["atap"], K)
r = bpy.data.objects["Atap_Skillion_10deg"]
for v in r.data.vertices[:4]:
    v.co.z = top_l2(v.co.x, v.co.y)
# lisplang GRC motif kayu keliling
LT = 0.30
zf = roof_top(yf)
box("Lisplang_Depan_GRC", hx(-o - 30), hy(yf - 30), zf - LT, hx(8000 + o + 30), hy(yf), zf + 0.02, MAT["grc_kayu"], K)
zbk = roof_top(yb)
box("Lisplang_Belakang_GRC", hx(-o - 30), hy(yb), zbk - LT, hx(8000 + o + 30), hy(yb + 30), zbk + 0.02, MAT["grc_kayu"], K)
for side, xs in (("Kiri", -o - 30), ("Kanan", 8000 + o)):
    pts = [(hx(xs), hy(yf)), (hx(xs + 30), hy(yf)), (hx(xs + 30), hy(yb)), (hx(xs), hy(yb))]
    lis = prism(f"Lisplang_{side}_GRC", pts, 0, lambda X, Y: top_l2(X, Y) + ROOF_T + 0.02, MAT["grc_kayu"], K)
    for v in lis.data.vertices[:4]:
        v.co.z = top_l2(v.co.x, v.co.y) + ROOF_T - LT
box("Talang_Belakang", hx(-o), hy(yb + 30), zbk - 0.32, hx(8000 + o), hy(yb + 160), zbk - 0.2, MAT["alu"], K)
cyl("Penangkal_Petir_Splitzen", hx(4000), hy(yf + 300), zf, zf + 0.85, 0.012, MAT["velg"], K, verts=8)
# railing balkon: tiang hollow hitam + panel kaca
RH = 1.10
yr = -P.CANT + 60
for xp in range(0, 8001, 1000):
    xa = min(max(xp - 25, 0), 7950)
    box("Railing_Tiang", hx(xa), hy(yr), ZL2, hx(xa + 50), hy(yr + 50), ZL2 + RH, MAT["besi_hitam"], K)
box("Railing_Pegangan_Depan", hx(0), hy(yr - 10), ZL2 + RH, hx(8000), hy(yr + 60), ZL2 + RH + 0.05, MAT["besi_hitam"], K)
box("Railing_Kaca_Depan", hx(25), hy(yr + 20), ZL2 + 0.10, hx(7975), hy(yr + 32), ZL2 + RH - 0.05, MAT["kaca"], K)
for side, xx in (("Kiri", 0), ("Kanan", 7950)):
    box(f"Railing_Pegangan_{side}", hx(xx), hy(yr), ZL2 + RH, hx(xx + 50), hy(P.L2_Y0 - 75), ZL2 + RH + 0.05, MAT["besi_hitam"], K)
    box(f"Railing_Kaca_{side}", hx(xx + 19), hy(yr + 50), ZL2 + 0.10, hx(xx + 31), hy(P.L2_Y0 - 75), ZL2 + RH - 0.05, MAT["kaca"], K)
# kanopi kaca di atas pintu utama
box("Kanopi_Kaca_Pintu_Utama", hx(2700), hy(-1200), Z0 + 2.60, hx(5300), hy(0), Z0 + 2.62, MAT["kaca"], K)
box("Kanopi_Rangka", hx(2700), hy(-1200), Z0 + 2.58, hx(5300), hy(-1160), Z0 + 2.64, MAT["besi_hitam"], K)
box("Lampu_Teras_Foyer", hx(2750), hy(-80), Z0 + 2.20, hx(2850), hy(-10), Z0 + 2.35, MAT["lampu"], K)

# ================================================================ 06 PROPS, POHON, MOBIL
K = "06"


def tree_variant(name, h, r, leaf, n_blobs=6, seed=0):
    rnd = random.Random(seed)
    parts = []
    trunk = cyl(name + "_Batang", 0, 0, 0, h * 0.55, r * 0.09, MAT["batang"], K, verts=10)
    parts.append(trunk)
    for i in range(n_blobs):
        a = rnd.uniform(0, 2 * math.pi); d = rnd.uniform(0, r * 0.45)
        rr = rnd.uniform(r * 0.45, r * 0.7)
        s = sphere(name + f"_Tajuk_{i}", math.cos(a) * d, math.sin(a) * d, h * rnd.uniform(0.62, 0.82), rr, leaf, K, sub=3, sz=0.8)
        md = s.modifiers.new("Displace", "DISPLACE")
        tex = bpy.data.textures.get("Tex_Daun") or bpy.data.textures.new("Tex_Daun", "CLOUDS")
        tex.noise_scale = 0.35
        md.texture = tex; md.strength = rr * 0.35; md.mid_level = 0.5
        parts.append(s)
    return parts


def place_tree(parts, x, y, scale=1.0, rot=0.0, fruit=None, nf=0):
    for p in parts:
        c = p.copy()
        c.hide_render = False
        c.hide_viewport = False
        c.location = (x + p.location.x * scale, y + p.location.y * scale, p.location.z * scale)
        c.scale = (p.scale.x * scale, p.scale.y * scale, p.scale.z * scale)
        c.rotation_euler = (0, 0, rot)
        COLL["06"].objects.link(c)
    if fruit:
        for i in range(nf):
            a = random.uniform(0, 2 * math.pi)
            sphere("Buah", x + math.cos(a) * 1.0 * scale, y + math.sin(a) * 1.0 * scale,
                   random.uniform(1.6, 2.4) * scale, 0.06, fruit, K, sub=1)


VAR = {
    "peneduh": tree_variant("Var_Pohon_Peneduh", 6.5, 2.6, MAT["daun"], 7, 1),
    "buah": tree_variant("Var_Pohon_Buah", 3.6, 1.7, MAT["daun_muda"], 6, 2),
    "perdu": tree_variant("Var_Perdu", 1.4, 0.8, MAT["daun"], 4, 3),
}
# ketapang kencana (pohon hias tajuk bertingkat, batang ramping): fasad tetap terlihat
kk = []
kk.append(cyl("Var_Ketapang_Batang", 0, 0, 0, 4.2, 0.07, MAT["batang"], K, verts=10))
for i, (zz, rr) in enumerate(((2.3, 1.5), (3.1, 1.2), (3.8, 0.85), (4.35, 0.5))):
    t_ = sphere(f"Var_Ketapang_Tajuk_{i}", 0, 0, zz, rr, MAT["daun"], K, sub=3, sz=0.22)
    md = t_.modifiers.new("Displace", "DISPLACE")
    tex = bpy.data.textures.get("Tex_Daun") or bpy.data.textures.new("Tex_Daun", "CLOUDS")
    md.texture = tex; md.strength = 0.25; md.mid_level = 0.5
    kk.append(t_)
VAR["ketapang"] = kk
for parts in VAR.values():
    for p in parts:
        p.hide_render = True; p.hide_viewport = True
for i, (x, y) in enumerate(P.TAMAN_DEPAN_POHON):
    if y < 4000:   # dua pohon dekat pagar: ketapang kencana
        place_tree(VAR["ketapang"], m(x), m(y), scale=0.85, rot=random.uniform(0, 6.28))
    else:          # dua titik di depan fasad: perdu pucuk merah supaya fasad terlihat
        place_tree(VAR["perdu"], m(x), m(y), scale=1.1, rot=random.uniform(0, 6.28))
FRUIT = [MAT["buah_kuning"], MAT["buah_merah"], MAT["buah_hijau"], MAT["buah_hijau"], MAT["buah_coklat"], MAT["buah_merah"], MAT["buah_coklat"]]
for row, y in enumerate(P.ORCHARD_Y):
    for x in P.ORCHARD_X:
        place_tree(VAR["buah"], m(x), m(y), scale=random.uniform(0.85, 1.1), rot=random.uniform(0, 6.28), fruit=FRUIT[row], nf=10)
for (x, y) in ((1.0, 13.5), (1.0, 16.0), (15.0, 13.0), (15.2, 16.5), (3.2, 21.6), (12.8, 21.6), (14.8, 27.0), (1.2, 28.0)):
    place_tree(VAR["perdu"], x, y, scale=random.uniform(0.8, 1.2), rot=random.uniform(0, 6.28))
for (x, y) in ((-6, 37), (-9, 47), (-5, 58), (23, 37), (25, 46), (21, 56), (-14, -31), (4, -32), (24, -31), (-35, 22), (49, 24)):
    place_tree(VAR["peneduh"], x, y, scale=random.uniform(0.9, 1.3), rot=random.uniform(0, 6.28))
# lampu taman bollard
for i, (x, y) in enumerate(P.LAMPU_TAMAN):
    cyl(f"Lampu_Taman_{i+1}", m(x), m(y), 0, 0.55, 0.06, MAT["besi_hitam"], K, verts=12)
    cyl(f"Lampu_Taman_Cahaya_{i+1}", m(x), m(y), 0.55, 0.62, 0.065, MAT["lampu"], K, verts=12)


def car(name, x, y, rot=0.0):
    objs = []
    objs.append(box(name + "_Badan", -0.9, -2.25, 0.32, 0.9, 2.25, 0.95, MAT["cat_mobil"], K, bevel=0.12))
    cab = prism(name + "_Kabin", [(-0.82, -1.1), (0.82, -1.1), (0.82, 1.4), (-0.82, 1.4)], 0.95, lambda X, Y: 1.62 - max(0, (Y - 0.9)) * 0.55 - max(0, (-0.6 - Y)) * 0.7, MAT["kaca_gelap"], K)
    objs.append(cab)
    objs.append(box(name + "_Atap", -0.78, -0.55, 1.58, 0.78, 0.85, 1.64, MAT["cat_mobil"], K, bevel=0.03))
    for (wx, wy) in ((-0.82, -1.45), (0.82, -1.45), (-0.82, 1.45), (0.82, 1.45)):
        t = cyl(name + "_Ban", wx, wy, -0.11, 0.11, 0.33, MAT["karet"], K, verts=20)
        t.rotation_euler = (0, math.radians(90), 0); t.location.z = 0.33
        v = cyl(name + "_Velg", wx * 1.01, wy, -0.112, 0.112, 0.2, MAT["velg"], K, verts=12)
        v.rotation_euler = (0, math.radians(90), 0); v.location.z = 0.33
        objs += [t, v]
    for (lx, ly) in ((-0.65, -2.26), (0.65, -2.26)):
        objs.append(box(name + "_Lampu", lx - 0.18, ly - 0.01, 0.72, lx + 0.18, ly + 0.02, 0.8, MAT["lampu_dalam"], K))
    emp = bpy.data.objects.new(name, None)
    COLL["06"].objects.link(emp)
    for ob in objs:
        ob.parent = emp
    emp.location = (x, y, 0.03); emp.rotation_euler = (0, 0, rot)
    return emp


car("Mobil_MPV_Carport", 2.0, 5.8, math.radians(180))
# perabot teras belakang
for i, (x, y) in enumerate([(5.5, 20.3), (6.5, 20.3), (9.5, 20.3), (10.5, 20.3)]):
    box(f"Kursi_Teras_{i+1}", x - 0.3, y - 0.3, Z0 - 0.05, x + 0.3, y + 0.3, Z0 + 0.38, MAT["wpc"], K, bevel=0.03)
    box(f"Bantal_Kursi_{i+1}", x - 0.27, y - 0.27, Z0 + 0.38, x + 0.27, y + 0.27, Z0 + 0.45, MAT["kain"], K, bevel=0.03)
box("Meja_Teras", 7.4, 19.9, Z0 - 0.05, 8.6, 20.7, Z0 + 0.42, MAT["wpc"], K, bevel=0.02)
# jemuran
for (x, y) in ((12.8, 20.2), (15.2, 20.2), (12.8, 22.8), (15.2, 22.8)):
    cyl("Tiang_Jemuran", x, y, 0, 1.9, 0.025, MAT["velg"], K, verts=8)

# ================================================================ 07 CAHAYA & KAMERA
K = "07"
world = bpy.data.worlds.new("Langit_Sun_Sky")
scene.world = world
try:
    world.use_nodes = True
except Exception:
    pass
wn = world.node_tree.nodes; wl = world.node_tree.links
for n in list(wn):
    wn.remove(n)
sky = wn.new("ShaderNodeTexSky")
items = [e.identifier for e in sky.bl_rna.properties["sky_type"].enum_items]
for want in ("MULTIPLE_SCATTERING", "SINGLE_SCATTERING", "NISHITA", "HOSEK_WILKIE"):
    if want in items:
        sky.sky_type = want
        break
SUN_EL, SUN_AZ = math.radians(32), math.radians(-38)
try:
    sky.sun_disc = False
    sky.sun_elevation = SUN_EL
    sky.sun_rotation = SUN_AZ
    sky.air_density = 1.2
    sky.aerosol_density = 0.7
except Exception:
    pass
bg = wn.new("ShaderNodeBackground")
bg.inputs["Strength"].default_value = 0.28
out = wn.new("ShaderNodeOutputWorld")
wl.new(sky.outputs["Color"], bg.inputs["Color"])
wl.new(bg.outputs["Background"], out.inputs["Surface"])

sun = bpy.data.lights.new("Matahari_Sore", "SUN")
sun.energy = 5.0
sun.angle = math.radians(0.8)
sun.color = (1.0, 0.93, 0.83)
so = bpy.data.objects.new("Matahari_Sore", sun)
so.visible_glossy = False  # cakram matahari terlihat lewat kaca dan tampak seperti lampu
so.visible_transmission = False
so.rotation_euler = (math.radians(90) - SUN_EL, 0, SUN_AZ)
COLL["07"].objects.link(so)


# konteks: massa rumah tetangga sederhana (bukan bagian desain)
for i, (x0_, y0_, x1_, y1_, h_) in enumerate(((-12.5, 22.0, -4.0, 31.0, 5.2), (20.0, 24.0, 28.5, 32.0, 4.2),
                                             (-7.0, -26.0, 5.0, -16.0, 6.8), (11.0, -25.0, 23.0, -16.0, 4.0),
                                             (-30.0, 7.0, -18.0, 16.0, 3.8), (34.0, 8.0, 44.0, 17.0, 6.2))):
    box(f"Konteks_Rumah_Tetangga_{i+1}", x0_, y0_, 0, x1_, y1_, h_, MAT["tembok_tetangga"], "01")
    box(f"Konteks_Atap_Tetangga_{i+1}", x0_ - 0.5, y0_ - 0.5, h_, x1_ + 0.5, y1_ + 0.5, h_ + 0.25, MAT["atap"], "01")


def camera(name, loc, target, lens):
    cd = bpy.data.cameras.new(name)
    cd.lens = lens
    cd.clip_end = 400
    co = bpy.data.objects.new(name, cd)
    co.location = loc
    d = Vector(target) - Vector(loc)
    co.rotation_euler = d.to_track_quat("-Z", "Y").to_euler()
    COLL["07"].objects.link(co)
    return co


camera("CAM_01_Front_Gate_16m_and_Facade", (6.0, -9.5, 2.6), (8.2, 10.0, 3.4), 19)
camera("CAM_02_Aerial_Masterplan_16x60m", (-26.0, -24.0, 46.0), (8.0, 27.0, 0.0), 32)
camera("CAM_03_Modern_House_CloseUp_2F", (13.8, 8.0, 1.6), (7.0, 12.2, 5.0), 20)
camera("CAM_04_Backyard_and_Orchard_View", (14.5, 52.0, 9.0), (6.5, 24.0, 1.8), 28)
scene.camera = bpy.data.objects["CAM_01_Front_Gate_16m_and_Facade"]

# ---------------------------------------------------------------- render
scene.render.engine = "CYCLES"
scene.render.resolution_x = 1920
scene.render.resolution_y = 1080
scene.render.resolution_percentage = 100
scene.cycles.samples = 160
try:
    scene.cycles.use_denoising = True
    scene.cycles.denoiser = "OPENIMAGEDENOISE"
except Exception:
    pass
scene.view_settings.view_transform = "AgX"
for _l in ("AgX - Medium High Contrast", "AgX - Punchy", "AgX - Base Contrast"):
    try:
        scene.view_settings.look = _l
        break
    except Exception:
        pass
print("LOOK", scene.view_settings.look)
scene.view_settings.exposure = 0.0
scene.render.image_settings.file_format = "PNG"

bpy.ops.wm.save_as_mainfile(filepath=OUT, compress=True)
nobj = len(bpy.data.objects)
print(f"SELESAI: {OUT}, objek {nobj}, koleksi {[c.name for c in scene.collection.children]}")
