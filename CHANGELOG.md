# Changelog

Semua perubahan penting di repo ini dicatat di file ini.

Format mengikuti [Keep a Changelog](https://keepachangelog.com/id/1.1.0/). Versi mengikuti [Semantic Versioning](https://semver.org/lang/id/): item checklist dan struktur data dianggap bagian dari API, jadi penambahan item = minor, penghapusan atau penggantian nama item = major.

## [Unreleased]

### Ditambahkan

- `AGENTS.md` — aturan kerja untuk AI agent yang membaca repo ini.
- `context/integra-context.md` — satu file konteks ringkas, hasil generate `scripts/build_context.py`.
- `docs/prompt-templates.md` — template prompt per jenis pekerjaan.
- `scripts/validate.py` — validasi struktur JSON, konsistensi tabel README, dan duplikat item.
- `scripts/build_context.py` — regenerasi file konteks.
- Workflow CI `.github/workflows/validate.yml`.
- `CODE_OF_CONDUCT.md`, `SECURITY.md`, `SUPPORT.md`, `ROADMAP.md`, `CITATION.cff`.
- Issue form: bug, usulan item, koreksi item.
- `docs/assets/`: banner, diagram alur, dan chart status (SVG lokal, tanpa aset eksternal).

### Diubah

- `README.md` ditulis ulang dalam bahasa Inggris untuk audiens global, disertai visual dan definisi tegas Item / Have / Missing / Order.
- `CONTRIBUTING.md` diperjelas: alur PR, format commit, hal yang diperiksa CI.
- `ABOUT.md` diperbarui: deskripsi, topik, dan audiens.
- `.github/PULL_REQUEST_TEMPLATE.md` memakai checklist verifikasi.

## [1.0.0] — 2026-11-26

### Ditambahkan

- 1006 item checklist dalam 6 bagian: shell global, landing/marketing, onboarding, dashboard aplikasi, developer-facing, lintas-potong.
- `data/checklist.json` sebagai sumber data terstruktur.
- Enam file `checklist/*.md`.
- `docs/how-to-use.md`, `docs/glossary.md`, `docs/ai-instructions.md`.
- `LICENSE` MIT.
