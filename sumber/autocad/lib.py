# Copyright (C) 2026 Bagaskara Amukti Palapa
# SPDX-License-Identifier: MIT
"""Helper gambar DED rumah 16 x 60 m: koneksi COM ke AutoCAD, primitif, arsir prosedural.

Koordinat dalam mm, langsung koordinat model space (OX = 0).
"""
import math
import random
import time

import pythoncom
import win32com.client

OX = 0.0
BUSY = (-2147418111, -2147417846)

pythoncom.CoInitialize()


def R(fn, tries=2400, delay=0.25):
    # AutoCAD menolak COM selama user sedang pan/zoom/menjalankan perintah:
    # muncul sebagai "call rejected" atau AttributeError <unknown>. Tunggu, ulangi.
    for i in range(tries):
        try:
            return fn()
        except pythoncom.com_error as e:
            if e.hresult in BUSY and i < tries - 1:
                time.sleep(delay)
                continue
            raise
        except AttributeError as e:
            if "<unknown>" in str(e) and i < tries - 1:
                time.sleep(delay)
                continue
            raise


app = R(lambda: win32com.client.GetActiveObject("AutoCAD.Application"))
def _get_doc(name="02_DED_2D_Rumah_Modern_2Lantai_16x60m.dwg"):
    # ActiveDocument kadang gagal ("Failed to get the Document object") saat
    # AutoCAD sedang memproses UI; ambil lewat koleksi Documents lalu aktifkan.
    for _ in range(1200):
        try:
            d = app.ActiveDocument
            if d.Name == name:
                d.ModelSpace
                return d
        except (pythoncom.com_error, AttributeError):
            pass
        try:
            for i in range(app.Documents.Count):
                d = app.Documents.Item(i)
                if d.Name == name:
                    try:
                        d.Activate()
                    except pythoncom.com_error:
                        pass
                    return d
        except (pythoncom.com_error, AttributeError):
            pass
        time.sleep(0.5)
    raise RuntimeError("Drawing aktif tidak bisa diambil")


doc = _get_doc()
ms = R(lambda: doc.ModelSpace)


def P(x, y, z=0.0):
    return win32com.client.VARIANT(pythoncom.VT_ARRAY | pythoncom.VT_R8,
                                   (float(x) + OX, float(y), float(z)))


def _flat(pts):
    out = []
    for x, y in pts:
        out += [float(x) + OX, float(y)]
    return win32com.client.VARIANT(pythoncom.VT_ARRAY | pythoncom.VT_R8, out)


def setp(e, name, value, tries=120):
    """Set properti COM. Objek yang dibuat saat AutoCAD sibuk kadang tanpa type info
    ("can not be set"): bungkus ulang lewat Dispatch lalu coba lagi."""
    for i in range(tries):
        try:
            setattr(e, name, value)
            return e
        except pythoncom.com_error as ex:
            if ex.hresult not in BUSY or i == tries - 1:
                raise
        except AttributeError:
            if i == tries - 1:
                raise
            try:
                e = win32com.client.Dispatch(e._oleobj_)
            except Exception:
                pass
        time.sleep(0.25)
    return e


def item(i, tries=120):
    """ms.Item(i) yang dijamin punya type info (dibungkus ulang bila perlu)."""
    for k in range(tries):
        try:
            e = ms.Item(i)
            e.ObjectName
            return e
        except AttributeError:
            try:
                e = win32com.client.Dispatch(e._oleobj_)
                e.ObjectName
                return e
            except Exception:
                pass
        except pythoncom.com_error as ex:
            if ex.hresult not in BUSY:
                raise
        time.sleep(0.25)
    raise RuntimeError(f"ms.Item({i}) gagal")


def typed(e, probe="Name", tries=120):
    """Pastikan objek COM punya type info: akses satu properti, bungkus ulang bila gagal."""
    for _ in range(tries):
        try:
            getattr(e, probe)
            return e
        except AttributeError:
            try:
                e = win32com.client.Dispatch(e._oleobj_)
            except Exception:
                pass
        except pythoncom.com_error as ex:
            if ex.hresult not in BUSY:
                raise
        time.sleep(0.25)
    return e


def rollback(n):
    """Hapus objek yang ditambahkan setelah ModelSpace berisi n objek."""
    for i in range(count() - 1, n - 1, -1):
        e = item(i)
        R(lambda: e.Delete())


def _lay(e, L):
    return setp(e, "Layer", L)


def count():
    return R(lambda: ms.Count)


def zoom(x1, y1, x2, y2):
    R(lambda: app.ZoomWindow(P(x1, y1), P(x2, y2)))


def refresh():
    # objek baru kadang belum tampil sebelum regen
    try:
        R(lambda: doc.Regen(0))
    except Exception:
        pass


# ---------- primitif ----------

def line(x1, y1, x2, y2, L):
    return _lay(R(lambda: ms.AddLine(P(x1, y1), P(x2, y2))), L)


def pl(pts, L, closed=False):
    e = R(lambda: ms.AddLightWeightPolyline(_flat(pts)))
    if closed:
        e = setp(e, "Closed", True)
    return _lay(e, L)


def rect(x1, y1, x2, y2, L):
    return pl([(x1, y1), (x2, y1), (x2, y2), (x1, y2)], L, True)


def rectc(cx, cy, w, h, L):
    return rect(cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2, L)


def ellipse(cx, cy, rx, ry, L):
    """Elips sejajar sumbu; rx, ry = jari-jari."""
    if rx >= ry:
        v = win32com.client.VARIANT(pythoncom.VT_ARRAY | pythoncom.VT_R8, (float(rx), 0.0, 0.0))
        ratio = ry / rx
    else:
        v = win32com.client.VARIANT(pythoncom.VT_ARRAY | pythoncom.VT_R8, (0.0, float(ry), 0.0))
        ratio = rx / ry
    return _lay(R(lambda: ms.AddEllipse(P(cx, cy), v, ratio)), L)


def circle(cx, cy, r, L):
    return _lay(R(lambda: ms.AddCircle(P(cx, cy), float(r))), L)


def arc(cx, cy, r, a0, a1, L):
    """Busur CCW dari a0 ke a1 (derajat)."""
    return _lay(R(lambda: ms.AddArc(P(cx, cy), float(r),
                                    math.radians(a0), math.radians(a1))), L)


_ALIGN = {"l": 0, "c": 1, "r": 2, "mc": 10, "ml": 9, "mr": 11}


_MAP = {"·": "-", "→": "ke", "–": "-", "—": "-", "Ø": "%%c", "≤": "<=", "≥": ">=", "×": "x", "’": "'", "φ": "phi"}


def clean(s):
    for k, v in _MAP.items():
        s = s.replace(k, v)
    return s


def text(s, x, y, h, L="G-TEKS", rot=0.0, just="l"):
    s = clean(s)
    e = R(lambda: ms.AddText(s, P(x, y), float(h)))
    if just != "l":
        e = setp(e, "Alignment", _ALIGN[just])
        e = setp(e, "TextAlignmentPoint", P(x, y))
    if rot:
        e = setp(e, "Rotation", math.radians(rot))
    return _lay(e, L)


def mtext(s, x, y, w, h, L="G-TEKS"):
    s = clean(s)
    e = R(lambda: ms.AddMText(P(x, y), float(w), s))
    e = setp(e, "Height", float(h))
    return _lay(e, L)


def dimh(x1, x2, yref, yline, L="G-DIMENSI", txt=None):
    """Dimensi horizontal antara x1..x2, titik ukur di yref, garis dimensi di yline."""
    e = _lay(R(lambda: ms.AddDimRotated(P(x1, yref), P(x2, yref),
                                        P((x1 + x2) / 2, yline), 0.0)), L)
    if txt:
        e = setp(e, "TextOverride", txt)
    return e


def dimv(y1, y2, xref, xline, L="G-DIMENSI", txt=None):
    e = _lay(R(lambda: ms.AddDimRotated(P(xref, y1), P(xref, y2),
                                        P(xline, (y1 + y2) / 2), math.pi / 2)), L)
    if txt:
        e = setp(e, "TextOverride", txt)
    return e


_LT = set()


def dashed(e, name="DASHED", s=15.0):
    if name not in _LT:
        try:
            R(lambda: doc.Linetypes.Item(name))
        except pythoncom.com_error:
            R(lambda: doc.Linetypes.Load(name, "acadiso.lin"))
        _LT.add(name)
    e = setp(e, "Linetype", name)
    e = setp(e, "LinetypeScale", s)
    return e


def leader(x1, y1, x2, y2, s, L="G-TEKS", h=150):
    """Penunjuk: titik kecil di objek, garis miring, garis datar, teks."""
    circle(x1, y1, 25, L)
    line(x1, y1, x2, y2, L)
    side = 1 if x2 >= x1 else -1
    line(x2, y2, x2 + side * 300, y2, L)
    text(s, x2 + side * 350, y2 - h / 2, h, L, just="l" if side > 0 else "r")


def section_mark(x, y, lab, L="G-TEKS"):
    circle(x, y, 350, L)
    text(lab, x, y, 240, L, just="mc")


def chain_h(xs, yref, yline, L="G-DIMENSI"):
    for a, b in zip(xs, xs[1:]):
        dimh(a, b, yref, yline, L)


def chain_v(ys, xref, xline, L="G-DIMENSI"):
    for a, b in zip(ys, ys[1:]):
        dimv(a, b, xref, xline, L)


def setup():
    """Gaya teks + dimstyle ukuran mm untuk kanvas puluhan meter."""
    try:
        ts = R(lambda: doc.TextStyles.Item("Standard"))
        ts = setp(ts, "fontFile", "romans.shx")
    except Exception:
        pass
    for k, v in {"DIMTXT": 150.0, "DIMASZ": 120.0, "DIMTSZ": 90.0, "DIMEXO": 100.0,
                 "DIMEXE": 120.0, "DIMGAP": 50.0, "DIMDEC": 0, "DIMLUNIT": 2,
                 "DIMTAD": 1, "DIMJUST": 0, "DIMTIH": 0, "DIMTOH": 0,
                 "DIMSCALE": 1.0, "DIMDLE": 80.0}.items():
        R(lambda: doc.SetVariable(k, v))
    try:
        ds = R(lambda: doc.DimStyles.Item("DED"))
    except Exception:
        ds = R(lambda: doc.DimStyles.Add("DED"))
    R(lambda: ds.CopyFrom(doc))
    setp(doc, "ActiveDimStyle", ds)


# ---------- dinding: union region -> double line bersih ----------

def _var_objs(objs):
    return win32com.client.VARIANT(pythoncom.VT_ARRAY | pythoncom.VT_DISPATCH, list(objs))


def explode_region(reg, L):
    """Region komposit meledak jadi sub-region; ulangi sampai tinggal garis/busur."""
    out = []
    stack = [reg]
    while stack:
        r = stack.pop()
        for p in R(lambda: r.Explode()):
            if R(lambda: p.ObjectName) == "AcDbRegion":
                stack.append(p)
            else:
                _lay(p, L); out.append(p)
        R(lambda: r.Delete())
    return out


def walls(segs, openings, L="A-DINDING", t=150.0):
    """segs: garis as (x1,y1,x2,y2) ortogonal. openings: rect (x1,y1,x2,y2) dipotong.
    Hasil: outline dinding bersih di persimpangan (Boolean union region)."""
    h = t / 2
    tmp = []
    for x1, y1, x2, y2 in segs:
        xa, xb = sorted((x1, x2)); ya, yb = sorted((y1, y2))
        tmp.append(rect(xa - h, ya - h, xb + h, yb + h, "0"))
    cut = [rect(*o, "0") for o in openings]
    try:
        regs = list(R(lambda: ms.AddRegion(_var_objs(tmp))))
        base = regs[0]
        for r in regs[1:]:
            R(lambda: base.Boolean(0, r))
        if cut:
            cregs = list(R(lambda: ms.AddRegion(_var_objs(cut))))
            for r in cregs:
                R(lambda: base.Boolean(2, r))
        parts = explode_region(base, L)
        for e in tmp + cut:
            R(lambda: e.Delete())
        return parts
    except pythoncom.com_error:
        for e in cut:
            R(lambda: e.Delete())
        for e in tmp:
            _lay(e, L)
        return tmp


# ---------- kusen ----------

def door(hx, hy, w, a_closed, a_open, L="A-KUSEN"):
    """Daun pintu double-line 40 mm + busur 90 derajat berpusat di engsel."""
    ac, ao = math.radians(a_closed), math.radians(a_open)
    ox, oy = hx + w * math.cos(ao), hy + w * math.sin(ao)
    tx, ty = 40 * math.cos(ac), 40 * math.sin(ac)
    pl([(hx, hy), (ox, oy), (ox + tx, oy + ty), (hx + tx, hy + ty)], L, True)
    if (a_open - a_closed) % 360 == 90:
        arc(hx, hy, w, a_closed, a_open, L)
    else:
        arc(hx, hy, w, a_open, a_closed, L)


def win_h(x1, x2, yc, L="A-KUSEN", t=150):
    h = t / 2
    for dy in (h, -h, 20, -20):
        line(x1, yc + dy, x2, yc + dy, L)
    line(x1, yc - h, x1, yc + h, L); line(x2, yc - h, x2, yc + h, L)


def win_v(y1, y2, xc, L="A-KUSEN", t=150):
    h = t / 2
    for dx in (h, -h, 20, -20):
        line(xc + dx, y1, xc + dx, y2, L)
    line(xc - h, y1, xc + h, y1, L); line(xc - h, y2, xc + h, y2, L)


# ---------- arsir prosedural ----------

def _clip(px, py, dx, dy, x1, y1, x2, y2):
    t0, t1 = -1e9, 1e9
    for p, d, lo, hi in ((px, dx, x1, x2), (py, dy, y1, y2)):
        if abs(d) < 1e-12:
            if p < lo or p > hi:
                return None
            continue
        a, b = (lo - p) / d, (hi - p) / d
        if a > b:
            a, b = b, a
        t0, t1 = max(t0, a), min(t1, b)
    if t1 - t0 < 1e-6:
        return None
    return (px + dx * t0, py + dy * t0, px + dx * t1, py + dy * t1)


def hatch(x1, y1, x2, y2, s, L, ang=45.0):
    a = math.radians(ang)
    dx, dy = math.cos(a), math.sin(a)
    nx, ny = -dy, dx
    cs = [nx * x + ny * y for x, y in ((x1, y1), (x2, y1), (x2, y2), (x1, y2))]
    c = math.ceil(min(cs) / s) * s
    n = 0
    while c <= max(cs):
        seg = _clip(nx * c, ny * c, dx, dy, x1, y1, x2, y2)
        if seg:
            line(*seg, L); n += 1
        c += s
    return n


def grid(x1, y1, x2, y2, step, L="A-ARSIR"):
    x = x1 + step
    while x < x2 - 1:
        line(x, y1, x, y2, L); x += step
    y = y1 + step
    while y < y2 - 1:
        line(x1, y, x2, y, L); y += step


def boards(x1, y1, x2, y2, step, L="A-ARSIR", vertical=False):
    if vertical:
        x = x1 + step
        while x < x2 - 1:
            line(x, y1, x, y2, L); x += step
    else:
        y = y1 + step
        while y < y2 - 1:
            line(x1, y, x2, y, L); y += step


def waves(x1, y1, x2, y2, L="L-LANSKAP", dx=500, dy=350, r=90):
    y = y1 + dy / 2
    row = 0
    while y < y2:
        x = x1 + (dx / 2 if row % 2 else dx / 4)
        while x + 2 * r < x2:
            arc(x, y, r, 20, 160, L); x += dx
        y += dy; row += 1


def stone(x1, y1, x2, y2, L="A-ARSIR", seed=7, hmin=120, hmax=220, wmin=250, wmax=600):
    """Batu alam susun sirih: baris tinggi acak, sambungan tegak selang-seling."""
    rnd = random.Random(seed)
    y = y1
    while y < y2 - 1:
        h = min(rnd.uniform(hmin, hmax), y2 - y)
        if y > y1:
            line(x1, y, x2, y, L)
        x = x1 + rnd.uniform(0, wmax / 2)
        while x < x2 - 40:
            line(x, y, x, y + h, L)
            x += rnd.uniform(wmin, wmax)
        y += h


def soil(x1, y1, x2, y2, L="S-TANAH", s=300):
    """Pola tanah (EARTH): kelompok 3 garis pendek bergantian arah."""
    j = 0
    y = y1 + s / 2
    while y < y2:
        x = x1 + s / 2
        i = 0
        while x < x2:
            hlen = s * 0.3
            for k in (-1, 0, 1):
                o = k * s * 0.12
                if (i + j) % 2 == 0:
                    line(x - hlen, y + o, x + hlen, y + o, L)
                else:
                    line(x + o, y - hlen, x + o, y + hlen, L)
            x += s; i += 1
        y += s; j += 1


def bubble(x, y, label, r=350, L="A-GRID"):
    circle(x, y, r, L)
    text(label, x, y, 240, L, just="mc")


def tree(cx, cy, r, L="L-POHON", spokes=10):
    circle(cx, cy, r, L); circle(cx, cy, r * 0.6, L); circle(cx, cy, 60, L)
    for k in range(spokes):
        a = 2 * math.pi * k / spokes
        line(cx + 60 * math.cos(a), cy + 60 * math.sin(a),
             cx + r * math.cos(a), cy + r * math.sin(a), L)


def elev(x, y, label, L="G-TEKS"):
    """Simbol elevasi denah: lingkaran kecil berkuadran + teks."""
    circle(x, y, 90, L)
    line(x - 130, y, x + 130, y, L); line(x, y - 130, x, y + 130, L)
    text(label, x + 160, y + 20, 140, L)


def elev_flag(x, y, label, L="G-TEKS", side=1):
    """Bendera elevasi tampak/potongan: segitiga + garis + teks."""
    pl([(x, y), (x - 110, y + 160), (x + 110, y + 160)], L, True)
    line(x, y, x + side * 900, y, L)
    text(label, x + side * 160 if side > 0 else x - 900, y + 220, 140, L)


def arrow(x1, y1, x2, y2, L, head=200):
    line(x1, y1, x2, y2, L)
    a = math.atan2(y2 - y1, x2 - x1)
    for s in (2.6, -2.6):
        line(x2, y2, x2 + head * math.cos(a + s), y2 + head * math.sin(a + s), L)


def zone_title(x, y, title, scale, w=9000, h=380):
    """Judul gambar: teks besar, garis ganda di bawahnya, skala di bawah garis."""
    text(title, x, y, h)
    line(x, y - 130, x + w, y - 130, "G-TEKS")
    line(x, y - 190, x + w, y - 190, "G-TEKS")
    text(scale, x, y - 480, 180)


def center_lt(e, s=10.0):
    return dashed(e, "CENTER", s)


def hidden_lt(e, s=8.0):
    return dashed(e, "HIDDEN", s)


def dash(e, s=10.0):
    return dashed(e, "DASHED", s)


def north(x, y, r=900, L="G-TEKS"):
    circle(x, y, r, L)
    pl([(x, y + r * 1.05), (x - r * 0.38, y - r * 0.6), (x, y - r * 0.3)], L, True)
    pl([(x, y + r * 1.05), (x + r * 0.38, y - r * 0.6), (x, y - r * 0.3)], L, True)
    text("U", x, y + r * 1.35, 300, L, just="c")


def car(cx, cy, w=1800, l=4500, L="A-PERABOT"):
    """Mobil tampak atas menghadap +Y."""
    x1, y1, x2, y2 = cx - w / 2, cy - l / 2, cx + w / 2, cy + l / 2
    pl([(x1 + 150, y1), (x2 - 150, y1), (x2, y1 + 250), (x2, y2 - 350), (x2 - 200, y2),
        (x1 + 200, y2), (x1, y2 - 350), (x1, y1 + 250)], L, True)
    rect(x1 + 150, cy + 300, x2 - 150, cy + 1250, L)
    rect(x1 + 150, cy - 1500, x2 - 150, cy - 800, L)


def sliding(x1, x2, yc, L="A-KUSEN"):
    """Pintu geser kaca 2 panel di dinding horizontal."""
    xm = (x1 + x2) / 2
    rect(x1, yc - 40, xm + 50, yc, L)
    rect(xm - 50, yc, x2, yc + 40, L)
    line(x1, yc - 75, x1, yc + 75, L); line(x2, yc - 75, x2, yc + 75, L)


def clear_doc_check():
    return count()
