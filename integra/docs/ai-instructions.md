# Instruksi untuk AI Agent

Instruksi ini berlaku untuk setiap AI agent yang membaca, mengaudit, atau mengubah repo ini.

## Sumber kebenaran

1. `data/checklist.json` adalah **sumber mesin** (sumber kebenaran untuk data). Kalau ada perbedaan antara JSON dan file Markdown, JSON yang menang.
2. `checklist/*.md` adalah **sumber manusia** — versi yang dibaca dan dicentang orang.
3. `docs/how-to-use.md` menjelaskan cara audit. `docs/glossary.md` menjelaskan arti tiap istilah.

## Aturan yang tidak boleh dilanggar

- **Jangan karang item baru.** Item hanya yang tercantum di `data/checklist.json` dan `checklist/*.md`.
- **Jangan tambah bagian baru.** Repo ini hanya punya 6 bagian, dan tidak boleh ada bagian 7:
  - 01 Shell global
  - 02 Landing/marketing
  - 03 Onboarding
  - 04 Dashboard aplikasi
  - 05 Developer-facing
  - 06 Lintas-potong
- **Jangan klaim item ada kalau tidak terbukti.** Status Punya hanya boleh diberikan kalau item itu terbukti ada dan berfungsi di produk yang diaudit. Kalau tidak terbukti, statusnya Belum.
- **Jangan ubah angka resmi tanpa bukti.** Angka resmi repo: total 1006 item, Punya 35, Belum 943. Angka ini hanya berubah lewat PR yang disetujui, bukan dari hasil audit sepihak.

## Cara melaporkan hasil audit

1. Laporkan hasil dalam format **Punya/Belum/Urutan** yang sama seperti di checklist.
2. Sebut bagian dengan nomornya (**01–06**), bukan hanya namanya.
3. Satu item hanya boleh punya satu status: Punya atau Belum.
4. Item Punya tidak masuk Urutan. Urutan hanya berisi item Belum, diberi nomor 1, 2, 3, dan seterusnya.
5. Sertakan jumlah Punya dan Belum per bagian yang diaudit.

Contoh format laporan:

```text
Bagian: 01 Shell global
Punya: <jumlah>
Belum: <jumlah>
Urutan:
1. <nama item>
2. <nama item>
3. <nama item>
```

## Cara mengusulkan perubahan

- Item baru diusulkan lewat issue dengan template `new-item.md`.
- Koreksi diusulkan lewat issue dengan template `correction.md`.
- Perubahan kode atau isi checklist dikirim lewat pull request dengan template PR yang tersedia.
- Jangan langsung mengubah `data/checklist.json` atau `checklist/*.md` tanpa persetujuan lewat PR.
