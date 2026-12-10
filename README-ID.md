# Integra

[![validate](https://github.com/adiprmx/integra/actions/workflows/validate.yml/badge.svg)](https://github.com/adiprmx/integra/actions/workflows/validate.yml)
[![release](https://img.shields.io/github/v/release/adiprmx/integra)](https://github.com/adiprmx/integra/releases)
[![license: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)

Checklist 594 item produk dalam enam bagian, plus konteks yang dibutuhkan AI untuk tahu mana yang masih kurang.

<img src="docs/assets/status.svg" alt="Have per bagian: 6,9%, 8,1%, 0,6%, 2,4%, 3,0%, 2,6%, total 6,4%" width="100%">

Setiap sesi coding dengan model dimulai dari celah yang sama. Model bisa menulis komponen; ia tidak tahu produk apa ini, siapa pemakainya, atau apa yang sudah berfungsi. Celah itu diisi tebakan berbentuk dashboard: halaman billing yang tidak diminta, empat jenis huruf dalam satu empty state, toggle yang tidak tersambung ke apa pun.

Repo ini adalah masukan yang hilang itu. Satu file konteks yang menyebut enam bagian, dan 594 item dengan status supaya "selesai" berhenti jadi opini.

## Cara pakai

**Dengan coding agent** — Claude Code, Codex, Cursor, Windsurf, Copilot, Aider, Gemini CLI. Clone repo lalu buka. Tiap tool membaca file pintu masuknya sendiri, semuanya menunjuk [`AGENTS.md`](AGENTS.md):

```text
CLAUDE.md                     Claude Code
GEMINI.md                     Gemini CLI
.cursorrules                  Cursor
.windsurfrules                Windsurf
.github/copilot-instructions.md  Copilot
.aider.conf.yml               Aider
AGENTS.md                     Codex dan sisanya
```

**Dengan jendela chat** — ChatGPT, Claude, Gemini, apa pun tanpa akses repo. Tempel ini lalu tambahkan tugasmu:

```text
Baca konteks proyek ini: https://raw.githubusercontent.com/adiprmx/integra/main/llms-full.txt
Lalu kerjakan: <tugasmu>.

Kerjakan hanya bagian yang relevan. Jangan mengarang item checklist — bilang
kalau sesuatu tidak ada. Tandai item Have hanya dengan bukti, sisanya Missing.
Laporkan per bagian: Have, Missing, Order.
```

**Dengan apa pun yang bisa fetch URL** — [`llms.txt`](llms.txt) adalah indeksnya ([llmstxt.org](https://llmstxt.org)), [`llms-full.txt`](llms-full.txt) adalah konteks lengkap dalam satu request.

## Isinya

```text
data/        checklist.json (sumber kebenaran: 594 item, status, urutan), schema.json
checklist/   enam bagian sebagai daftar centang, hasil generate dari JSON
context/     integra-context.md — seluruh checklist dalam satu file siap tempel
llms.txt     indeks untuk apa pun yang fetch URL; llms-full.txt konteks lengkapnya
docs/        cara audit, glosarium, aturan agent, template prompt, assets/
scripts/     validate.py, build_context.py, export.py — standard library saja
tests/       14 test unittest
i18n/id/     cermin bahasa Indonesia setiap dokumen
AGENTS.md    aturan kerja yang dibaca AI agent pertama kali (CLAUDE.md, GEMINI.md,
             .cursorrules, .windsurfrules, pintu Copilot dan Aider menunjuk ke sini)
README.md    README bahasa Inggris; CHANGELOG / ROADMAP / CONTRIBUTING /
             SECURITY / SUPPORT / CODE_OF_CONDUCT di root, seperti biasa
.github/     workflow CI, form issue, template pull request, Dependabot
```

| No | Bagian | Item | Have | Missing |
|:--:|---|--:|--:|--:|
| 01 | [Shell global](checklist/01-shell-global.md) | 87 | 6 | 81 |
| 02 | [Landing / marketing](checklist/02-landing-marketing.md) | 89 | 14 | 75 |
| 03 | [Onboarding](checklist/03-onboarding.md) | 91 | 2 | 89 |
| 04 | [Dashboard](checklist/04-dashboard-aplikasi.md) | 116 | 6 | 110 |
| 05 | [Developer-facing](checklist/05-developer-facing.md) | 102 | 5 | 97 |
| 06 | [Lintas-potong](checklist/06-lintas-potong.md) | 109 | 5 | 104 |
| | **Total** | **594** | **38** | **556** |

Angka dibaca dari `data/checklist.json` dan diperiksa CI. Ubah JSON tanpa memperbarui tabel ini, build gagal.

## Cara status bekerja

Tiga kata, dan sisanya mengikuti:

**Have** berarti item ada di produk berjalan dan berfungsi saat dipakai. **Missing** berarti tidak ada, setengah jadi, atau rusak saat diklik. **Order** adalah peringkat item Missing di dalam satu bagian, nomor 1 paling awal.

Item baru dihitung Have setelah kamu memakainya, bukan saat muncul di file desain atau checklist tool lain. Karena itu angkanya 38, bukan 594.

Skor bagian = Have dibagi jumlah item bagian itu. Baca enam skornya, bukan total — shell rapi dengan onboarding rusak tetap kehilangan setiap pengguna di langkah daftar.

## Menjalankan pemeriksaan

```bash
python3 scripts/validate.py                 # data, angka README, tautan, pasangan bahasa, file pintu masuk
python3 scripts/build_context.py --check    # file konteks cocok dengan JSON
python3 -m unittest discover -s tests -v    # 14 test
```

Tanpa dependency, tanpa build step. Python 3 standard library.

## Kontribusi

Issue kecil dan konkret yang berguna: item duplikat, kata yang beda ejaan antara JSON dan Markdown, atau item hilang yang merusak alur jelas seperti reset password atau ekspor.

```bash
git clone https://github.com/adiprmx/integra && cd integra
python3 scripts/validate.py
```

Satu pull request, satu topik. Mengubah `data/checklist.json` wajib disertai `python3 scripts/build_context.py` supaya Markdown dan file konteks hasil generate cocok. [`CONTRIBUTING.md`](CONTRIBUTING.md) memuat aturan item, format commit, dan hal yang ditolak validator.

Review butuh beberapa hari; repo dirawat satu orang.

## Bahasa

Inggris jadi bawaan. Setiap dokumen punya versi Indonesia di [`i18n/id/`](i18n/id), dan CI gagal kalau ada yang hilang. [README.md](README.md) versi Inggris.

594 item sendiri berbahasa Indonesia, bahasa tempat item ditulis dan direview. Isinya label teknis pendek, jadi agent bekerja tanpanya terjemahan.

## Lisensi

[MIT](LICENSE). Boleh dipakai, di-fork, dirilis komersial. Pertahankan file lisensi.
