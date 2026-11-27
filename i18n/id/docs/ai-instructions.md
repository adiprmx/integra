# Instruksi untuk AI agent

English: [`docs/ai-instructions.md`](../../../docs/ai-instructions.md)

Aturan ini berlaku untuk setiap AI agent yang membaca, mengaudit, atau mengubah repo ini. Versi ringkas ada di [`AGENTS.md`](../../../AGENTS.md).

## Sumber kebenaran

| Prioritas | File | Peran |
|---|---|---|
| 1 | `data/checklist.json` | Sumber mesin. Kalau JSON dan Markdown berbeda, JSON menang. |
| 2 | `checklist/*.md` | Sumber manusia: versi yang dibaca dan dicentang orang. |
| 3 | `context/integra-context.md` | Konteks gabungan, hasil generate. Jangan diedit manual. |
| 4 | `i18n/id/docs/how-to-use.md`, `i18n/id/docs/glossary.md` | Cara audit dan arti istilah. |

## Aturan yang tidak boleh dilanggar

- **Jangan mengarang item.** Hanya item di `data/checklist.json` dan `checklist/*.md`.
- **Jangan menambah bagian.** Enam bagian, dan bagian ketujuh tidak pernah diperbolehkan:
  - 01 Shell global
  - 02 Landing / marketing
  - 03 Onboarding
  - 04 Dashboard
  - 05 Developer-facing
  - 06 Lintas-potong
- **Jangan klaim item ada tanpa bukti.** `Have` hanya kalau item terbukti ada dan berfungsi di produk yang diaudit. Sisanya `Missing`.
- **Jangan ubah angka resmi tanpa bukti.** Sekarang: 1006 item, 35 Have, 943 Missing. Angka berubah hanya lewat pull request yang lolos validator.

## Pelaporan audit

1. Laporkan dengan format Have / Missing / Order, sama seperti checklist.
2. Sebut nomor bagian (01–06), bukan hanya namanya.
3. Satu status per item.
4. Item Have tidak pernah masuk Order. Order hanya berisi item Missing, bernomor dari 1.
5. Sertakan jumlah Have dan Missing untuk bagian yang diaudit.

```text
Bagian: 01 Shell global
Have: <jumlah>
Missing: <jumlah>
Order:
1. <nama item>
2. <nama item>
3. <nama item>
```

## Mengusulkan perubahan

- Item baru lewat issue form **Usulan item baru** (`.github/ISSUE_TEMPLATE/new_item.yml`).
- Koreksi lewat issue form **Koreksi item** (`.github/ISSUE_TEMPLATE/correction.yml`).
- Perubahan isi checklist lewat pull request dengan template PR repo ini.
- Jangan pernah mengedit `data/checklist.json` atau `checklist/*.md` langsung di branch default.

## Perintah verifikasi

```bash
python3 scripts/validate.py                       # struktur, angka README, duplikat, tautan
python3 scripts/build_context.py                  # regenerasi context/integra-context.md
python3 scripts/build_context.py --check          # pastikan konteks mutakhir
python3 -m unittest discover -s tests -v          # test skrip
python3 scripts/export.py --format csv --section 03
```

Kalau mengubah `data/checklist.json`, jalankan `build_context.py` dan sertakan hasilnya di pull request yang sama. CI gagal kalau tidak.

## Template prompt

Prompt per pekerjaan (landing, onboarding, dashboard, docs developer, audit, kesiapan rilis) ada di [`prompt-templates.md`](prompt-templates.md).
