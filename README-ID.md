<div align="center">

<img src="docs/assets/banner.svg" alt="Integra — konteks proyek dan checklist kelengkapan produk" width="100%">

**Konteks proyek dan checklist kelengkapan 1006 item, supaya agent tahu apa yang kamu bangun sebelum menulis kode.**

[![MIT](https://img.shields.io/badge/license-MIT-3ecf8e?style=flat-square)](LICENSE)
[![1006 items](https://img.shields.io/badge/items-1006-818cf8?style=flat-square)](data/checklist.json)
[![6 sections](https://img.shields.io/badge/sections-6-22d3ee?style=flat-square)](checklist)
[![CI](https://img.shields.io/github/actions/workflow/status/adiprmx/integra/validate.yml?style=flat-square&label=ci&color=3ecf8e)](https://github.com/adiprmx/integra/actions/workflows/validate.yml)
[![Bilingual](https://img.shields.io/badge/docs-EN%20%2F%20ID-c084fc?style=flat-square)](README.md)

[English](README.md) · [Bahasa Indonesia](README-ID.md) · [Kenapa](#kenapa-repo-ini-ada) · [Isi](#isi) · [Mulai](#mulai) · [Untuk agent](#untuk-ai-agent) · [Status](#posisi-sekarang) · [Kontribusi](#kontribusi)

</div>

---

> Model bisa menulis kode. Yang tidak bisa ia lakukan adalah mengetahui produk apa ini, siapa pemakainya, dan seberapa jauh produknya sudah jalan. Kekosongan itu kembali sebagai isian yang terdengar yakin: halaman billing yang tidak pernah diminta, empat jenis huruf dalam satu empty state, toggle pengaturan yang tidak tersambung ke apa pun.

## Kenapa repo ini ada

Alat coding AI bagus menghasilkan keluaran lokal dan lemah menjaga gambaran produk di kepalanya. Jadi hal pertama yang dibangun selalu tebakan berbentuk dashboard, dan hal kedua yang dibangun adalah penulisan ulang.

Integra memperbaiki masukannya. Repo ini memuat dua artefak:

- **File konteks.** Menyebut produk, enam bagiannya, dan cakupan tiap bagian. Sekali baca, berhenti menebak.
- **Checklist.** 1006 item, satu fitur per baris, masing-masing Have atau Missing. "Ini sudah selesai?" jadi pertanyaan yang punya jawaban.

Tidak ada separuh yang bekerja sendirian. Checklist tanpa konteks menghasilkan fitur salah yang dikerjakan rapi. Konteks tanpa checklist menghasilkan niat baik tanpa garis akhir.

## Empat kata

| Istilah | Definisi |
|---|---|
| **Item** | Satu fitur, satu baris. Total 1006 di enam bagian. |
| **Have** | Ada di produk berjalan dan berfungsi saat dipakai. Terbukti, bukan rencana. |
| **Missing** | Tidak ada, setengah jadi, atau ada tapi rusak. Status bawaan. |
| **Order** | Daftar berperingkat per bagian: item Missing mana yang dikerjakan dulu, nomor 1 paling awal. |

Semua isi repo turunan dari empat kata itu. Kalau sebuah aturan terasa ambigu, definisi di atas yang menang.

## Isi

| No | Bagian | Item | Have | Missing | Skor |
|:--:|---|--:|--:|--:|--:|
| 01 | [Shell global](checklist/01-shell-global.md) | 125 | 6 | 111 | 4,8% |
| 02 | [Landing / marketing](checklist/02-landing-marketing.md) | 160 | 13 | 147 | 8,1% |
| 03 | [Onboarding](checklist/03-onboarding.md) | 156 | 1 | 146 | 0,6% |
| 04 | [Dashboard](checklist/04-dashboard-aplikasi.md) | 211 | 5 | 200 | 2,4% |
| 05 | [Developer-facing](checklist/05-developer-facing.md) | 164 | 5 | 155 | 3,0% |
| 06 | [Lintas-potong](checklist/06-lintas-potong.md) | 190 | 5 | 184 | 2,6% |
| | **Total** | **1006** | **35** | **943** | **3,5%** |

Angka dibaca dari [`data/checklist.json`](data/checklist.json) dan diperiksa CI. Ubah JSON tanpa memperbarui tabel ini, build gagal.

## Mulai

Tiga langkah, sekitar sepuluh menit untuk satu bagian.

1. **Baca konteksnya.** [`context/integra-context.md`](context/integra-context.md) memuat semua bagian, semua item, dan urutan pengerjaan. Sekali jalan, dari atas ke bawah.
2. **Pilih satu bagian.** Enam bagian itu keseluruhan produk. Ambil yang skornya paling buruk, atau yang menahan peluncuran. Jangan mulai dari 1006 sekaligus.
3. **Kerjakan urutannya.** Tiap bagian memeringkat item Missing-nya. Bangun nomor 1, lalu 2, lalu 3. Berhenti saat skor bagian itu sesuai kebutuhanmu.

Audit lengkap satu produk, dengan format laporan dan aturan bukti, ada di [`docs/how-to-use-ID.md`](docs/how-to-use-ID.md).

## Untuk AI agent

Tempel ini di awal sesi:

```text
Baca konteks proyek ini sebelum menulis kode:
https://raw.githubusercontent.com/adiprmx/integra/main/context/integra-context.md

Lalu kerjakan: <tugasmu>.

Aturan: hanya pada bagian yang relevan. Jangan mengarang item checklist —
kalau sebuah item tidak ada di daftar, bilang tidak ada dan usulkan.
Laporkan status per bagian sebagai Have / Missing / Order, dan jangan
tandai Have tanpa bukti.
```

Jawaban yang datang menyebut nomor bagian dan teks item dari file itu. Kalau agent tidak menemukan item, aturan memaksanya bilang begitu, bukan mengarang.

| File | Peran |
|---|---|
| [`AGENTS-ID.md`](AGENTS-ID.md) | Aturan kerja: sumber kebenaran, larangan mengarang, format laporan audit. |
| [`context/integra-context.md`](context/integra-context.md) | Semua isi dalam satu file hasil generate, sekitar 29 KB. |
| [`data/checklist.json`](data/checklist.json) | Sumber mesin. Kalau berbeda dengan Markdown, JSON yang menang. |
| [`docs/prompt-templates-ID.md`](docs/prompt-templates-ID.md) | Prompt siap tempel: landing, onboarding, dashboard, docs API, audit, cek rilis. |

<details>
<summary>Yang seharusnya ditolak agent</summary>

| Godaan | Perilaku benar |
|---|---|
| Menambah "saved cards" karena terasa berguna | Tidak ada di daftar. Usulkan, jangan dibangun. |
| Menandai fitur Have karena kodenya ada | Tandai Have hanya setelah dipakai di produk berjalan. |
| Mengarang bagian ketujuh untuk mobile | Enam bagian tetap. Pekerjaan lintas platform masuk bagian 06. |
| Menulis ulang checklist agar cocok dengan hasil build | Checklist adalah target, bukan deskripsi keadaan sekarang. |

</details>

## Bisa dipakai semua AI

Tanpa instalasi, tanpa akun, tanpa plugin. Tiap tool punya file pintu masuk yang memang ia cari, dan semuanya berakhir di aturan yang sama.

| Tool | Dibaca otomatis | Kalau tidak |
|---|---|---|
| Claude Code | `CLAUDE.md` → [`AGENTS-ID.md`](AGENTS-ID.md) | tidak perlu apa-apa |
| Codex / OpenAI CLI | [`AGENTS-ID.md`](AGENTS-ID.md) | tidak perlu apa-apa |
| Cursor | `.cursorrules` | biarkan repo terbuka, file root terbaca |
| Windsurf | `.windsurfrules` | sama |
| Copilot Chat | `.github/copilot-instructions.md` | sama |
| Gemini CLI | `GEMINI.md` | sama |
| Aider | `.aider.conf.yml` (`AGENTS.md`, `llms.txt`) | sama |
| ChatGPT / Claude / Gemini web | tidak ada, tanpa akses repo | tempel prompt di atas, atau lampirkan [`llms-full.txt`](llms-full.txt) |
| Agent apa pun yang bisa fetch URL | indeks [`llms.txt`](llms.txt), lalu [`llms-full.txt`](llms-full.txt) | satu fetch, 29 KB, selesai |

[`llms.txt`](llms.txt) mengikuti konvensi [llmstxt.org](https://llmstxt.org): indeks pendek yang bisa dibaca model apa pun, dengan tautan ke konteks lengkap. Itu permukaan yang bekerja saat repo tidak bisa di-clone dan tool tidak punya integrasi.

Tidak ada yang dijaga plugin. File pintu masuknya diperiksa CI, jadi tidak bisa diam-diam menyimpang dari `AGENTS-ID.md`.

## Cara kerjanya

<img src="docs/assets/alur.svg" alt="Kirim konteks, pilih satu bagian, kerjakan urutan" width="100%">

Alurnya sama setiap kali: satu file konteks masuk, satu bagian dipilih, satu daftar urut keluar. Rencana yang sama hari Senin bersamamu, rencana yang sama hari Selasa dengan agent baru. Setiap klaimnya bisa diperiksa terhadap file itu.

## Posisi sekarang

<img src="docs/assets/status.svg" alt="Have per bagian: 01 4,8%, 02 8,1%, 03 0,6%, 04 2,4%, 05 3,0%, 06 2,6%" width="100%">

35 dari 1006. Itu angka sebenarnya, dan rendah dengan sengaja.

Item hanya dihitung **Have** kalau ada dan berfungsi. Bukan karena ada di file Figma, bukan karena dicentang di dokumen rencana, bukan karena AI mengaku sudah membuatnya. Sisanya **Missing**, termasuk fitur yang tampil tapi gagal saat diklik.

Saat mengaudit produk sendiri, sejam pertama bergerak cepat dan sisanya merangkak. Wajar: temuan pertama menangkap kekosongan jelas, sisanya menangkap item yang baru terlihat rusak pada kasus pinggir.

## Skor

Skor bagian = `Have ÷ jumlah item`. Baca enam skor bagian, bukan totalnya. Shell yang rapi dengan onboarding rusak terdengar layak secara rata-rata, padahal produknya kehilangan setiap pengguna di langkah daftar.

Angka 3,5% seluruh repo adalah konteks, bukan target.

## Prinsip

1. **Satu konsep, satu item.** Kalau sebuah item butuh kata "dan" untuk menjelaskannya, itu dua item.
2. **Have butuh bukti.** Tidak terbukti berarti Missing. Ini satu-satunya aturan yang menjaga angka tetap jujur.
3. **Enam bagian, selamanya.** Pertumbuhan terjadi di dalam bagian, bukan dengan menambah bagian ketujuh.
4. **Urutan mengalahkan tumpukan.** Daftar berperingkat tentang apa yang kurang lebih bernilai daripada daftar lebih panjang tentang apa yang bisa ada.
5. **Tanpa runtime, tanpa dependency.** Dokumen dan Python standard library. Jalan di mana saja, kapan saja.

## Bukan apa

Bukan SaaS, bukan paket template, bukan linter untuk UI-mu. Tidak ada yang perlu diinstal dan tidak ada akun. Isinya file yang bisa dibaca agent dan bisa diperdebatkan manusia.

## Struktur repo

```text
integra/
├── README.md / README-ID.md                    Inggris dan Indonesia
├── AGENTS.md / AGENTS-ID.md                    aturan kerja AI agent
├── CLAUDE.md · GEMINI.md · .cursorrules        pintu masuk per tool
├── .windsurfrules · .aider.conf.yml
├── llms.txt · llms-full.txt                    indeks llmstxt.org dan konteks penuh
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
├── scripts/                      validate.py, build_context.py (md + llms), export.py
├── tests/test_validate.py
└── .github/                      issue form, PR template, dependabot, CI
```

## Bahasa

Inggris jadi bawaan; setiap dokumen punya kembaran `-ID.md` di folder yang sama. Keduanya dirawat bersama, dan CI gagal kalau pasangannya hilang.

1006 item tetap bahasa Indonesia, bahasa tempat item ditulis dan direview. Isinya label teknis pendek (`command palette`, `webhook delivery log`, `empty state`), jadi agent bekerja tanpanya terjemahan. Teks item bahasa Inggris ada di [roadmap](ROADMAP-ID.md).

## Kontribusi

Good first issue di sini kecil dan konkret: item duplikat, ejaan yang beda antara JSON dan Markdown, atau item hilang yang jelas menahan alur (ekspor, reset password, pembayaran gagal).

```bash
git clone https://github.com/adiprmx/integra && cd integra
python3 scripts/validate.py                       # wajib lulus
python3 scripts/build_context.py                   # setelah mengubah JSON
python3 -m unittest discover -s tests -v
```

Satu pull request, satu topik. Mengubah `data/checklist.json` wajib disertai perubahan Markdown pasangannya di PR yang sama, kalau tidak CI gagal. [`CONTRIBUTING-ID.md`](CONTRIBUTING-ID.md) menetapkan granularitas item, format commit, dan hal yang ditolak validator.

Maintainer satu orang, jadi review butuh beberapa hari.

## Lisensi

MIT. Boleh dipakai komersial, di-fork, dirilis. Cukup pertahankan file lisensinya.
