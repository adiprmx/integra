<img src="docs/assets/banner.svg" alt="Integra — konteks proyek dan checklist kelengkapan" width="100%">

<p align="center">
  <a href="https://github.com/adiprmx/integra/actions/workflows/validate.yml"><img src="https://github.com/adiprmx/integra/actions/workflows/validate.yml/badge.svg" alt="validate"></a>
  <a href="https://github.com/adiprmx/integra/releases"><img src="https://img.shields.io/github/v/release/adiprmx/integra" alt="release"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-blue.svg" alt="license: MIT"></a>
  <a href="llms.txt"><img src="https://img.shields.io/badge/llms.txt-ready-8a6d3b.svg" alt="llms.txt ready"></a>
</p>

<p align="center">
  <a href="README.md">English</a> · <strong>Bahasa Indonesia</strong>
</p>

> **Kasih agent proyeknya sebelum dia nulis kode.**
> 789 item produk dalam enam bagian, masing-masing ada statusnya — supaya
> kata "selesai" berhenti jadi opini.

| **789** item | **6** bagian | **38** Have terbukti | **0** dependency |
|:---:|:---:|:---:|:---:|
| satu kemampuan per item | shell → lintas-potong | bukti, bukan janji | Python standard library |

Setiap sesi ngoding bareng model mulai dari lubang yang sama. Dia bisa nulis
komponennya; dia nggak tahu <mark>produknya apa</mark>, <mark>siapa
penggunanya</mark>, atau <mark>apa yang sudah jalan</mark>. Akhirnya lubang
itu ditambal dashboard asal masuk akal: halaman billing yang nggak ada yang
minta, empat font dalam satu empty state, toggle yang nggak nyambung ke
mana-mana.

**Integra adalah masukan yang hilang itu.** Satu file konteks yang menyebut
enam bagiannya, dan 789 item berstatus yang bisa langsung dikerjakan agent.

> [!IMPORTANT]
> **Have** berarti terbukti di produk yang berjalan. Tidak terbukti berarti
> **Missing** — tanpa pengecualian, tanpa pembulatan ke atas. Karena itu
> angkanya **38**, bukan 789.

## Dua separuh, satu produk — baca ini dulu

Kamu tidak perlu mencari apa pun. Integra adalah **dua separuh yang tersambung**:

| | **Integra** (repo ini) | **fullstack-needs** (riset di belakangnya) |
|---|---|---|
| Menjawab | **Apa** yang harus ada di produknya | **Di mana** tiap lapisan tinggal |
| Isinya | 789 item, enam bagian, Have/Missing/Order | 160 kebutuhan infrastruktur, 1.000 entri provider dengan free tier dan vonisnya |
| Mencakup | shell, landing, onboarding, dashboard, developer, lintas-potong | hosting, database, storage, KV/cache, auth, antrean, email, pembayaran, AI, **egress/IP/proxy**, DNS, observability |
| Kamu pakai untuk | tahu apa yang kurang dan apa yang dibangun dulu | tahu ditaruh di mana, plafon kuotanya, dan jalur cadangannya |

Versi ringkas separuh kedua ada di [`docs/stack.md`](i18n/id/docs/stack.md)
— lapisan demi lapisan, diputuskan sebelum kode, kuota diukur sebelum beban
ditaruh. Perburuan lengkapnya:
[github.com/adiprmx/fullstack-needs](https://github.com/adiprmx/fullstack-needs).

> [!NOTE]
> Satu kalimat darimu → checklist menentukan kelengkapan produknya → peta
> stack menentukan rumah tiap lapisannya → dibangun bergelombang, anti-gimmick.

## Copy. Paste. Beres.

Tanpa install. Tanpa clone. Dua prompt — pilih punyamu, isi kosongannya,
tempel ke ChatGPT, Claude, Gemini, AI apa pun yang bisa fetch URL, kirim.

### ⚡ Satu kalimat, jadi produk — jalur cepat

Bilang saja seperti bilang ke manusia. Prompt-nya yang mengerjakan sisanya:

```text
Buatkan gua website full-stack modern untuk <apa pun yang bisa kamu bayangkan>.

Baca konteks proyek ini dulu dan jadikan kontrak pembangunannya:
https://raw.githubusercontent.com/adiprmx/integra/main/llms-full.txt

Aturan, tanpa pengecualian:
1. Tentukan stack sendiri — modern, ramah free-tier, satu repo. Sebutkan
   pilihanmu dalam tabel singkat, lalu bangun. Tanya aku hanya kalau ada
   keputusan yang benar-benar menghalangi.
2. Bangun dari checklist, per bagian, Order nomor 1 dulu: shell, landing,
   onboarding, dashboard, developer-facing, lintas-potong.
3. JAMINAN ANTI-GIMMICK: semuanya nyata atau tidak dirilis. Database
   nyata, auth nyata, data nyata mengalir ujung ke ujung. Tanpa statistik
   palsu, tanpa tombol mati, tanpa halaman placeholder yang didandani
   jadi fitur. Kalau belum dibangun, bilang "Missing" — jangan pernah
   memalsukan Have.
4. Setiap item yang kamu klaim Have wajib terbukti: jalankan, klik, uji.
   Laporkan per bagian: Have dengan bukti, Missing, Order berikutnya.
5. Kualitas rilis sejak awal: responsif, aksesibel, cepat, header
   keamanan, keadaan error dan kosong, test untuk alur kritis.
6. Kerjakan bergelombang dan laporkan sesudah tiap bagian. Jangan
   berhenti di mockup.
7. Infrastruktur diputuskan per lapisan sebelum kode: hosting, database,
   storage, auth, cache, antrean, email, egress/IP/proxy, observability.
   Untuk tiap lapisan sebutkan provider, plafon kuota, beban yang
   diperkirakan, dan jalur cadangannya. Kuota diukur sebelum beban ditaruh.
8. Checklist adalah lantai, bukan langit-langit. Ideku tidak ada batasnya:
   ciptakan fitur khas produk ini yang memang pantas ada, usulkan sebagai
   tambahan, dan bangun yang membuatnya tidak tertukar dengan produk lain.
```

Sekolah cuma contoh. Marketplace lapak pasar malam, klub teleskop, arsip
keluarga, sesuatu yang belum ada namanya — kalimatnya milikmu, aturannya
berlaku untuk semuanya.

Itu cuma contoh — ide tidak ada batasnya, dan prompt-nya bilang begitu ke agent.
Kalimat siap pakai lainnya: [`docs/prompt-templates.md`](i18n/id/docs/prompt-templates.md).

### 🌱 Baru memulai proyek

```text
Aku baru memulai produk baru: <nama> — <satu kalimat tentang produknya>.
Pengguna sasaran: <siapa>.

Baca konteks proyek ini dulu:
https://raw.githubusercontent.com/adiprmx/integra/main/llms-full.txt

Rencanakan pembangunannya dari checklist: kasih tahu bagian mana dibangun
dengan urutan apa, dan kenapa. Lalu mulai dari bagian 01 (shell global)
dan 02 (landing): bangun item Missing menurut Order, nomor 1 dulu, satu
item sekali jalan. Sesudah tiap item, kasih tahu cara membuktikan dia
berfungsi dan tandai Have hanya sesudah terbukti. Jangan mengarang item
checklist — kalau ideku butuh sesuatu di luar checklist, bilang dan
usulkan. Berhenti sesudah tiap bagian dan tunggu aku.
```

### 🏗️ Sudah punya proyek

```text
Kamu sedang membangun <nama produk>: <satu kalimat tentang produknya>.

Baca konteks proyek ini dulu:
https://raw.githubusercontent.com/adiprmx/integra/main/llms-full.txt

Lalu audit produkku terhadap checklist-nya, satu bagian sekali jalan,
mulai dari bagian yang paling penting untuk produkku. Untuk tiap bagian
laporkan persis: Have (hanya dengan bukti), Missing, dan Order — item
Missing diurutkan menurut dampak ke pengguna, nomor 1 paling awal.
Jangan mengarang item checklist. Sesudah audit, bangun Order nomor 1
dan kasih tahu cara membuktikan dia berfungsi. Lalu berhenti dan tunggu aku.
```

Itu seluruh produknya. Semua di bawah ini untuk yang mau mesinnya: file
status sendiri, prompt per bagian, ekspor.

## Cara kerjanya

```mermaid
flowchart TD
    A[Agent membaca konteks] --> B[Pilih satu bagian]
    B --> C[Audit: Have atau Missing, dengan bukti]
    C --> D[Kerjakan Order, nomor 1 dulu]
    D --> E[Buktikan di produk]
    E --> C
```

Satu bagian sekali jalan. <ins>Jangan 789 sekaligus.</ins> Shell yang rapi
dengan onboarding rusak tetap kehilangan setiap pengguna di langkah daftar —
baca enam skornya, bukan totalnya.

## Cara pakai

| Jalur | Caranya |
|---|---|
| **Coding agent** | Clone repo-nya, buka. Claude Code, Codex, Cursor, Windsurf, Copilot, Aider, dan Gemini CLI masing-masing membaca file pintu masuknya; semuanya menunjuk ke [`AGENTS.md`](AGENTS.md). |
| **Jendela chat** | Tempel prompt di bawah. Jalan di apa pun yang bisa fetch URL. |
| **Fetch URL** | [`llms.txt`](llms.txt) indeksnya ([llmstxt.org](https://llmstxt.org)); [`llms-full.txt`](llms-full.txt) konteks lengkapnya dalam satu request. |

```text
Baca konteks proyek ini: https://raw.githubusercontent.com/adiprmx/integra/main/llms-full.txt
Lalu: <tugasmu>.

Kerjakan hanya bagian yang relevan. Jangan mengarang item checklist — bilang
kalau ada yang kurang. Tandai item Have hanya dengan bukti, selain itu
Missing. Laporkan per bagian: Have, Missing, Order.
```

### Pakai untuk produkmu sendiri — 2 menit

Status di repo ini milik satu produk. Jadikan milikmu:

```bash
git clone https://github.com/adiprmx/integra && cd integra
python3 scripts/audit.py --reset        # status kosong: 0 Have, 789 Missing
python3 scripts/audit.py --section 03   # jawab y/n per item, satu bagian
```

`audit.py` menulis JSON-nya, men-generate ulang semua file hasil generate,
dan memperbarui tabel README. Ragu berarti Missing — jawab `y` hanya untuk
yang sudah terbukti di produkmu yang berjalan.

<details>
<summary><strong>File pintu masuk per tool</strong> — semua agent mendarat di aturan yang sama</summary>

| File | Tool |
|---|---|
| [`CLAUDE.md`](CLAUDE.md) | Claude Code |
| [`GEMINI.md`](GEMINI.md) | Gemini CLI |
| [`.cursorrules`](.cursorrules) | Cursor |
| [`.windsurfrules`](.windsurfrules) | Windsurf |
| [`.github/copilot-instructions.md`](.github/copilot-instructions.md) | Copilot |
| [`.aider.conf.yml`](.aider.conf.yml) | Aider |
| [`AGENTS.md`](AGENTS.md) | Codex dan semuanya |

</details>

## Enam bagiannya

<img src="docs/assets/status.svg" alt="Have per bagian: 5,1%, 11,8%, 1,6%, 4,0%, 3,7%, 3,5%, keseluruhan 4,8%" width="100%">

| No | Bagian | Item | Have | Missing | Skor |
|:--:|---|--:|--:|--:|---|
| 01 | [Shell global](checklist/01-shell-global.md) | 117 | 6 | 111 | `█░░░░░░░░░` 5,1% |
| 02 | [Landing / marketing](checklist/02-landing-marketing.md) | 119 | 14 | 105 | `█░░░░░░░░░` 11,8% |
| 03 | [Onboarding](checklist/03-onboarding.md) | 126 | 2 | 124 | `░░░░░░░░░░` 1,6% |
| 04 | [Dashboard](checklist/04-dashboard-aplikasi.md) | 151 | 6 | 145 | `░░░░░░░░░░` 4,0% |
| 05 | [Developer-facing](checklist/05-developer-facing.md) | 133 | 5 | 128 | `░░░░░░░░░░` 3,8% |
| 06 | [Lintas-potong](checklist/06-lintas-potong.md) | 143 | 5 | 138 | `░░░░░░░░░░` 3,5% |
| | **Total** | **789** | **38** | **751** | **4,8%** |

Angka dibaca dari `data/checklist.json` dan diperiksa CI. Ubah JSON tanpa
memperbarui tabel ini, build gagal.

### Berikutnya — Order nomor 1 di tiap bagian

| No | Bangun ini dulu |
|:--:|---|
| 01 | breadcrumb untuk halaman bertingkat |
| 02 | headline menyatakan proposisi nilai produk |
| 03 | daftar dengan email dan kata sandi |
| 04 | ringkasan KPI utama di halaman awal dashboard |
| 05 | pembuatan endpoint webhook |
| 06 | gambar Open Graph untuk setiap halaman publik |

## Cara status bekerja

Tiga kata, dan sisanya mengikuti:

- ✓ **Have** — item ada di produk berjalan dan berfungsi saat dipakai.
- ✗ **Missing** — tidak ada, setengah jadi, atau rusak saat diklik.
- <kbd>1</kbd> <kbd>2</kbd> <kbd>3</kbd> **Order** — peringkat item Missing
  di dalam satu bagian, nomor 1 paling awal.

Audit melaporkan persis itu, per bagian:

```diff
  Bagian: 02 Landing / marketing
+ Have: 14    — terbukti di produk
- Missing: 75 — tidak ada, setengah jadi, atau rusak
  Order:
  1. headline menyatakan proposisi nilai produk
  2. halaman harga produk
  3. demo interaktif tanpa perlu mendaftar
```

> [!TIP]
> Skor bagian = **Have ÷ jumlah item bagian itu**. Jangan jumlahkan enam
> skor jadi satu angka — bagian yang lengkap tidak pernah menambal bagian
> yang kosong.

## Struktur repo

```text
data/        checklist.json (sumber kebenaran: 789 item, status, urutan), schema.json
checklist/   enam bagian sebagai daftar centang, hasil generate dari JSON
context/     integra-context.md — seluruh checklist dalam satu file siap tempel
llms.txt     indeks untuk apa pun yang fetch URL; llms-full.txt konteks lengkapnya
docs/        cara audit, glosarium, aturan agent, template prompt, stack, assets/
scripts/     audit.py, validate.py, build_context.py, export.py — standard library saja
tests/       16 test unittest
i18n/id/     cermin bahasa Indonesia setiap dokumen
AGENTS.md    aturan kerja yang dibaca AI agent pertama kali
README.md    README bahasa Inggris; CHANGELOG / ROADMAP / CONTRIBUTING /
             SECURITY / SUPPORT / CODE_OF_CONDUCT di root, seperti biasa
.github/     workflow CI, form issue, template pull request, Dependabot
```

> [!NOTE]
> `checklist/*.md`, `context/integra-context.md`, `llms.txt`, dan
> `llms-full.txt` adalah **hasil generate** dari `data/checklist.json`.
> Ubah JSON-nya, jalankan `python3 scripts/build_context.py`, commit
> keduanya.

## Menjalankan pemeriksaan

```bash
python3 scripts/validate.py                 # data, angka README, tautan, pasangan bahasa
python3 scripts/build_context.py --check    # file hasil generate cocok dengan JSON
python3 -m unittest discover -s tests -v    # 16 test
```

Tanpa dependency, tanpa build step. Python 3 standard library.

## Kontribusi

Issue kecil dan konkret yang berguna: item duplikat, kata yang ejaannya beda
antara JSON dan Markdown, atau item hilang yang memutus alur jelas seperti
reset kata sandi atau ekspor.

```bash
git clone https://github.com/adiprmx/integra && cd integra
python3 scripts/validate.py
```

Satu pull request, satu topik. [`CONTRIBUTING.md`](CONTRIBUTING.md) memuat
aturan item, format commit, dan hal yang ditolak validator. Review butuh
beberapa hari; repo ini dirawat satu orang.

## Bahasa

Bahasa Inggris adalah bawaan. Setiap dokumen punya pasangan bahasa Indonesia
di [`i18n/id/`](i18n/id), dan CI gagal kalau ada yang hilang.
[README.md](README.md) adalah README bahasa Inggris.

789 itemnya sendiri berbahasa Indonesia, bahasa tempat item ditulis dan
direview. Isinya label teknis pendek, jadi agent bekerja tanpa terjemahan.

## Lisensi

[MIT](LICENSE). Pakai, fork, jual secara komersial. Simpan file lisensinya.

<p align="center"><sub>Integra — dari bahasa Latin <em>integrare</em>: menjadikan utuh. Produk dengan shell rapi dan onboarding rusak belum utuh.</sub></p>
