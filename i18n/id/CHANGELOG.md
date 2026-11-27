# Changelog

Perubahan penting di repo ini. Format mengikuti [Keep a Changelog](https://keepachangelog.com/id/1.1.0/); versi mengikuti [Semantic Versioning](https://semver.org/lang/id/). Item checklist dan struktur data adalah bagian dari API: menambah item = minor, menghapus atau mengganti nama item = major.

English: [`CHANGELOG.md`](../../CHANGELOG.md)

## [Unreleased]

### Ditambahkan

- `i18n/id/AGENTS.md` — aturan kerja untuk AI agent yang membaca repo ini.
- `context/integra-context.md` — konteks satu file, hasil `scripts/build_context.py`.
- `i18n/id/docs/prompt-templates.md` — prompt siap tempel per pekerjaan.
- `docs/assets/` — banner, diagram alur, dan chart status (SVG lokal, tanpa aset eksternal).
- `scripts/validate.py` — struktur, konsistensi angka README, item duplikat, tautan mati.
- `scripts/build_context.py` — regenerasi konteks, mode `--check` untuk CI.
- `scripts/export.py` — ekspor CSV, JSON, dan Markdown per bagian.
- `tests/test_validate.py` — 10 test unittest standard library.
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
