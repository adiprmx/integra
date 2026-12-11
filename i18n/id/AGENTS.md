# AGENTS.md

Aturan kerja untuk AI agent (Claude Code, Codex, Cursor, Copilot, Gemini, dan lainnya) yang membaca atau mengubah repo ini. Baca sebelum melakukan apa pun.

English: [`AGENTS.md`](../../AGENTS.md)

## Apa repo ini

Integra adalah **konteks proyek plus checklist kelengkapan produk** untuk membangun website dan aplikasi. Tidak ada aplikasi di sini, tidak ada build step, tidak ada runtime, tidak ada dependency. Isinya dokumen dan empat skrip Python.

Tujuannya: memberi AI pemahaman yang sama dengan manusia tentang apa yang dibangun, untuk siapa, dan apa yang masih kurang.

## Sumber kebenaran

| Prioritas | File | Peran |
|---|---|---|
| 1 | `data/checklist.json` | Sumber mesin. Kalau JSON dan Markdown berbeda, JSON yang benar. |
| 2 | `checklist/*.md` | Sumber manusia, hasil generate dari JSON. Enam file, satu per bagian. Jangan diedit manual. |
| 3 | `context/integra-context.md` | Konteks gabungan, hasil generate. Jangan diedit manual. |
| 4 | `docs/*.md` | Cara pakai, glosarium, aturan agent, template prompt. |

## Enam bagian, tidak ada yang ketujuh

| No | Bagian | File | Item |
|:--:|---|---|--:|
| 01 | Shell global | `checklist/01-shell-global.md` | 87 |
| 02 | Landing / marketing | `checklist/02-landing-marketing.md` | 89 |
| 03 | Onboarding | `checklist/03-onboarding.md` | 91 |
| 04 | Dashboard | `checklist/04-dashboard-aplikasi.md` | 116 |
| 05 | Developer-facing | `checklist/05-developer-facing.md` | 102 |
| 06 | Lintas-potong | `checklist/06-lintas-potong.md` | 109 |

## Aturan yang mengikat

1. **Jangan mengarang item.** Hanya item yang ada di `data/checklist.json` dan `checklist/*.md`. Butuh item baru? Usulkan lewat issue, jangan tambahkan diam-diam.
2. **Jangan menambah bagian.** Selalu enam.
3. **Jangan klaim status tanpa bukti.** `Have` berarti item ada di produk berjalan dan berfungsi. Tidak terbukti berarti `Missing`.
4. **Satu status per item, satu bagian per item.** `have` dan `missing` bersama harus memuat setiap item tepat sekali, dengan nama item persis; `order` hanya berisi item Missing. Validator error bila ada yang tidak cocok.
5. **Jangan ubah angka resmi tanpa bukti.** Sekarang: 789 item, 38 Have, 751 Missing. Angka berubah hanya lewat pull request yang lolos `scripts/validate.py`.
6. **Ejaan harus identik** antara `data/checklist.json` dan `checklist/*.md`.
7. **Satu pull request, satu topik.**

## Format laporan audit

```text
Bagian: 01 Shell global
Have: <jumlah>
Missing: <jumlah>
Order:
1. <nama item>
2. <nama item>
```

Selalu sebut nomor bagian (01–06), bukan hanya namanya.

## Perintah

```bash
python3 scripts/validate.py                       # wajib sebelum commit
python3 scripts/build_context.py                  # setelah mengubah data/checklist.json
python3 scripts/build_context.py --check          # gagal kalau konteks kedaluwarsa
python3 -m unittest discover -s tests -v          # test skrip
python3 scripts/export.py --format csv --section 03
```

## Batasan

- Tanpa dependency pihak ketiga. Hanya Python 3 standard library.
- Jangan mengubah `LICENSE`.
- Perubahan `data/checklist.json` wajib disertai regenerasi `checklist/*.md` dan file konteks (`python3 scripts/build_context.py`).
- Teks item tetap bahasa Indonesia. Hanya prosa dan prompt yang dua bahasa; penerjemahan item tercatat di [`ROADMAP.md`](ROADMAP.md).
