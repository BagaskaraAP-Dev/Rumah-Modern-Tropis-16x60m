# Simulasi Rumah Modern Tropis 2 Lantai, Kavling 16 x 60 m

Studi kasus perancangan rumah tinggal dua lantai untuk 5 orang di lahan 16 x 60 m (960 m²) dengan anggaran Rp 500 sampai 600 juta. Folder ini berisi data teknis rumah dan RAB (Excel), gambar kerja 2D (AutoCAD), model 3D dan render (Blender), serta laporannya (Word).

Perencana: Bagaskara Amukti Palapa (NIM 261420008), mooncrust.my.id. Semua data adalah data dummy, contoh rumah impian, dan belum disahkan tenaga ahli untuk konstruksi.

## Isi folder

| Berkas | Dibuka dengan | Isi |
|---|---|---|
| `01_Dataset_Teknis_9_Bidang_dan_RAB_Rumah_Modern_16x60m.xlsx` | Excel, WPS Spreadsheets, LibreOffice Calc | 11 sheet berumus: dashboard, tanah, ruang dan kusen, struktur, air, listrik, ventilasi dan AC, jaringan dan CCTV, material dan taman, RAB, kurva S |
| `02_DED_2D_Rumah_Modern_2Lantai_16x60m.dwg` | AutoCAD atau DWG viewer | Satu lembar gambar kerja, satuan mm, 25 layer, 6 zona (Z1 siteplan sampai Z6 MEP dan kop) |
| `02b_Gambar_Kerja_DED_A3_Rumah_Modern_16x60m.pdf` | Pembaca PDF | 9 halaman A3 siap cetak, satu zona gambar per halaman |
| `03_Model_3D_Rumah_Modern_16x60m.blend` | Blender 4.x atau 5.x | Model 1:1 dalam meter, 7 koleksi, 4 kamera |
| `renders/` | Penampil gambar | 4 render 1920 x 1080: gerbang dan fasad, masterplan udara, close-up rumah, halaman belakang dan kebun buah |
| `04_Dokumentasi_Studi_Kasus_Rumah_Modern_16x60m.docx` | Word atau WPS Writer | Laporan lengkap: metode, data teknis, gambar kerja, render, RAB, panduan |

`02_DED_..._16x60m.bak` adalah cadangan otomatis AutoCAD dan tidak perlu dibuka.

## Angka utama

| Item | Nilai |
|---|---|
| Luas bangunan | 114 m² (lantai 1 64 m², lantai 2 50 m²) |
| KDB / RTH | 7,1% / 81,5% |
| Daya dukung tanah izin | 1,35 kg/cm², footplat FP1 1,0 x 1,0 m di −1,50 m |
| Beton / besi | 30,55 m³ / 4.522 kg |
| Air bersih | 850 liter per hari, tandon 1.000 liter di +7,50 m |
| Listrik | PLN 3.500 VA, beban puncak 3.361 VA, 8 grup MCB, grounding 3,07 Ω |
| Ventilasi void | 14,3 pergantian udara per jam |
| CCTV | 4 kamera 4 MP, rekaman sekitar 44 hari (mode gerakan) |
| RAB hemat | Rp 513.072.500 |
| RAB ideal | Rp 568.535.200 |
| RAB maksimal | Rp 596.961.960 |
| Jadwal | 22 minggu |

## Cara cepat mengubah data

- Excel: ubah hanya sel bergaris tepi tebal di sheet `01_DASHBOARD_SIMULASI` atau harga satuan di sheet `10_RAB_DETAIL_500_600JT`. Rumus lain ikut menghitung ulang, dan kolom status menunjukkan apakah hasil masih OK dan RAB masih di rentang Rp 500 sampai 600 juta.
- AutoCAD: ketik `ZOOM` lalu `E` untuk melihat seluruh lembar. Matikan atau nyalakan layer lewat Layer Properties. Untuk mencetak satu zona, pakai `PLOT` dengan pilihan Window.
- Blender: koleksi ada di panel Outliner. Klik kamera di `07_Lighting_Cameras`, arahkan mouse ke viewport, tekan Ctrl + Numpad 0 supaya kamera itu aktif, lalu tekan F12 untuk merender.

Panduan lengkap dengan langkah per aplikasi ada di BAB VII laporan Word.

Hak cipta 2026 Bagaskara Amukti Palapa, mooncrust.my.id.
