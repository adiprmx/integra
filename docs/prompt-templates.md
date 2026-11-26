# Template Prompt untuk AI Agent

Template siap tempel. Ganti bagian dalam `<kurung sudut>`. Semua contoh menganggap AI bisa membaca URL.

## 0. Konteks dasar — tempel di awal setiap sesi

```text
Kamu sedang membangun <nama produk>: <satu kalimat produk ini>.
Target pengguna: <siapa>. Tahap sekarang: <prototipe / beta / produksi>.

Baca konteks proyek ini dulu:
https://raw.githubusercontent.com/adiprmx/integra/main/context/integra-context.md

Aturan:
- Kerjakan hanya bagian yang relevan dengan tugas di bawah.
- Jangan menambah fitur di luar checklist tanpa bertanya.
- Kalau item yang diminta belum ada di checklist, bilang "tidak ada di checklist"
  dan usulkan penambahan, jangan diam-diam menambah.
- Sebut nomor bagian (01–06) setiap kali merujuk item.
```

## 1. Membangun landing page (bagian 02)

```text
Baca https://raw.githubusercontent.com/adiprmx/integra/main/checklist/02-landing-marketing.md

Bangun landing page untuk <produk> (<target pengguna>, <nilai utama>).
Mulai dari item berstatus Belum, urut dari Urutan nomor 1.
Untuk tiap item yang kamu kerjakan:
1. sebut nama item dan nomor urutnya,
2. tulis kode komponennya,
3. sebut cara membuktikan item itu benar-benar berfungsi.
Jangan kerjakan item yang sudah berstatus Punya.
```

## 2. Membangun onboarding (bagian 03)

```text
Baca https://raw.githubusercontent.com/adiprmx/integra/main/checklist/03-onboarding.md

Rancang alur onboarding <produk> dari signup sampai aksi pertama yang bernilai
(time-to-value). Sertakan wizard, email flow, dan empty state pertama.
Setiap langkah harus merujuk ke item di bagian 03. Sebut nomor itemnya.
Tandai langkah yang butuh backend, dan yang bisa diselesaikan di frontend saja.
```

## 3. Membangun dashboard (bagian 04)

```text
Baca https://raw.githubusercontent.com/adiprmx/integra/main/checklist/04-dashboard-aplikasi.md

Bangun dashboard untuk <produk>. Ikuti item bagian 04 urut dari Urutan nomor 1.
Sebutkan untuk tiap layar: data yang dibutuhkan, endpoint yang dipanggil,
state kosong, state error, dan state loading.
Jangan mengarang endpoint yang belum ada — tandai "endpoint belum ada" bila perlu.
```

## 4. Membangun halaman developer (bagian 05)

```text
Baca https://raw.githubusercontent.com/adiprmx/integra/main/checklist/05-developer-facing.md

Bangun halaman developer-facing: API key, contoh request per endpoint,
playground, webhook, dan status halaman. Setiap item harus merujuk ke
item di bagian 05. Kalau spesifikasi API belum ada, tulis kontrak minimal
(endpoint, method, parameter, contoh respons) sebelum menulis UI.
```

## 5. Audit produk — format wajib

```text
Baca https://raw.githubusercontent.com/adiprmx/integra/main/checklist/<nomor>-<nama-bagian>.md

Audit <produk> pada bagian <nomor>. Untuk setiap item, tentukan status:
- Punya: ada dan terbukti berfungsi.
- Belum: tidak ada, atau ada tapi tidak berfungsi.

Jangan memberi status Punya tanpa bukti (screenshot, kode, atau perilaku yang teramati).

Jawab persis dalam format ini:
Bagian: <nomor> <nama bagian>
Punya: <jumlah>
Belum: <jumlah>
Urutan:
1. <nama item>
2. <nama item>
```

## 6. Menilai kesiapan sebelum rilis

```text
Baca https://raw.githubusercontent.com/adiprmx/integra/main/context/integra-context.md

Nilai kesiapan <produk> untuk diluncurkan. Hitung skor tiap bagian
(Punya dibagi total item). Jangan menjumlahkan skor semua bagian menjadi satu
angka — laporkan per bagian.

Lalu jawab tiga hal:
1. Bagian dengan risiko terbesar bila diluncurkan sekarang, beserta alasannya.
2. Tiga item yang wajib dibereskan lebih dulu, dengan nomor bagian.
3. Item yang boleh ditunda, dan alasannya.
```

## 7. Menjaga konsistensi antar agent

Kalau beberapa AI dipakai untuk produk yang sama, tempel ini di setiap sesi supaya jawabannya tidak saling bertentangan:

```text
Sumber kebenaran proyek ini adalah repo integra versi <versi/commit>.
Jangan mengubah daftar item, jangan menambah bagian.
Kalau kamu butuh item yang tidak ada, tulis usulannya di akhir jawaban
dengan label "usulan item baru", jangan langsung dipakai seolah-olah sudah ada.
```
