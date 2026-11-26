<div align="center">

# Integra

**Konteks proyek untuk AI agent — plus checklist kelengkapan produk.**

Dibuat supaya AI (dan manusia) tahu apa yang sedang dibangun, untuk siapa, dan apa yang masih kurang — sebelum menulis satu baris kode.

[![License: MIT](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)
[![Items](https://img.shields.io/badge/items-1006-blue.svg)](data/checklist.json)
[![Sections](https://img.shields.io/badge/sections-6-informational.svg)](checklist)
[![AI-ready](https://img.shields.io/badge/AI--agents-ready-8a2be2.svg)](AGENTS.md)
[![PRs welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](CONTRIBUTING.md)
[![Language](https://img.shields.io/badge/bahasa-Indonesia-red.svg)](README.md)

[Isi](#isi) · [Cara pakai](#cara-pakai) · [Untuk AI agent](#untuk-ai-agent) · [Struktur](#struktur-repo) · [Kontribusi](#kontribusi)

</div>

---

## Masalahnya

AI coding agent hari ini bisa menulis komponen, endpoint, dan halaman dalam hitungan detik. Yang sering hilang bukan kemampuan menulis kode, tapi **konteks**: produk apa yang sedang dibangun, untuk siapa, tahap apa sekarang, dan bagian mana yang sudah selesai.

Tanpa konteks, hasilnya selalu sama: dashboard generik, landing page template, fitur yang tidak diminta, dan tidak ada yang tahu apa yang masih kurang.

## Integra menyelesaikan itu

Satu repo, tiga fungsi:

1. **Konteks proyek** — bagian produk, tujuan, dan target pengguna yang bisa dibaca AI sebelum mulai kerja (lihat [`AGENTS.md`](AGENTS.md) dan [`context/integra-context.md`](context/integra-context.md)).
2. **Checklist kelengkapan** — 1006 item dalam 6 bagian sebagai definisi "selesai" yang terukur, bukan selera.
3. **Urutan prioritas** — setiap bagian punya urutan pengerjaan, jadi tidak semua fitur dikerjakan sekaligus.

## Isi

| No | Bagian | Item | Punya | Belum |
|:--:|---|--:|--:|--:|
| 01 | [Shell global](checklist/01-shell-global.md) | 125 | 6 | 111 |
| 02 | [Landing / marketing](checklist/02-landing-marketing.md) | 160 | 13 | 147 |
| 03 | [Onboarding](checklist/03-onboarding.md) | 156 | 1 | 146 |
| 04 | [Dashboard aplikasi](checklist/04-dashboard-aplikasi.md) | 211 | 5 | 200 |
| 05 | [Developer-facing](checklist/05-developer-facing.md) | 164 | 5 | 155 |
| 06 | [Lintas-potong](checklist/06-lintas-potong.md) | 190 | 5 | 184 |
| | **Total** | **1006** | **35** | **943** |

Angka dihitung dari [`data/checklist.json`](data/checklist.json) dan diverifikasi otomatis oleh [`scripts/validate.py`](scripts/validate.py) di setiap pull request.

## Cara pakai

### Untuk manusia

1. Pilih satu bagian — jangan mulai dari 1006 item sekaligus.
2. Bandingkan produkmu dengan daftar item di bagian itu.
3. Tandai **Punya** hanya kalau item itu terbukti ada dan berfungsi.
4. Kerjakan sisanya menurut **Urutan**, dari nomor 1.

Panduan lengkap: [`docs/how-to-use.md`](docs/how-to-use.md). Istilah: [`docs/glossary.md`](docs/glossary.md).

### Untuk AI agent

Tempel salah satu dari ini di awal percakapan:

```text
Baca dulu konteks proyek ini sebelum menulis kode:
https://raw.githubusercontent.com/adiprmx/integra/main/context/integra-context.md

Setelah itu kerjakan: <tugasmu>. Ikuti bagian yang relevan dan jangan
menambah fitur di luar checklist tanpa bertanya.
```

Atau clone repo lalu tunjuk `AGENTS.md` sebagai aturan kerja. Aturan pemakaian lengkap ada di [`docs/ai-instructions.md`](docs/ai-instructions.md); prompt siap tempel per kebutuhan (landing, onboarding, dashboard, developer docs) ada di [`docs/prompt-templates.md`](docs/prompt-templates.md).

## Untuk AI agent

Repo ini sengaja disusun agar bisa dipakai agent tanpa basa-basi:

- [`AGENTS.md`](AGENTS.md) — aturan kerja: sumber kebenaran, larangan mengarang item, format laporan.
- [`context/integra-context.md`](context/integra-context.md) — satu file gabungan (konteks + seluruh item + urutan) untuk ditempel atau di-fetch.
- [`data/checklist.json`](data/checklist.json) — versi mesin, dipakai untuk parsing dan penilaian.
- [`docs/prompt-templates.md`](docs/prompt-templates.md) — template prompt per jenis pekerjaan.

## Penilaian

Skor satu bagian = item **Punya** dibagi total item bagian itu. Skor total dihitung dengan cara sama dari 1006 item.

Pakai skor per bagian, bukan skor gabungan. Satu bagian yang kosong tidak boleh tertutup oleh bagian lain yang sudah lengkap — shell rapi tapi onboarding bolong tetap produk yang belum siap.

## Untuk siapa

- **Founder dan product manager** — menilai kesiapan produk sebelum diluncurkan.
- **Developer dan designer** — mengerjakan bagian yang belum, menurut urutan yang sudah disepakati.
- **AI agent** — membaca konteks, lalu mengeksekusi bagian yang relevan tanpa menebak-nebak.

## Struktur repo

```text
integra/
├── AGENTS.md                 aturan kerja untuk AI agent
├── README.md
├── ABOUT.md                  deskripsi repo (untuk kolom About GitHub)
├── CONTRIBUTING.md
├── CODE_OF_CONDUCT.md
├── SECURITY.md
├── SUPPORT.md
├── ROADMAP.md
├── CHANGELOG.md
├── CITATION.cff
├── checklist/                6 file Markdown, satu per bagian
├── context/
│   └── integra-context.md    konteks ringkas, satu file untuk AI
├── data/
│   ├── checklist.json        sumber data terstruktur
│   └── schema.json           JSON Schema untuk checklist.json
├── docs/
│   ├── how-to-use.md
│   ├── glossary.md
│   ├── ai-instructions.md
│   └── prompt-templates.md
├── scripts/
│   ├── validate.py           cek konsistensi JSON, Markdown, dan README
│   ├── build_context.py      regenerasi context/integra-context.md
│   └── export.py             ekspor ke CSV, JSON, atau Markdown
├── tests/
│   └── test_validate.py      test skrip (unittest, stdlib)
├── .editorconfig
└── .github/                  issue form, PR template, dependabot, workflow CI
```

## Kontribusi

Kontribusi dibuka untuk siapa saja — menambah item, mengoreksi ejaan, memperbaiki duplikat, atau memperbaiki dokumen. Baca [`CONTRIBUTING.md`](CONTRIBUTING.md) dulu, lalu ambil issue berlabel [`good first issue`](https://github.com/adiprmx/integra/labels/good%20first%20issue).

Alur singkat:

```bash
git clone https://github.com/adiprmx/integra && cd integra
python3 scripts/validate.py                       # harus lulus sebelum push
python3 scripts/build_context.py                  # kalau mengubah data/checklist.json
python3 -m unittest discover -s tests -v          # test skrip
```

Satu pull request untuk satu topik. Perubahan pada `data/checklist.json` wajib disertai perubahan di `checklist/*.md` yang sesuai.

Semua peserta terikat pada [`CODE_OF_CONDUCT.md`](CODE_OF_CONDUCT.md).

## Lisensi

[MIT](LICENSE) — © 2026 adiprmx. Bebas dipakai, diubah, dan didistribusikan dengan menyertakan lisensi.
