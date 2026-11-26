# Roadmap

Arah repo ini: menjadi bahan konteks standar yang dibaca AI sebelum membangun produk web. Checklist sudah ada; yang berikutnya adalah membuatnya makin mudah dipakai mesin dan manusia.

## Sekarang — v1.x

- [x] 1006 item dalam 6 bagian, konsisten antara JSON dan Markdown
- [x] `AGENTS.md` sebagai aturan kerja untuk AI agent
- [x] `context/integra-context.md` sebagai satu file konteks siap tempel
- [x] Validator otomatis di CI
- [x] Template issue, PR, kode etik, kebijakan keamanan

## Berikutnya — v1.1

- [ ] Rapikan entri `Punya`/`Belum` yang tidak lagi cocok persis dengan daftar item (peringatan validator)
- [ ] `data/schema.json` formal untuk `checklist.json`
- [ ] Ekspor CSV dan Markdown per bagian untuk spreadsheet
- [ ] Template prompt untuk mobile app dan desktop app

## Berikutnya — v1.2

- [ ] Skrip audit interaktif: jawab Punya/Belum per item, hasilkan laporan Markdown
- [ ] Skor per bagian dihitung otomatis dan dicetak ke `context/integra-context.md`
- [ ] Terjemahan bahasa Inggris dari dokumen inti (README dan `AGENTS.md`)
- [ ] Situs statis sederhana dari `data/checklist.json` (tanpa backend)

## Mungkin — v2

- [ ] Item per peran: founder, PM, engineer, designer
- [ ] Peta prioritas antar bagian (urutan yang bergantung pada tahap produk)
- [ ] Paket npm ringan berisi data, untuk dipakai tooling lain

## Di luar cakupan

- Aplikasi berjalan atau SaaS untuk mengelola checklist
- Sistem login, database, atau backend apa pun
- Dependency pihak ketiga di repo ini

## Cara mengusulkan perubahan roadmap

Buka issue dengan label `roadmap`. Sertakan alasan singkat, siapa yang terbantu, dan seberapa kecil perubahan yang dibutuhkan. Usulan yang menambah dependency akan ditolak.
