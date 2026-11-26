# Integra

Integra berasal dari bahasa Latin integrare — menjadikan utuh, mengembalikan ke keadaan yang lengkap.

Repo ini berisi checklist kelengkapan produk dalam enam bagian: shell, landing, onboarding, dashboard, developer-facing, dan lintas-potong. Checklist ini dipakai untuk menilai sebuah produk, mencatat yang sudah ada dan yang belum, lalu mengerjakannya menurut urutan.

## Isi

01. [Shell global](checklist/01-shell-global.md)
02. [Landing / marketing](checklist/02-landing-marketing.md)
03. [Onboarding](checklist/03-onboarding.md)
04. [Dashboard aplikasi](checklist/04-dashboard-aplikasi.md)
05. [Developer-facing](checklist/05-developer-facing.md)
06. [Lintas-potong](checklist/06-lintas-potong.md)

## Ringkasan

| Bagian | Item | Punya | Belum |
|---|---:|---:|---:|
| 01 Shell global | 125 | 6 | 111 |
| 02 Landing / marketing | 160 | 13 | 147 |
| 03 Onboarding | 156 | 1 | 146 |
| 04 Dashboard aplikasi | 211 | 5 | 200 |
| 05 Developer-facing | 164 | 5 | 155 |
| 06 Lintas-potong | 190 | 5 | 184 |
| Total | 1006 | 35 | 943 |

Angka di atas dihitung dari [data/checklist.json](data/checklist.json). Setiap bagian juga memuat urutan pengerjaan.

## Penilaian

Skor satu bagian dihitung dari jumlah item Punya dibagi jumlah item di bagian itu. Skor keseluruhan dihitung dengan cara yang sama dari total 1006 item. Skor per bagian lebih berguna daripada skor total, karena satu bagian yang kosong tidak tertutup oleh bagian lain yang sudah lengkap.

## Untuk siapa

Untuk founder dan product manager yang menilai kesiapan produk sebelum diluncurkan, untuk developer dan designer yang mengerjakan bagian yang belum, dan untuk AI agent yang mengaudit kelengkapan produk secara sistematis.

## Cara pakai

Untuk manusia: pilih satu bagian, bandingkan produk dengan daftar item di bagian itu, lalu kerjakan yang belum menurut urutan.

Untuk AI agent: baca [data/checklist.json](data/checklist.json) terlebih dahulu, lalu baca file checklist yang relevan. Aturan pemakaian ada di [docs/ai-instructions.md](docs/ai-instructions.md).

Istilah yang dipakai dijelaskan di [docs/glossary.md](docs/glossary.md). Panduan lengkap ada di [docs/how-to-use.md](docs/how-to-use.md).

## Dokumen

- [docs/how-to-use.md](docs/how-to-use.md)
- [docs/glossary.md](docs/glossary.md)
- [docs/ai-instructions.md](docs/ai-instructions.md)
- [data/checklist.json](data/checklist.json)
- [ABOUT.md](ABOUT.md)

## Kontribusi

Baca [CONTRIBUTING.md](CONTRIBUTING.md) sebelum menambah atau mengubah item. Periksa duplikat di `data/checklist.json` dan `checklist/*.md`, jaga ejaan tetap sama di kedua tempat.

## Lisensi

[MIT](LICENSE) — © 2026 adiprmx.
