# Roadmap

English: [`ROADMAP.md`](../../ROADMAP.md)

Arah: menjadi file konteks yang dibaca AI sebelum membangun produk web. Checklist sudah ada; pekerjaan berikutnya adalah membuatnya makin mudah dipakai mesin dan manusia.

## Sekarang — v2

- [x] 789 item di enam bagian, konsisten antara JSON dan Markdown
- [x] Rombak v2: 1006 item dideduplikasi jadi 789 kemampuan unik, satu item satu bagian, Have/Missing terpetakan persis per item (validator error bila tidak cocok), item AI/LLM dan konteks Indonesia ditambahkan
- [x] `AGENTS.md` sebagai aturan kerja AI agent
- [x] `context/integra-context.md` sebagai satu file konteks siap tempel
- [x] Validator otomatis di CI
- [x] Dokumentasi dua bahasa (Inggris dan Indonesia)
- [x] Issue form, PR template, kode etik, kebijakan keamanan

## Berikutnya — v2.1

- [ ] Validasi `data/schema.json` dijalankan di CI, bukan hanya dokumentasi
- [x] Ekspor CSV dan Markdown per bagian untuk spreadsheet
- [ ] Template prompt untuk produk mobile dan desktop

## Berikutnya — v2.2

- [ ] Teks item bahasa Inggris berdampingan dengan Indonesia (`data/checklist.en.json`), item per item
- [ ] Skrip audit interaktif: jawab Have atau Missing per item, hasilkan laporan Markdown
- [ ] Skor per bagian dihitung dan ditulis ke `context/integra-context.md`
- [ ] Situs statis dari `data/checklist.json`, tanpa backend

## Mungkin — v3

- [ ] Item dikelompokkan per peran: founder, PM, engineer, designer
- [ ] Prioritas antar bagian yang sadar ketergantungan, bukan hanya di dalam bagian
- [ ] Paket npm kecil berisi data untuk tooling lain

## Di luar cakupan

- Aplikasi berjalan atau SaaS untuk mengelola checklist
- Login, database, atau backend apa pun
- Dependency pihak ketiga di repo ini

## Cara mengusulkan

Buka issue berlabel `roadmap`. Sertakan alasan, siapa yang terbantu, dan seberapa kecil perubahannya. Usulan yang menambah dependency akan ditolak.
