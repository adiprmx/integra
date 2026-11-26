# AGENTS.md

Aturan kerja untuk AI agent (Claude Code, Codex, Cursor, Copilot, Gemini, dan lainnya) yang membaca atau mengubah repo ini. Baca file ini sebelum melakukan apa pun.

## Apa repo ini

Integra adalah **konteks proyek + checklist kelengkapan** untuk membangun website dan aplikasi. Repo ini bukan aplikasi, tidak punya build step, dan tidak berisi kode produk. Isinya dokumen: 1006 item dalam 6 bagian, plus urutan prioritas tiap bagian.

Tujuan repo: memberi AI pemahaman yang sama dengan manusia tentang apa yang dibangun, untuk siapa, dan apa yang masih kurang.

## Sumber kebenaran

| Urutan | File | Peran |
|---|---|---|
| 1 | `data/checklist.json` | Sumber mesin. Kalau JSON dan Markdown berbeda, JSON yang benar. |
| 2 | `checklist/*.md` | Sumber manusia. Enam file, satu per bagian. |
| 3 | `context/integra-context.md` | Ringkasan untuk dibaca cepat. Hasil generate, jangan diedit manual. |
| 4 | `docs/*.md` | Cara pakai, glosarium, aturan AI, template prompt. |

## Enam bagian — tidak ada bagian ketujuh

| No | Bagian | File | Item |
|:--:|---|---|--:|
| 01 | Shell global | `checklist/01-shell-global.md` | 125 |
| 02 | Landing / marketing | `checklist/02-landing-marketing.md` | 160 |
| 03 | Onboarding | `checklist/03-onboarding.md` | 156 |
| 04 | Dashboard aplikasi | `checklist/04-dashboard-aplikasi.md` | 211 |
| 05 | Developer-facing | `checklist/05-developer-facing.md` | 164 |
| 06 | Lintas-potong | `checklist/06-lintas-potong.md` | 190 |

## Aturan yang mengikat

1. **Jangan mengarang item.** Hanya item yang ada di `data/checklist.json` dan `checklist/*.md`. Butuh item baru? Usulkan lewat issue, jangan tambahkan diam-diam.
2. **Jangan menambah bagian.** Selalu 6 bagian.
3. **Jangan klaim status tanpa bukti.** Status `Punya` hanya untuk item yang terbukti ada dan berfungsi. Tidak terbukti berarti `Belum`.
4. **Satu item, satu status.** Item `Punya` tidak masuk `Urutan`.
5. **Jangan ubah angka resmi tanpa bukti.** Total 1006 item, 35 Punya, 943 Belum. Angka ini berubah hanya lewat PR yang lolos `scripts/validate.py`.
6. **Jaga ejaan identik** antara `data/checklist.json` dan `checklist/*.md`.
7. **Satu PR untuk satu topik.**

## Format laporan audit

```text
Bagian: 01 Shell global
Punya: <jumlah>
Belum: <jumlah>
Urutan:
1. <nama item>
2. <nama item>
```

Selalu sebut nomor bagian (01–06), bukan hanya namanya.

## Perintah kerja

```bash
python3 scripts/validate.py        # wajib lulus sebelum commit
python3 scripts/build_context.py   # regenerasi context/integra-context.md setelah mengubah data
```

## Batasan

- Jangan menambah dependency eksternal. Repo ini hanya memakai Python 3 standard library.
- Jangan mengubah `LICENSE`.
- Perubahan pada `data/checklist.json` wajib disertai perubahan pasangan di `checklist/*.md`.
