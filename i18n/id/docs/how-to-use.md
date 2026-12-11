# Cara pakai

English: [`docs/how-to-use.md`](../../../docs/how-to-use.md)

Checklist ini mengaudit satu produk: apa yang ada, apa yang belum, dan apa yang dikerjakan lebih dulu. **789 item** dalam **enam bagian**:

| No | Bagian |
|---|---|
| 01 | Shell global |
| 02 | Landing / marketing |
| 03 | Onboarding |
| 04 | Dashboard |
| 05 | Developer-facing |
| 06 | Lintas-potong |

Status repo saat ini: **38 Have, 751 Missing**.

<img src="assets/alur.svg" alt="Send the context, pick one section, work the order" width="100%">

## Format hasil

Setiap audit melaporkan tiga kolom:

- **Have** — item ada dan berfungsi di produk.
- **Missing** — item tidak ada, setengah jadi, atau rusak.
- **Order** — prioritas item Missing, nomor 1 paling awal.

Satu item satu status. Jangan menandai Have tanpa memeriksa produknya langsung.

## Pakai untuk produkmu sendiri

Status di repo ini milik satu produk. Reset, lalu audit produkmu per bagian:

```bash
python3 scripts/audit.py --reset        # 0 Have, 789 Missing
python3 scripts/audit.py --section 03   # y/n per item; ragu berarti Missing
python3 scripts/validate.py             # semuanya tetap konsisten
```

Skrip menulis `data/checklist.json`, men-generate ulang file checklist dan
konteks, dan memperbarui tabel README. Sesudahnya susun ulang Order tiap
bagian menurut dampak ke pengguna.

## Audit 10 menit

### Menit 0–2: pilih bagian

1. Ambil satu bagian (01–06). Satu audit mencakup satu bagian.
2. Buka filenya di `checklist/`, misalnya `checklist/01-shell-global.md`.
3. Siapkan produknya: buka, login bila perlu.

### Menit 2–7: tandai Have atau Missing

1. Baca item dari atas ke bawah.
2. Buktikan setiap item di produk: buka halamannya, klik, jalankan alurnya.
3. Tandai **Have** kalau ada dan berfungsi. Tandai **Missing** kalau tidak ada atau rusak.
4. Kalau ragu, tandai **Missing** dan catat alasannya. Jangan menebak.
5. Jangan menambah item saat mengaudit. Catat terpisah, lalu usulkan lewat issue form.

### Menit 7–9: susun Order

1. Kumpulkan semua item Missing di bagian itu.
2. Urutkan menurut dampak ke pengguna: yang menahan pemakaian inti paling dulu.
3. Beri nomor 1, 2, 3. Item Have tidak pernah masuk Order.
4. Kalau dua item sama penting, kerjakan yang lebih cepat.

### Menit 9–10: laporkan

```text
Bagian: 01 Shell global
Have: <jumlah>
Missing: <jumlah>
Order:
1. <nama item>
2. <nama item>
3. <nama item>
```

Sebut nomor bagian (01–06), bukan hanya namanya. Sertakan jumlahnya. Tempat menyimpan laporan urusan tim; file ini hanya menetapkan formatnya.

## Skor

Skor bagian = `Have ÷ jumlah item bagian itu`.

Jangan menjumlahkan skor bagian menjadi satu angka. Bagian yang lengkap tidak menutupi bagian yang kosong.

Contoh: bagian 01 punya 6 dari 87 item = 6,9%. Persentase itu yang dipakai untuk memutuskan prioritas. Angka 6,4% seluruh repo adalah konteks, bukan target.

## Ekspor ke spreadsheet

```bash
python3 scripts/export.py --format csv > checklist.csv
python3 scripts/export.py --format csv --section 03 > onboarding.csv
python3 scripts/export.py --format json --section 05
```

Status item di ekspor: `have`, `missing`, atau `unknown` (item belum masuk daftar mana pun).

## Untuk AI agent

Agent yang membantu audit wajib mengikuti [`ai-instructions.md`](ai-instructions.md). Istilah dijelaskan di [`glossary.md`](glossary.md). Prompt siap tempel ada di [`prompt-templates.md`](prompt-templates.md).
