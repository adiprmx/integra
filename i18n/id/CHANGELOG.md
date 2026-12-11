# Changelog

Perubahan penting di repo ini. Format mengikuti [Keep a Changelog](https://keepachangelog.com/id/1.1.0/); versi mengikuti [Semantic Versioning](https://semver.org/lang/id/). Item checklist dan struktur data adalah bagian dari API: menambah item = minor, menghapus atau mengganti nama item = major.

English: [`CHANGELOG.md`](../../CHANGELOG.md)

## [2.1.0] — 2026-12-11

### Ditambah

- **196 item baru: 594 → 790** (117 / 119 / 126 / 151 / 134 / 143). Gelombang perluasan menutup lubang terukur: offline/PWA, aksesibilitas dalam, RTL, pertumbuhan referral dan afiliasi, komunitas, gamifikasi dan loyalitas, kalender, asisten dalam aplikasi, multi-tenant, kolaborasi real-time, SLA, kupon dan komisi, log audit, backup lintas wilayah, egress terkelola, tiket dukungan. Item baru mulai sebagai Missing; 38 Have terbukti tidak berubah.

## [Unreleased]

### Ditambah

- `scripts/audit.py` — pakai Integra untuk produkmu sendiri: `--reset` mengosongkan status (0 Have, 594 Missing), `--section NN` audit interaktif y/n satu bagian. Skrip menulis JSON, men-generate ulang file hasil generate, dan memperbarui tabel README.

## [2.0.0] — 2026-12-10

### Diubah

- **Checklist dirombak: 1006 item dideduplikasi jadi 594 kemampuan unik** (87 / 89 / 91 / 116 / 102 / 109 per bagian). Daftar lama menghitung kemampuan yang sama dua kali — sekali sebagai fitur induk, sekali sebagai varian mikro yang ditambahkan belakangan — dan membundel beberapa fitur dalam item slash. Sekarang: satu item, satu kemampuan terverifikasi, satu bagian; item ditulis ulang dalam bahasa Indonesia konsisten; item satu kata yang kabur, angka terkunci, dan nama merek pihak ketiga dibuang.
- **Have/Missing sekarang terpetakan persis per item**: 38 Have, 556 Missing, dan Have + Missing = 594. Entri status singkatan kelompok yang lama (85 peringatan validator, 113 item tidak terklasifikasi saat ekspor) hilang. Validator sekarang error — bukan peringatan — untuk entri status yang bukan nama item persis, item belum terklasifikasi, item di dua bagian, dan entri Order yang bukan Missing.
- `checklist/*.md` sekarang dihasilkan dari `data/checklist.json` oleh `scripts/build_context.py` sebagai daftar centang, jadi JSON dan Markdown tidak bisa drift.
- Lubang ditutup: headline/proposisi nilai, masuk dengan Google/GitHub/Microsoft, passkey, billing QRIS/virtual account/e-wallet/PPN/e-Faktur, OTP WhatsApp, item platform AI/LLM (fallback model, batas biaya token, eval, guardrail prompt injection, MCP), observability (logging terstruktur, tracing, alerting, SLO), SPF/DKIM/DMARC, hak data UU PDP.

### Dihapus

- 412 item duplikat, bundel, varian mikro, salah kamar, dan tidak terverifikasi (lihat Diubah di atas). Menghapus dan mengganti nama item adalah rilis major, maka 2.0.0.

### Ditambahkan

- `i18n/id/AGENTS.md` — aturan kerja untuk AI agent yang membaca repo ini.
- `context/integra-context.md` — konteks satu file, hasil `scripts/build_context.py`.
- `i18n/id/docs/prompt-templates.md` — prompt siap tempel per pekerjaan.
- `docs/assets/` — banner, diagram alur, dan chart status (SVG lokal, tanpa aset eksternal).
- `scripts/validate.py` — struktur, konsistensi angka README, item duplikat, tautan mati.
- `scripts/build_context.py` — regenerasi konteks, mode `--check` untuk CI.
- `scripts/export.py` — ekspor CSV, JSON, dan Markdown per bagian.
- `tests/test_validate.py` — 14 test unittest standard library.
- Workflow CI `.github/workflows/validate.yml`.
- `i18n/id/CODE_OF_CONDUCT.md`, `i18n/id/SECURITY.md`, `i18n/id/SUPPORT.md`, `i18n/id/ROADMAP.md`, `CITATION.cff`.
- Issue form: bug, usulan item baru, koreksi item.
- Dokumentasi dua bahasa: setiap dokumen Inggris punya pasangan `-ID.md`.
- Pintu masuk agent: `CLAUDE.md`, `GEMINI.md`, `.cursorrules`, `.windsurfrules`, `.github/copilot-instructions.md`, `.aider.conf.yml`.
- `llms.txt` (indeks llmstxt.org) dan `llms-full.txt` (konteks penuh versi Inggris), keduanya hasil generate.

### Diubah

- `README-ID.md` ditulis ulang: konteks proyek untuk AI, disertai visual dan definisi tegas Item / Have / Missing / Order.
- Banner, diagram alur, dan chart status didesain ulang bergaya tipografi: tanpa gradien, hanya garis rambut, satu warna aksen.
- `scripts/build_context.py` kini menghasilkan tiga file (`context/integra-context.md`, `llms-full.txt`, `llms.txt`).
- `i18n/id/CONTRIBUTING.md`, `i18n/id/SECURITY.md`, `i18n/id/SUPPORT.md`, `i18n/id/ROADMAP.md`, `i18n/id/AGENTS.md` diselaraskan dengan versi Inggris.
- `i18n/id/docs/how-to-use.md`, `i18n/id/docs/ai-instructions.md`, `i18n/id/docs/glossary.md` diselaraskan dengan versi Inggris.
- `docs/about.md` diperbarui: deskripsi, topik, audiens.
- `.github/PULL_REQUEST_TEMPLATE.md` memakai checklist verifikasi.

### Dihapus

- `integra.zip` — snapshot basi dari isi yang sama.
- Template issue Markdown lama, diganti form YAML.

## [1.0.0] — 2026-11-26

### Ditambahkan

- 1006 item checklist di enam bagian: shell global, landing/marketing, onboarding, dashboard, developer-facing, lintas-potong.
- `data/checklist.json` sebagai sumber terstruktur.
- Enam file `checklist/*.md`.
- `i18n/id/docs/how-to-use.md`, `i18n/id/docs/glossary.md`, `i18n/id/docs/ai-instructions.md`.
- `LICENSE` MIT.
