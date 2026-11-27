# Kontribusi

English: [`CONTRIBUTING.md`](../../CONTRIBUTING.md)

Terima kasih sudah mampir. Repo ini tumbuh dari koreksi kecil: satu item yang lebih jelas, satu duplikat yang dibuang, satu ejaan yang disamakan antara dua file. Semuanya berarti.

Baca [`CODE_OF_CONDUCT.md`](CODE_OF_CONDUCT.md) lebih dulu.

## Yang bisa dikerjakan

| Jenis | Label | Cocok untuk |
|---|---|---|
| Typo, ejaan, istilah | `good first issue` | Kontributor pertama |
| Item duplikat antar bagian | `good first issue` | Kontributor pertama |
| Item baru di bagian yang ada | `enhancement` | Yang paham area produknya |
| Perbaikan dokumen atau skrip | `documentation`, `tooling` | Developer |
| Bug validator atau CI | `bug` | Developer |

Tidak ada bagian ketujuh. Selamanya.

## Aturan item

1. **Satu baris, satu item.** Satu konsep per item, jangan gabung dua fitur.
2. **Cek duplikat di dua tempat** — `data/checklist.json` dan `checklist/*.md`. Cari ejaan persis dan ejaan yang mirip (`user menu` vs `user navigation`).
3. **Jangan tambah yang sudah ada**, termasuk konsep sama di bagian lain dengan konteks identik.
4. **Ikuti gaya ejaan** item sekitarnya: huruf kecil, istilah teknis tetap bahasa Inggris.
5. **JSON dan Markdown harus identik karakter per karakter** untuk item yang sama.

Diterima:

```text
webhook delivery log
```

Ditolak:

```text
Webhook log dan UI retry manual sekaligus
```

Alasannya: dua konsep, huruf besar di awal, cakupan kabur.

## Alur pull request

```bash
# 1. fork, lalu clone
git clone https://github.com/<username>/integra && cd integra

# 2. branch dari main
git checkout -b fix/duplikat-breadcrumb-bagian-01

# 3. ubah dua tempat
#    checklist/*.md  DAN  data/checklist.json

# 4. verifikasi sebelum push
python3 scripts/validate.py

# 5. kalau mengubah data/checklist.json, regenerasi konteks
python3 scripts/build_context.py

# 6. commit dan push
git commit -am "fix: buang duplikat breadcrumb di bagian 01"
git push origin fix/duplikat-breadcrumb-bagian-01
```

Lalu buka pull request ke `main`. Satu topik per PR.

## Format commit

Conventional Commits, bahasa Indonesia atau Inggris keduanya boleh:

```text
feat: tambah item webhook bulk retry di bagian 05
fix: samakan ejaan command palette antara JSON dan Markdown
docs: perjelas skor bagian di how-to-use
chore: perbarui workflow validate
```

## Yang diperiksa CI

`python3 scripts/validate.py` berjalan di setiap pull request. Ini menggagalkan build:

- JSON tidak valid, atau struktur bagian berubah.
- Jumlah item, Have, atau Missing tidak sama dengan tabel README.
- Item duplikat dalam satu bagian.
- File `checklist/*.md` hilang, atau jumlah bagian bukan enam.

Ini hanya peringatan, tidak menggagalkan:

- Entri Have atau Missing yang tidak cocok persis dengan teks item (sebagian data memakai label lebih pendek).
- Sisa penanda `**` di dalam entri Have atau Missing.

Peringatan itu pekerjaan, bukan gangguan. Perbaikan yang terlihat pengguna sangat diterima.

## Review

- Satu approval maintainer cukup untuk perubahan dokumen.
- Perubahan data butuh dua hal: validator lulus dan alasan yang jelas.
- Kalau ragu, maintainer memutuskan dengan dua aturan: satu konsep satu item, dan `Have` butuh bukti.

## Lisensi kontribusi

Dengan mengirim kontribusi, kamu setuju kontribusimu dilisensikan di bawah [MIT](../../LICENSE).
