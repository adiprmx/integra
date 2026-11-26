# Contributing

Terima kasih mau berkontribusi. Repo ini tumbuh dari koreksi kecil: satu item yang lebih jelas, satu duplikat yang dibuang, satu ejaan yang disamakan. Semua itu berarti.

Baca dulu [`CODE_OF_CONDUCT.md`](CODE_OF_CONDUCT.md).

## Yang bisa dikerjakan

| Jenis | Label | Cocok untuk |
|---|---|---|
| Ejaan, typo, konsistensi istilah | `good first issue` | Kontributor pertama |
| Duplikat item antar bagian | `good first issue` | Kontributor pertama |
| Item baru untuk bagian yang sudah ada | `enhancement` | Yang paham produknya |
| Perbaikan dokumen atau skrip | `documentation`, `tooling` | Developer |
| Laporan bug pada validator/CI | `bug` | Developer |

Tidak ada bagian ke-7. Repo ini selalu 6 bagian.

## Aturan item

1. **Satu baris, satu item.** Satu konsep per item, jangan gabung dua fitur.
2. **Cek duplikat dua tempat** — `data/checklist.json` dan `checklist/*.md`. Cari ejaan yang sama dan ejaan yang mirip (`user menu` vs `menu pengguna`).
3. **Jangan tambah kalau sudah ada**, termasuk kalau ada di bagian lain dengan konteks sama.
4. **Ejaan konsisten** dengan item lain di bagian itu: huruf kecil, istilah teknis dalam bahasa Inggris asli.
5. **Ejaan di JSON harus identik** dengan di Markdown — karakter per karakter.

Contoh yang baik:

```text
webhook delivery log
```

Contoh yang ditolak:

```text
Webhook log dan retry manual sekaligus di UI
```

Alasannya: dua konsep dalam satu item, huruf besar di awal, dan bercampur bahasa tanpa alasan.

## Alur pull request

```bash
# 1. fork lalu clone
git clone https://github.com/<username>/integra && cd integra

# 2. branch baru dari main
git checkout -b fix/duplikat-01-shell-global

# 3. ubah dua tempat sekaligus
#    checklist/*.md  DAN  data/checklist.json

# 4. verifikasi sebelum push
python3 scripts/validate.py

# 5. kalau mengubah data/checklist.json, regenerasi konteks
python3 scripts/build_context.py

# 6. commit dan push
git commit -am "fix: buang duplikat breadcrumb di 01 shell global"
git push origin fix/duplikat-01-shell-global
```

Lalu buka pull request ke `main`. Satu PR untuk satu topik.

## Format commit

Conventional Commits, pesan dalam bahasa Indonesia:

```text
feat: tambah item webhook bulk retry di 05
fix: samakan ejaan command palette antara JSON dan Markdown
docs: perjelas cara hitung skor di how-to-use
chore: perbarui workflow validate
```

## Yang diperiksa otomatis

CI menjalankan `python3 scripts/validate.py` pada setiap pull request. Yang digagalkan:

- JSON tidak valid atau struktur bagian berubah.
- Jumlah item per bagian tidak sama dengan tabel di README.
- Item duplikat dalam satu bagian.
- File `checklist/*.md` hilang atau jumlah bagian bukan 6.

Peringatan (tidak menggagalkan CI) dikeluarkan untuk item `Punya`/`Belum` yang tidak ditemukan persis di daftar item. Anggap peringatan sebagai pekerjaan rumah, bukan gangguan.

## Review

- Satu approval dari maintainer cukup untuk perubahan dokumen.
- Perubahan `data/checklist.json` butuh dua hal: validator lulus dan alasan yang jelas.
- Kalau diskusi panjang, maintainer memutuskan berdasarkan prinsip: satu konsep = satu item, dan status `Punya` butuh bukti.

## Lisensi kontribusi

Dengan mengirim kontribusi, kamu menyetujui kontribusimu dilisensikan di bawah [MIT](LICENSE).
