## Ringkasan

<!-- Apa yang diubah dan mengapa. Satu atau dua kalimat. -->

## Jenis perubahan

- [ ] Item checklist ditambah
- [ ] Item checklist dihapus atau diganti nama
- [ ] Koreksi koreksi/ejaan/duplikat
- [ ] Dokumen
- [ ] Skrip atau CI

## Bagian yang tersentuh

- [ ] 01 Shell global
- [ ] 02 Landing / marketing
- [ ] 03 Onboarding
- [ ] 04 Dashboard aplikasi
- [ ] 05 Developer-facing
- [ ] 06 Lintas-potong

## Bukti

<!-- Untuk item baru: contoh produk yang sudah melakukannya. Untuk koreksi duplikat: item apa yang dianggap sama. -->

## Verifikasi

- [ ] `python3 scripts/validate.py` lulus
- [ ] `python3 scripts/build_context.py` dijalankan kalau `data/checklist.json` berubah
- [ ] `python3 -m unittest discover -s tests -v` lulus
- [ ] Perubahan `data/checklist.json` disertai perubahan di `checklist/*.md`
- [ ] Satu topik saja dalam PR ini
