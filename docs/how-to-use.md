# Cara Pakai — Integra

Checklist ini dipakai untuk mengaudit satu produk: apa yang sudah ada, apa yang belum, dan apa yang dikerjakan duluan. Total **1006 item** dalam **6 bagian**:

| No | Bagian |
|----|--------|
| 01 | Shell global |
| 02 | Landing/marketing |
| 03 | Onboarding |
| 04 | Dashboard aplikasi |
| 05 | Developer-facing |
| 06 | Lintas-potong |

Status awal repo ini: **Punya 35, Belum 943**.

## Format hasil

Setiap audit dilaporkan dalam tiga kolom yang sama:

- **Punya** — item sudah ada dan terbukti berfungsi di produk.
- **Belum** — item tidak ada, atau ada tapi tidak berfungsi.
- **Urutan** — prioritas pengerjaan item yang berstatus Belum (1 = paling dulu).

Satu item hanya boleh punya satu status: Punya atau Belum, tidak keduanya. Jangan klaim Punya kalau belum dibuktikan langsung di produk.

## Audit 1 produk dalam 10 menit

### Menit 0–2: Pilih bagian

1. Tentukan bagian yang diaudit (01–06). Satu audit = satu bagian, jangan loncat-loncat.
2. Buka file bagiannya di `checklist/` (misalnya `checklist/01-shell-global.md` untuk bagian 01).
3. Siapkan produk yang diaudit (buka aplikasinya, login kalau perlu).

### Menit 2–7: Centang Punya/Belum per item

1. Baca item satu per satu dari atas ke bawah.
2. Untuk tiap item, buktikan di produk: buka halamannya, klik, coba alurnya.
3. Tandai **Punya** kalau terbukti ada dan berfungsi. Tandai **Belum** kalau tidak ada atau tidak berfungsi.
4. Kalau ragu, tandai **Belum** dan catat alasannya — jangan menebak.
5. Jangan tambah item baru saat mengaudit. Item yang tidak ada di checklist dicatat terpisah untuk diusulkan lewat issue (lihat `docs/ai-instructions.md` dan template issue).

### Menit 7–9: Susun Urutan

1. Ambil semua item berstatus Belum di bagian itu.
2. Urutkan berdasarkan dampak ke pengguna: yang menghalangi pemakaian inti didahulukan.
3. Beri nomor Urutan 1, 2, 3, dan seterusnya. Item Punya tidak masuk Urutan.
4. Kalau dua item sama penting, dahulukan yang lebih cepat dikerjakan.

### Menit 9–10: Laporkan hasil

Tulis hasil dengan format yang sama seperti di checklist:

```text
Bagian: 01 Shell global
Punya: <jumlah>
Belum: <jumlah>
Urutan:
1. <nama item>
2. <nama item>
3. <nama item>
```

Sebut bagian dengan nomornya (01–06), bukan hanya namanya. Sertakan jumlah Punya dan Belum. Simpan laporan di tempat yang disepakati tim — file ini hanya menjelaskan caranya, bukan tempat menyimpan laporan.

## Skor

Skor satu bagian = jumlah **Punya** dibagi jumlah item bagian itu.

Jangan menjumlahkan skor semua bagian menjadi satu angka. Satu bagian kosong tidak boleh tertutup oleh bagian lain yang sudah lengkap.

Contoh: bagian 01 Punya 6 dari 125 item = skor 4,8%. Itu angka yang dipakai untuk memutuskan prioritas, bukan skor total repo.

## Ekspor untuk spreadsheet

```bash
python3 scripts/export.py --format csv > checklist.csv
python3 scripts/export.py --format csv --section 03 > onboarding.csv
python3 scripts/export.py --format json --section 05
```

Status tiap item di ekspor: `punya`, `belum`, atau `tidak-diketahui` (item yang belum masuk daftar Punya maupun Belum).

## Untuk AI agent

AI yang membantu audit wajib mengikuti `docs/ai-instructions.md`. Istilah yang dipakai di checklist dijelaskan di `docs/glossary.md`. Prompt siap tempel ada di `docs/prompt-templates.md`.
