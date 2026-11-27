# Roadmap

English: [`ROADMAP.md`](../../ROADMAP.md)

Arah: menjadi file konteks yang dibaca AI sebelum membangun produk web. Checklist sudah ada; pekerjaan berikutnya adalah membuatnya makin mudah dipakai mesin dan manusia.

## Sekarang — v1.x

- [x] 1006 item di enam bagian, konsisten antara JSON dan Markdown
- [x] `i18n/id/AGENTS.md` sebagai aturan kerja AI agent
- [x] `context/integra-context.md` sebagai satu file konteks siap tempel
- [x] Validator otomatis di CI
- [x] Dokumentasi dua bahasa (Inggris dan Indonesia)
- [x] Issue form, PR template, kode etik, kebijakan keamanan

## Berikutnya — v1.1

- [ ] Rapikan entri Have dan Missing yang tidak lagi cocok persis dengan item (85 peringatan validator saat ini)
- [ ] Validasi `data/schema.json` dijalankan di CI, bukan hanya dokumentasi
- [ ] Ekspor CSV dan Markdown per bagian untuk spreadsheet
- [ ] Template prompt untuk produk mobile dan desktop

## Berikutnya — v1.2

- [ ] Teks item bahasa Inggris berdampingan dengan Indonesia (`data/checklist.en.json`), item per item
- [ ] Skrip audit interaktif: jawab Have atau Missing per item, hasilkan laporan Markdown
- [ ] Skor per bagian dihitung dan ditulis ke `context/integra-context.md`
- [ ] Situs statis dari `data/checklist.json`, tanpa backend

## Mungkin — v2

- [ ] Item dikelompokkan per peran: founder, PM, engineer, designer
- [ ] Prioritas antar bagian yang sadar ketergantungan, bukan hanya di dalam bagian
- [ ] Paket npm kecil berisi data untuk tooling lain

## Di luar cakupan

- Aplikasi berjalan atau SaaS untuk mengelola checklist
- Login, database, atau backend apa pun
- Dependency pihak ketiga di repo ini

## Cara mengusulkan

Buka issue berlabel `roadmap`. Sertakan alasan, siapa yang terbantu, dan seberapa kecil perubahannya. Usulan yang menambah dependency akan ditolak.
