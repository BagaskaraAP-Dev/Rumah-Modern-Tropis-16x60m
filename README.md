# Two-Storey Modern Tropical House, 16 x 60 m Lot / Rumah Modern Tropis 2 Lantai, Kavling 16 x 60 m

[English](#english) · [Bahasa Indonesia](#bahasa-indonesia)

![Front gate 16 m and the house facade / Pagar depan 16 m dan fasad rumah](blender/renders/01_Front_Gate_16m_and_Facade.png)

- Website: https://rumah16x60.mooncrust.my.id
- Article / Artikel: https://rumah16x60.mooncrust.my.id/artikel.html
- Designer / Perancang: [Bagaskara Amukti Palapa](https://mooncrust.my.id/bagaskara) · [mooncrust.my.id](https://mooncrust.my.id) · [github.com/BagaskaraAP-Dev](https://github.com/BagaskaraAP-Dev)

---

## English

A design case study for a 114 m² two-storey house for a family of five on a 16 x 60 m (960 m²) lot, with a budget of IDR 500 to 600 million. It covers the engineering data in Excel, AutoCAD working drawings, a Blender 3D model, a written report, and a bill of quantities with three cost scenarios. Made by Bagaskara Amukti Palapa (student ID 261420008).

All sizes come from one Python data file. The same scripts draw the AutoCAD sheets and build the Blender model, so the spreadsheet, the drawings and the model use the same numbers.

### What is in the repo

| Folder | Contents |
|---|---|
| `excel/` | 11-sheet workbook with 1,667 linked formulas: dashboard, soil and site drainage, rooms and door/window schedule, structural quantities and rebar, water supply and rainwater, electrical load and MCB panel, ventilation and AC sizing, network and CCTV, materials and landscape, bill of quantities (RAB), S-curve and material list |
| `autocad/` | DWG working drawings (millimetres, 25 layers, six zones) and a nine-page A3 PDF |
| `gambar-kerja/` | Each drawing zone as a PNG |
| `blender/` | 1:1 model in metres (seven collections) and four 1920 x 1080 renders |
| `laporan/` | Case study report (Indonesian), DOCX and PDF |
| `sumber/` | Python scripts that build the AutoCAD drawings and the Blender model from one data file (`proyek.py`) |
| `website/` | Static site served at rumah16x60.mooncrust.my.id |
| `publikasi/` | The article (Markdown and HTML) that was posted on the platforms listed below |

### Key numbers

- Lot 960 m², floor area 114 m² (ground floor 64 m², first floor 50 m²), site coverage 7.1%, green open space 81.5%.
- Soil: allowable bearing capacity 1.35 kg/cm², 1.0 x 1.0 m pad footings at 1.5 m depth, groundwater at 3.2 m.
- Structure: fc' 25 MPa concrete 30.55 m³, rebar 4,522 kg, K1 columns 250 x 250 with 8D13.
- Water: 850 litres per day, 1,000 L tank at +7.50 m, septic tank 17.9 m from the borehole.
- Electrical: 3,500 VA supply, 3,361 VA peak load, 8 MCB groups, 30 mA ELCB, 3.07 Ω earthing.
- Network: four 4 MP CCTV cameras with about 44 days of recording, 84 m of Cat6 cable.
- Cost (IDR): economy 513,072,500, ideal 568,535,200, maximum 596,961,960; 22-week schedule.

### How to open

- The workbook opens in Microsoft Excel or WPS Spreadsheets. Input cells have a thick border; change them and the other sheets recalculate.
- The DWG was made in AutoCAD 2027. Without AutoCAD, use the A3 PDF in the same folder.
- The model was made in Blender 5.3. Pick a camera in the `07_Lighting_Cameras` collection and press Ctrl + Numpad 0.
- Scripts in `sumber/` run with Python and pywin32 (for AutoCAD) or with `blender --background --python build_scene.py -- <out.blend>`.

### Note

All data in this project is dummy data for learning. The client and the location are not real. Before anything is built, the soil data must be replaced with a real CPT (sondir) test, and the structure, plumbing and electrical work must be recalculated and approved by certified engineers.

---

## Bahasa Indonesia

Studi kasus perancangan rumah tinggal 114 m² untuk lima orang di kavling 16 x 60 m (960 m²) dengan anggaran Rp 500 sampai 600 juta, karya Bagaskara Amukti Palapa (NIM 261420008). Isinya data teknis rumah di Excel, gambar kerja AutoCAD, model 3D Blender, laporan Word, dan RAB tiga skenario.

Semua ukuran berasal dari satu berkas data Python. Script yang sama menggambar lembar AutoCAD dan membangun model Blender, jadi Excel, gambar, dan model memakai angka yang sama.

### Isi repo

| Folder | Isi |
|---|---|
| `excel/` | Workbook 11 sheet dengan 1.667 rumus yang saling terhubung: dashboard, tanah, ruang dan kusen, struktur, air, listrik, ventilasi dan AC, jaringan dan CCTV, material dan taman, RAB, kurva S |
| `autocad/` | Gambar kerja DWG (satuan mm, 25 layer, enam zona) dan PDF A3 sembilan halaman |
| `gambar-kerja/` | Setiap zona gambar dalam PNG |
| `blender/` | Model 3D skala 1:1 dalam meter (tujuh koleksi) dan empat render 1920 x 1080 |
| `laporan/` | Laporan studi kasus dalam DOCX dan PDF |
| `sumber/` | Script Python yang membangun gambar AutoCAD dan model Blender dari satu data induk (`proyek.py`) |
| `website/` | Halaman statis yang dipasang di rumah16x60.mooncrust.my.id |
| `publikasi/` | Artikel (Markdown dan HTML) yang diterbitkan di platform di bawah |

### Angka utama

- Lahan 960 m², luas bangunan 114 m² (lantai 1 64 m², lantai 2 50 m²), KDB 7,1%, ruang terbuka hijau 81,5%.
- Tanah: daya dukung izin 1,35 kg/cm², footplat 1,0 x 1,0 m di kedalaman 1,5 m, muka air tanah 3,2 m.
- Struktur: beton fc' 25 MPa 30,55 m³, besi 4.522 kg, kolom K1 250 x 250 dengan 8D13.
- Air: 850 liter per hari, tandon 1.000 L di +7,50 m, septictank 17,9 m dari sumur bor.
- Listrik: PLN 3.500 VA, beban puncak 3.361 VA, 8 grup MCB, ELCB 30 mA, grounding 3,07 Ω.
- Jaringan: empat kamera CCTV 4 MP dengan rekaman sekitar 44 hari, kabel Cat6 84 m.
- RAB: hemat Rp 513.072.500, ideal Rp 568.535.200, maksimal Rp 596.961.960, jadwal 22 minggu.

### Cara membuka

- Workbook bisa dibuka di Microsoft Excel atau WPS Spreadsheets. Sel input diberi garis tepi tebal; ubah di sana dan sheet lain ikut menghitung ulang.
- DWG dibuat di AutoCAD 2027. Kalau tidak punya AutoCAD, pakai PDF A3 di folder yang sama.
- Model dibuat di Blender 5.3. Pilih kamera di koleksi `07_Lighting_Cameras`, lalu tekan Ctrl + Numpad 0 untuk melihat dari kamera itu.
- Script di `sumber/` dijalankan dengan Python yang punya pywin32 (untuk AutoCAD) atau lewat `blender --background --python build_scene.py -- <out.blend>`.

### Catatan

Semua data di proyek ini dummy. Klien dan lokasinya tidak mengacu pada proyek nyata. Sebelum dipakai untuk membangun, data tanah perlu diganti hasil sondir sungguhan, lalu struktur, plumbing, dan listrik dihitung ulang dan disahkan tenaga ahli bersertifikat.

---

## Published articles / Artikel yang sudah terbit

- Medium: https://medium.com/@karabagas580/rumah-modern-tropis-2-lantai-di-kavling-16-x-60-m-studi-kasus-bagaskara-amukti-palapa-73ec1352805a
- Substack: https://bagaskaraamuktipalapa.substack.com/p/rumah-modern-tropis-2-lantai-di-kavling
- Blogger: https://bagaskaraamuktipalapa.blogspot.com/2026/12/rumah-modern-tropis-2-lantai-di-kavling.html
- WordPress: https://bagaskaraamuktipalapa.wordpress.com/2026/12/23/rumah-modern-tropis-2-lantai-di-kavling-16-x-60-m-studi-kasus-bagaskara-amukti-palapa/
- Telegraph: https://telegra.ph/Rumah-Modern-Tropis-2-Lantai-di-Kavling-16-x-60-m-Studi-Kasus-Bagaskara-Amukti-Palapa-12-23
- Rentry: https://rentry.co/rumah-tropis-16x60-bagaskara
- Write.as: https://write.as/wn5kmvnwblkqg
- LinkedIn: https://www.linkedin.com/feed/update/urn:li:activity:7541316585672683520/
- X: https://x.com/bagaskaraap07/status/2135551312645509618

---

## About the designer / Tentang perancang

Bagaskara Amukti Palapa is a first-semester Informatics student at Universitas Bina Darma who likes infrastructure, from computer networks and servers to buildings. More projects at [mooncrust.my.id](https://mooncrust.my.id) and [github.com/BagaskaraAP-Dev](https://github.com/BagaskaraAP-Dev), including [DED Vila Modern Tropis 1 Lantai](https://github.com/BagaskaraAP-Dev/DED-Vila-Modern-Tropis).

Bagaskara Amukti Palapa adalah mahasiswa Teknik Informatika semester 1 di Universitas Bina Darma yang suka infrastruktur, dari jaringan dan server sampai bangunan.

© 2026 Bagaskara Amukti Palapa. Scripts in `sumber/` are MIT licensed. The page kit in `website/assets/` uses the MIT licence from Taste Skill (see `website/assets/LICENSE-taste-skill.txt`).
