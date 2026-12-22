# Rumah Modern Tropis 2 Lantai, Kavling 16 x 60 m

Studi kasus perancangan rumah tinggal 114 m² untuk lima orang di kavling 16 x 60 m, karya Bagaskara Amukti Palapa (NIM 261420008). Isinya data teknis sembilan bidang ilmu di Excel, gambar kerja AutoCAD, model 3D Blender, laporan Word, dan RAB Rp 513 sampai 597 juta.

- Website: https://rumah16x60.mooncrust.my.id
- Artikel: https://rumah16x60.mooncrust.my.id/artikel.html
- Profil perancang: https://mooncrust.my.id/bagaskara

![Pagar depan 16 m dan fasad rumah](blender/renders/01_Front_Gate_16m_and_Facade.png)

## Isi repo

| Folder | Isi |
|---|---|
| `excel/` | Workbook 11 sheet: dashboard, tanah, arsitektur, struktur, plumbing, listrik, fisika bangunan, jaringan dan CCTV, interior dan lanskap, RAB, kurva S |
| `autocad/` | Gambar kerja DWG (satuan mm, 25 layer, enam zona) dan PDF A3 sembilan halaman |
| `gambar-kerja/` | Setiap zona gambar dalam PNG |
| `blender/` | Model 3D skala 1:1 dalam meter (tujuh koleksi) dan empat render 1920 x 1080 |
| `laporan/` | Laporan studi kasus dalam DOCX dan PDF |
| `sumber/` | Script Python yang membangun gambar AutoCAD dan model Blender dari satu data induk (`proyek.py`) |
| `website/` | Halaman statis yang dipasang di rumah16x60.mooncrust.my.id |
| `publikasi/` | Daftar tautan publikasi beserta tangkapan layarnya |

## Angka utama

- Lahan 960 m², luas bangunan 114 m² (lantai 1 64 m², lantai 2 50 m²), KDB 7,1%, ruang terbuka hijau 81,5%.
- Tanah: daya dukung izin 1,35 kg/cm², footplat 1,0 x 1,0 m di kedalaman 1,5 m, muka air tanah 3,2 m.
- Struktur: beton fc' 25 MPa 30,55 m³, besi 4.522 kg, kolom K1 250 x 250 dengan 8D13.
- Air: 850 liter per hari, tandon 1.000 L di +7,50 m, septictank 17,9 m dari sumur bor.
- Listrik: PLN 3.500 VA, beban puncak 3.361 VA, 8 grup MCB, ELCB 30 mA, grounding 3,07 Ω.
- Jaringan: empat kamera CCTV 4 MP dengan rekaman sekitar 44 hari, kabel Cat6 84 m.
- RAB: hemat Rp 513.072.500, ideal Rp 568.535.200, maksimal Rp 596.961.960, jadwal 22 minggu.

## Cara membuka

- Workbook bisa dibuka di Microsoft Excel atau WPS Spreadsheets. Sel input berwarna biru; ubah di sana dan sheet lain ikut menghitung ulang.
- DWG dibuat di AutoCAD 2027. Kalau tidak punya AutoCAD, pakai PDF A3 di folder yang sama.
- Model dibuat di Blender 5.3. Pilih kamera di koleksi `07_Lighting_Cameras`, lalu tekan Ctrl + Numpad 0 untuk melihat dari kamera itu.
- Script di `sumber/` dijalankan dengan Python yang punya pywin32 (untuk AutoCAD) atau lewat `blender --background --python build_scene.py -- <out.blend>`.

## Catatan

Semua data di proyek ini dummy. Klien dan lokasinya tidak mengacu pada proyek nyata. Sebelum dipakai untuk membangun, data tanah perlu diganti hasil sondir sungguhan, lalu struktur, plumbing, dan listrik dihitung ulang dan disahkan tenaga ahli bersertifikat.

## Perancang

Bagaskara Amukti Palapa adalah mahasiswa Universitas Bina Darma dan pegiat IT yang suka infrastruktur, dari jaringan dan server sampai bangunan. Proyek lainnya ada di [mooncrust.my.id](https://mooncrust.my.id) dan [github.com/BagaskaraAP-Dev](https://github.com/BagaskaraAP-Dev), termasuk [DED Vila Modern Tropis 1 Lantai](https://github.com/BagaskaraAP-Dev/DED-Vila-Modern-Tropis).

© 2026 Bagaskara Amukti Palapa. Script di `sumber/` berlisensi MIT. Kit halaman di `website/assets/` memakai lisensi MIT dari Taste Skill (lihat `website/assets/LICENSE-taste-skill.txt`).
