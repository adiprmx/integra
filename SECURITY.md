# Keamanan

## Permukaan risiko repo ini

Integra hanya berisi dokumen dan skrip Python standard library. Tidak ada aplikasi berjalan, tidak ada dependency pihak ketiga, tidak ada kredensial.

Yang tetap perlu diperhatikan:

- **Skrip validator dan generator konteks** — dieksekusi di mesin kontributor dan di CI.
- **`.github/workflows/`** — menjalankan perintah shell dengan akses ke repo.
- **Tautan eksternal** — rujukan ke dokumentasi atau situs lain.

## Melaporkan masalah

Untuk temuan yang berdampak nyata (misalnya workflow yang bisa dieksekusi ulang oleh orang luar, atau skrip yang menulis file di luar repo), laporkan secara privat:

1. Gunakan [Private vulnerability reporting](https://github.com/adiprmx/integra/security/advisories/new), atau
2. Hubungi maintainer lewat kontak di profil [@adiprmx](https://github.com/adiprmx).

Jangan membuka issue publik untuk temuan yang belum diperbaiki.

Sertakan: langkah reproduksi, versi commit, dampak yang terlihat, dan saran perbaikan bila ada.

## Yang kami janjikan

| Tahap | Target |
|---|---|
| Konfirmasi laporan diterima | 3 hari kerja |
| Penilaian awal dan dampak | 7 hari kerja |
| Perbaikan atau mitigasi | 30 hari untuk temuan berdampak tinggi |
| Kredit | Atas nama pelapor, kalau diinginkan |

## Di luar ruang lingkup

- Kesalahan konten checklist (item kurang tepat, ejaan) — itu issue biasa, bukan temuan keamanan.
- Masalah pada GitHub itu sendiri.
- Rekayasa sosial terhadap maintainer.

## Versi yang didukung

Hanya branch `main` yang didukung. Repo ini tidak memelihara branch rilis terpisah.
