# Instruksi untuk AI Agent

Instruksi ini berlaku untuk setiap AI agent yang membaca, mengaudit, atau mengubah repo ini. Versi ringkasnya ada di [`AGENTS.md`](../AGENTS.md).

## Sumber kebenaran

| Urutan | File | Peran |
|---|---|---|
| 1 | `data/checklist.json` | **Sumber mesin.** Kalau JSON dan Markdown berbeda, JSON yang menang. |
| 2 | `checklist/*.md` | **Sumber manusia** — versi yang dibaca dan dicentang orang. |
| 3 | `context/integra-context.md` | Ringkasan gabungan, hasil generate. Jangan diedit manual. |
| 4 | `docs/how-to-use.md`, `docs/glossary.md` | Cara audit dan arti istilah. |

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
- **Jangan ubah angka resmi tanpa bukti.** Angka resmi repo: total 1006 item, Punya 35, Belum 943. Angka ini hanya berubah lewat PR yang disetujui dan lolos validator, bukan dari hasil audit sepihak.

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

- Item baru diusulkan lewat issue form **Usulan item baru** (`.github/ISSUE_TEMPLATE/new_item.yml`).
- Koreksi diusulkan lewat issue form **Koreksi item** (`.github/ISSUE_TEMPLATE/correction.yml`).
- Perubahan isi checklist dikirim lewat pull request dengan template PR yang tersedia.
- Jangan langsung mengubah `data/checklist.json` atau `checklist/*.md` tanpa persetujuan lewat PR.

## Perintah verifikasi

```bash
python3 scripts/validate.py                       # struktur, angka README, duplikat, tautan
python3 scripts/build_context.py                  # regenerasi context/integra-context.md
python3 scripts/build_context.py --check          # pastikan konteks masih mutakhir
python3 -m unittest discover -s tests -v          # test skrip
python3 scripts/export.py --format csv --section 03   # ekspor bagian 03
```

Kalau mengubah `data/checklist.json`, jalankan `build_context.py` dan sertakan hasil regenerasinya di PR yang sama.

## Prompt siap tempel

Template prompt per pekerjaan (landing, onboarding, dashboard, developer docs, audit, penilaian kesiapan) ada di [`docs/prompt-templates.md`](prompt-templates.md).
