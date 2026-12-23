# Rumah Modern Tropis 2 Lantai di Kavling 16 x 60 m, Studi Kasus Bagaskara Amukti Palapa

*Rumah 114 m² untuk lima orang yang saya hitung di Excel, gambar di AutoCAD, dan modelkan di Blender, dengan RAB Rp 513 sampai 597 juta.*

Oleh [Bagaskara Amukti Palapa](https://mooncrust.my.id/bagaskara) (NIM 261420008) · [mooncrust.my.id](https://mooncrust.my.id) · [GitHub BagaskaraAP-Dev](https://github.com/BagaskaraAP-Dev)

![Pagar depan 16 m dengan sliding gate dan fasad rumah dua lantai di belakangnya](https://rumah-modern-tropis-16x60m.vercel.app/img/tampak-depan.jpg)

*Pagar depan 16 m dan fasad rumah, dilihat dari seberang jalan.*

Saya Bagaskara Amukti Palapa, mahasiswa Teknik Informatika semester 1 di Universitas Bina Darma. Saya suka hal-hal yang berbau infrastruktur, dari jaringan dan server sampai bangunan, jadi di sela kuliah saya mencoba merancang satu rumah lengkap dengan hitungan dan gambarnya. Semua berkasnya saya buka di GitHub lewat akun BagaskaraAP-Dev dan saya pajang di mooncrust.my.id.

Kavling yang saya pakai berukuran 16 x 60 m, luasnya 960 m², tetapi bentuknya memanjang ke belakang. Kalau rumah dibangun selebar kavling, lahan di belakang biasanya terbengkalai. Jadi rumahnya saya buat ringkas, 8 x 8 m dua lantai, lalu sisa lahannya dipakai untuk carport, taman, teras keluarga, dan kebun buah. Anggarannya saya kunci di Rp 500 sampai 600 juta.

## Empat zona dari depan ke belakang

![Pandangan udara seluruh kavling 16 x 60 m](https://rumah-modern-tropis-16x60m.vercel.app/img/masterplan.jpg)

*Masterplan kavling dari udara.*

- Zona A (0 sampai 10 m): pagar depan 16 m, carport dua mobil 5,5 x 6 m dengan grass block, dan taman.
- Zona B (10 sampai 20 m): rumah dua lantai 8 x 8 m dengan lorong samping selebar 4 m di kiri dan kanan.
- Zona C (20 sampai 32 m): teras duduk belakang, area cuci dan jemur, serta menara tandon air.
- Zona D (32 sampai 60 m): 28 pohon buah dengan jarak tanam 4 x 4 m dan bioswale di tengah lahan.

Rumahnya hanya menutup 7,1% lahan, jadi 81,5% sisanya tetap berupa ruang hijau.

## Rumahnya

Lantai 1 seluas 64 m² berisi foyer, kamar tamu, tangga, dapur, pantry, kamar mandi, serta ruang keluarga dan ruang makan tanpa sekat yang membuka ke teras belakang lewat dua pintu geser kaca. Lantai 2 seluas 50 m² mundur 1,75 m dari muka depan, jadi ada balkon di atas teras. Di lantai 2 ada kamar utama, kamar anak, kamar mandi, sudut kerja, ruang linen, dan void tangga.

![Close-up fasad: lisplang, panel kayu WPC, railing kaca, dan kanopi kaca](https://rumah-modern-tropis-16x60m.vercel.app/img/fasad-dekat.jpg)

*Fasad depan dari sudut kanan.*

Atapnya miring satu arah 10° ke belakang. Void tangga sengaja saya pakai sebagai cerobong udara: udara sejuk masuk dari jendela bawah, udara panas naik dan keluar lewat jendela tinggi di atas void. Hasil hitungannya, udara di dalam rumah berganti 14,3 kali per jam walaupun angin sedang tenang.

## Data teknis dalam satu workbook Excel

Workbook-nya berisi 11 sheet dan 1.667 rumus tanpa error. Beberapa angka yang keluar:

- Pondasi footplat 1,0 x 1,0 m di kedalaman 1,5 m, dengan daya dukung tanah 1,35 kg/cm².
- Luas bangunan 114 m² dengan 26 kusen pintu dan jendela.
- Beton 30,55 m³ dan besi 4.522 kg.
- Air bersih 850 liter per hari, ditampung di tandon 1.000 liter setinggi 7,5 m.
- Listrik PLN 3.500 VA dengan beban puncak 3.361 VA dan 8 grup MCB.
- Jaringan fiber optik, switch PoE, mesh Wi-Fi di lantai 2, dan empat kamera CCTV 4 MP dengan rekaman sekitar 44 hari.
- 27 pohon pucuk merah di sepanjang pagar dan 28 pohon buah dari tujuh jenis.
- RAB 15 kelompok pekerjaan dengan jadwal 22 minggu.

Sel input saya beri garis tepi tebal. Kalau jumlah penghuni atau harga satuan diganti, semua sheet ikut menghitung ulang dan kolom status langsung menunjukkan apakah hasilnya masih aman.

## Gambar kerja AutoCAD

![Lembar gambar kerja lengkap berisi enam zona](https://rumah-modern-tropis-16x60m.vercel.app/gambar/00-lembar-penuh.jpg)

*Seluruh gambar kerja dalam satu lembar.*

Semua gambar ada di satu berkas DWG dengan satuan milimeter dan 25 layer: siteplan, denah lantai 1 dan 2, tampak pagar, tampak depan, potongan, denah pondasi, serta skema listrik, data, dan CCTV beserta kop gambar. Setiap bagian juga saya cetak ke PDF A3.

![Denah lantai 1, pagar depan, dan carport](https://rumah-modern-tropis-16x60m.vercel.app/gambar/02-denah-lt1.jpg)

*Denah lantai 1, skala 1:100.*

## Halaman belakang dan kebun buah

![Halaman belakang dan kebun buah dilihat dari atas](https://rumah-modern-tropis-16x60m.vercel.app/img/kebun-belakang.jpg)

*Kebun buah di zona D menghadap ke rumah.*

Model 3D-nya saya buat di Blender dengan skala 1:1 dalam meter dan tujuh koleksi: tapak, pagar, lantai 1, lantai 2, atap dan balkon, properti, serta kamera dan cahaya. Empat render utamanya dibuat dengan Cycles pada resolusi 1920 x 1080.

## Bagian IT-nya: satu data induk

Ini bagian yang paling saya suka sebagai anak informatika. Ukuran rumah, posisi kolom, dan titik lampu saya tulis sekali di satu berkas Python. Script lalu membaca data itu untuk menggambar di AutoCAD dan membangun model di Blender. Kalau satu ukuran berubah, gambar dan model tinggal dibangun ulang dari angka yang sama, jadi Excel, DWG, dan model 3D tidak saling bertentangan. Script-nya ada di folder `sumber/` di repo GitHub BagaskaraAP-Dev.

## RAB tiga skenario

| Skenario | Isi | Total |
|---|---|---|
| Hemat | Struktur inti dan finishing standar | Rp 513.072.500 |
| Ideal | Finishing lengkap, pagar 16 m, CCTV dan smart home | Rp 568.535.200 |
| Maksimal | Skenario ideal ditambah cadangan 5% | Rp 596.961.960 |

Pekerjaan tanah, pondasi, dan beton tidak saya kurangi di skenario mana pun. Penghematan diambil dari hal yang bisa ditingkatkan belakangan: keramik 40 x 40 sebagai ganti granit 60 x 60, kanopi kaca dan parcel box yang ditunda, serta perangkat CCTV yang dibeli belakangan. Kabel dan pipanya tetap dipasang sejak awal supaya dinding tidak perlu dibongkar.

## Catatan

Semua data di studi kasus ini dummy dan dibuat untuk belajar. Klien dan lokasinya tidak mengacu pada proyek nyata. Kalau mau dipakai untuk membangun, data tanah perlu diganti hasil uji sungguhan, lalu hitungannya diperiksa dan disahkan tenaga ahli bersertifikat.

Laporan lengkap, gambar kerja, dan semua berkasnya (Excel, DWG, Blender) bisa dilihat di [rumah16x60.mooncrust.my.id](https://rumah16x60.mooncrust.my.id/) dan di repo GitHub [BagaskaraAP-Dev/Rumah-Modern-Tropis-16x60m](https://github.com/BagaskaraAP-Dev/Rumah-Modern-Tropis-16x60m).

## Tentang penulis

Bagaskara Amukti Palapa adalah mahasiswa Teknik Informatika semester 1 di Universitas Bina Darma (NIM 261420008) yang suka infrastruktur, dari jaringan dan server sampai bangunan. Ia memajang proyeknya di [mooncrust.my.id](https://mooncrust.my.id) dan membuka kode sumbernya di GitHub dengan nama pengguna [BagaskaraAP-Dev](https://github.com/BagaskaraAP-Dev). Proyek sebelumnya: [DED Vila Modern Tropis 1 Lantai](https://dedvila.mooncrust.my.id/). Profil lengkapnya ada di [mooncrust.my.id/bagaskara](https://mooncrust.my.id/bagaskara).

© 2026 Bagaskara Amukti Palapa (NIM 261420008) · [mooncrust.my.id](https://mooncrust.my.id) · [github.com/BagaskaraAP-Dev](https://github.com/BagaskaraAP-Dev)
