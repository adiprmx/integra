# Contributing — Integra

Terima kasih mau berkontribusi. Aturan di bawah ini menjaga checklist tetap rapi, konsisten, dan bebas duplikat.

## Cara tambah item baru tanpa duplikat

1. **Cek dulu di `data/checklist.json` DAN di `checklist/*.md`.** Cari dua hal:
   - ejaan yang **sama / persis**, dan
   - ejaan yang **mirip** (beda kata tapi maksudnya sama, mis. `user menu` vs `menu pengguna`).
2. **Jangan tambah kalau sudah ada** — termasuk kalau item itu sudah ada di **bagian lain dengan konteks yang sama**. Satu konsep = satu item, di satu bagian yang paling pas.
3. Kalau item yang mirip sudah ada tapi konteksnya beda (mis. `search` di shell global vs `search` di dashboard), sebutkan perbedaannya dengan jelas di pull request.
4. Kalau ragu apakah sesuatu itu duplikat atau bukan, ajukan issue dulu daripada langsung menambah.

## Format item baru

- **Satu baris, satu item.** Tiap item ditulis sekali, dalam satu baris daftar.
- **Ejaan konsisten.** Ikuti ejaan dan gaya penulisan item yang sudah ada di bagian itu (huruf kecil, istilah teknis dalam bahasa Inggris asli).
- **Pemisah:** item di daftar item dipisah dengan `·`; item di daftar **Belum** dipisah dengan koma (`,`).
- **Bahasa:** Bahasa Indonesia, dengan istilah teknis dalam bahasa Inggris asli (mis. `command palette`, `breadcrumb`, `webhook`, `dashboard`). Jangan menerjemahkan istilah teknis yang sudah umum dipakai.
- **Satu konsep per item.** Jangan menggabungkan dua fitur yang berbeda dalam satu item.

## Cara update JSON

- `data/checklist.json` adalah sumber kebenaran terstruktur — setiap perubahan di file `.md` **wajib** tercermin di JSON, dan sebaliknya.
- **Ejaan item di JSON harus sama persis dengan di file `.md`** — karakter per karakter, termasuk huruf besar/kecil, tanda baca, dan spasi.
- Tambahkan item baru ke array yang benar: `items` (semua item bagian itu), lalu ke `have` (kalau sudah Punya) atau `missing` (kalau masih Belum). Perbarui `order` hanya kalau urutan prioritas ikut berubah.
- Setelah mengubah JSON, pastikan file tetap valid JSON (mis. jalankan `python3 -m json.tool data/checklist.json > /dev/null`).

## Cara ajukan pull request / issue

### Pull request

1. Fork repo ini, buat branch baru dari `main`.
2. Ubah **dua tempat sekaligus**: file `checklist/*.md` yang relevan DAN `data/checklist.json`.
3. Di deskripsi pull request, tulis: item apa yang ditambah/diubah, di bagian mana, dan hasil cek duplikatmu.
4. Satu pull request untuk satu topik — jangan campur banyak perubahan yang tidak berhubungan.

### Issue

- **Usulan item baru:** tulis nama item, bagian yang diusulkan, dan kenapa item itu belum tercakup.
- **Koreksi / duplikat:** tulis item yang bermasalah, file dan barisnya, dan ejaan yang diusulkan.
- **Pertanyaan:** pakai issue juga — sertakan konteks yang cukup supaya bisa dijawab tanpa bolak-balik.

## Lisensi

Dengan berkontribusi, kamu menyetujui bahwa kontribusimu dilisensikan di bawah [lisensi MIT](LICENSE) repo ini.
