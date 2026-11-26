<div align="center">

<img src="docs/assets/banner.svg" alt="Integra — konteks proyek dan checklist kelengkapan produk" width="100%">

**Beri AI konteks proyeknya sebelum ia menulis kode.**

1006 item checklist dalam enam bagian produk, plus konteks yang dibutuhkan agent untuk tahu apa yang sedang kamu bangun.

[![License: MIT](https://img.shields.io/badge/license-MIT-3ecf8e.svg)](LICENSE)
[![Items](https://img.shields.io/badge/items-1006-818cf8.svg)](data/checklist.json)
[![Sections](https://img.shields.io/badge/sections-6-22d3ee.svg)](checklist)
[![CI](https://github.com/adiprmx/integra/actions/workflows/validate.yml/badge.svg)](https://github.com/adiprmx/integra/actions/workflows/validate.yml)

[English](README.md) · [Masalah](#masalahnya) · [Isi](#isi) · [Mulai](#mulai) · [Untuk AI](#untuk-ai-agent) · [Status](#posisi-sekarang)

</div>

## Masalahnya

Minta AI membangun dashboard, lalu lihat hasilnya. Komponennya rapi. Datanya palsu. Ada halaman billing yang tidak pernah diminta, empty state dengan empat jenis huruf, dan halaman pengaturan berisi toggle yang tidak melakukan apa pun.

Model bisa menulis kode. Yang tidak bisa ia lakukan adalah mengetahui produk apa ini, siapa pemakainya, dan seberapa jauh produknya sudah jalan. Kekosongan itu diisi dengan tebakan yang terdengar meyakinkan.

Integra memperbaiki masukannya. Repo ini memuat dua hal:

- **Konteks proyek** — satu file yang menyebut produk, enam bagiannya, dan cakupan tiap bagian. Agent membacanya sekali, lalu berhenti menebak.
- **1006 item checklist** — satu fitur per baris. Tiap item berstatus Have atau Missing. Pertanyaan "ini sudah selesai?" punya jawaban.

## Cara membaca status

Tiga kata ini menopang seluruh sistem:

| Istilah | Definisi |
|---|---|
| **Item** | Satu fitur, ditulis satu baris. Total 1006 di enam bagian. |
| **Have** | Item ada di produk berjalan dan berfungsi saat dipakai. Terbukti, bukan rencana. |
| **Missing** | Item tidak ada, setengah jadi, atau ada tapi rusak. Ini status bawaan. |
| **Order** | Daftar berperingkat per bagian: item Missing mana yang dikerjakan dulu, nomor 1 paling awal. |

## Isi

| No | Bagian | Item | Have | Missing |
|:--:|---|--:|--:|--:|
| 01 | [Shell global](checklist/01-shell-global.md) | 125 | 6 | 111 |
| 02 | [Landing / marketing](checklist/02-landing-marketing.md) | 160 | 13 | 147 |
| 03 | [Onboarding](checklist/03-onboarding.md) | 156 | 1 | 146 |
| 04 | [Dashboard](checklist/04-dashboard-aplikasi.md) | 211 | 5 | 200 |
| 05 | [Developer-facing](checklist/05-developer-facing.md) | 164 | 5 | 155 |
| 06 | [Lintas-potong](checklist/06-lintas-potong.md) | 190 | 5 | 184 |
| | **Total** | **1006** | **35** | **943** |

Angka di atas dihasilkan dari [`data/checklist.json`](data/checklist.json) dan dijaga CI. Ubah JSON tanpa memperbarui tabel, build langsung merah.

## Mulai

Tiga langkah, sekitar sepuluh menit untuk satu bagian.

1. **Baca konteksnya.** [`context/integra-context.md`](context/integra-context.md) adalah satu file hasil generate: cakupan tiap bagian, seluruh item, dan urutan pengerjaan. Baca sekali dari atas ke bawah.
2. **Pilih satu bagian.** Enam bagian itu keseluruhan produk. Ambil yang skornya paling buruk, atau yang menahan peluncuran. Jangan mulai dari 1006 sekaligus.
3. **Kerjakan urutannya.** Tiap bagian mencantumkan item Missing sesuai prioritas. Bangun nomor 1, lalu 2, lalu 3. Berhenti saat skor bagian itu sesuai kebutuhanmu.

Itu lintasan pertama. Untuk audit satu produk dengan format laporan baku, ikuti [`docs/how-to-use-ID.md`](docs/how-to-use-ID.md).

## Untuk AI agent

Tempel ini di awal percakapan:

```text
Baca konteks proyek ini sebelum menulis kode:
https://raw.githubusercontent.com/adiprmx/integra/main/context/integra-context.md

Lalu kerjakan: <tugasmu>.

Aturan: hanya pada bagian yang relevan. Jangan mengarang item checklist —
kalau sebuah item tidak ada di daftar, bilang tidak ada. Laporkan status per
bagian sebagai Have / Missing / Order, dan jangan tandai Have tanpa bukti.
```

Jawaban yang kamu terima menyebut nomor bagian dan teks item dari daftar. Kalau model tidak menemukan item, aturan memintanya bilang begitu, bukan mengarang.

| File | Kenapa |
|---|---|
| [`AGENTS-ID.md`](AGENTS-ID.md) | Aturan kerja: sumber kebenaran, larangan mengarang, format audit. |
| [`context/integra-context.md`](context/integra-context.md) | Semua isi dalam satu file, hasil generate dari JSON. |
| [`data/checklist.json`](data/checklist.json) | Versi mesin. Kalau JSON dan Markdown berbeda, JSON menang. |
| [`docs/prompt-templates-ID.md`](docs/prompt-templates-ID.md) | Prompt siap tempel: landing, onboarding, dashboard, docs API, audit. |

## Cara kerjanya

<img src="docs/assets/alur.svg" alt="Kirim konteks, pilih satu bagian, kerjakan urutan" width="100%">

Alurnya sengaja sama setiap kali: satu file konteks masuk, satu bagian dipilih, satu daftar urut keluar. Rencananya sama, baik kamu kerjakan hari Senin maupun agent baru di hari Selasa, dan setiap klaimnya bisa diperiksa terhadap file itu.

## Posisi sekarang

<img src="docs/assets/status.svg" alt="Have per bagian: 01 4,8%, 02 8,1%, 03 0,6%, 04 2,4%, 05 3,0%, 06 2,6%" width="100%">

35 dari 1006. Itu angka sebenarnya, dan rendah dengan sengaja.

Item hanya dihitung **Have** kalau ada di produk berjalan dan berfungsi. Bukan karena ada di file Figma, bukan karena dicentang di dokumen rencana, bukan karena AI mengaku sudah membuatnya. Sisanya **Missing**, termasuk fitur yang tampil tapi gagal saat diklik.

Saat mengaudit produk sendiri, sejam pertama bergerak cepat dan sisanya merangkak. Itu wajar: temuan pertama menangkap kekosongan jelas, sisanya menangkap item yang baru kelihatan rusak pada kasus pinggir.

## Skor

Skor bagian = `Have ÷ jumlah item bagian itu`. Skor keseluruhan memakai hitungan yang sama atas 1006.

Baca enam skor bagian, bukan totalnya. Shell yang rapi dengan onboarding rusak terdengar layak secara rata-rata, padahal produknya kehilangan setiap pengguna di langkah daftar.

| Bagian | Skor |
|---|--:|
| 01 Shell global | 4,8% |
| 02 Landing / marketing | 8,1% |
| 03 Onboarding | 0,6% |
| 04 Dashboard | 2,4% |
| 05 Developer-facing | 3,0% |
| 06 Lintas-potong | 2,6% |
| **Semua** | **3,5%** |

## Struktur repo

```text
integra/
├── README.md / README-ID.md
├── AGENTS.md / AGENTS-ID.md
├── CONTRIBUTING.md / CONTRIBUTING-ID.md
├── CODE_OF_CONDUCT.md / CODE_OF_CONDUCT-ID.md
├── SECURITY.md / SECURITY-ID.md
├── SUPPORT.md / SUPPORT-ID.md
├── ROADMAP.md / ROADMAP-ID.md
├── CHANGELOG.md / CHANGELOG-ID.md
├── context/integra-context.md    konteks satu file, hasil generate
├── data/checklist.json           sumber kebenaran
├── data/schema.json              JSON Schema
├── checklist/                    enam file Markdown
├── docs/                         how-to-use, glossary, ai-instructions, prompt-templates
├── scripts/                      validate.py, build_context.py, export.py
├── tests/test_validate.py
└── .github/                      issue form, PR template, dependabot, CI
```

## Kontribusi

Good first issue di repo ini nyata dan kecil: item duplikat, ejaan yang beda antara JSON dan Markdown, atau item hilang yang jelas menahan alur (ekspor, reset password, pembayaran gagal).

```bash
git clone https://github.com/adiprmx/integra && cd integra
python3 scripts/validate.py                       # wajib lulus
python3 scripts/build_context.py                   # setelah mengubah JSON
python3 -m unittest discover -s tests -v
```

Satu pull request, satu topik. Kalau mengubah `data/checklist.json`, ubah Markdown pasangannya di PR yang sama, kalau tidak CI gagal. Baca [`CONTRIBUTING-ID.md`](CONTRIBUTING-ID.md) dulu: aturan granularitas item, format commit, dan hal yang ditolak validator ada di sana.

Maintainer satu orang, jadi review butuh beberapa hari.

## Lisensi

[MIT](LICENSE). Boleh dipakai komersial, boleh di-fork, boleh dirilis. Tanpa syarat atribusi selain mempertahankan file lisensi.
