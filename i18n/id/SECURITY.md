# Keamanan

English: [`SECURITY.md`](../../SECURITY.md)

## Permukaan risiko

Repo ini berisi dokumen dan skrip Python standard library. Tidak ada aplikasi berjalan, tidak ada dependency pihak ketiga, tidak ada kredensial.

Yang tetap perlu diperhatikan:

- **Skrip** — `scripts/audit.py`, `validate.py`, `build_context.py`, `export.py` dieksekusi di mesin kontributor dan di CI.
- **`.github/workflows/`** — menjalankan perintah shell dengan akses repo.
- **Tautan eksternal** — rujukan di dokumentasi.

## Melaporkan

Untuk temuan berdampak nyata (workflow yang bisa dipicu ulang orang luar, skrip yang menulis di luar repo, masalah supply chain):

1. Gunakan [private vulnerability reporting](https://github.com/adiprmx/integra/security/advisories/new), atau
2. Hubungi maintainer lewat kontak di profil [@adiprmx](https://github.com/adiprmx).

Jangan membuka issue publik untuk temuan yang belum diperbaiki.

Sertakan: langkah reproduksi, hash commit, dampak yang terlihat, dan saran perbaikan bila ada.

## Yang kami janjikan

| Tahap | Target |
|---|---|
| Laporan dikonfirmasi | 3 hari kerja |
| Penilaian awal | 7 hari kerja |
| Perbaikan atau mitigasi | 30 hari untuk dampak tinggi |
| Kredit | Atas namamu, bila diminta |

## Di luar cakupan

- Kesalahan isi checklist (item kurang tepat, typo) — itu issue biasa.
- Bug pada GitHub itu sendiri.
- Rekayasa sosial terhadap maintainer.

## Versi yang didukung

Hanya `main`. Repo ini tidak memelihara branch rilis.
