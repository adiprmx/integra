# Template prompt

English: [`docs/prompt-templates.md`](../../../docs/prompt-templates.md)

Prompt siap tempel. Ganti isi `<kurung sudut>`. Semua contoh menganggap model bisa membuka URL.

## 0. Konteks dasar — tempel di awal setiap sesi

```text
Kamu sedang membangun <nama produk>: <satu kalimat tentang produknya>.
Target pengguna: <siapa>. Tahap: <prototipe / beta / produksi>.

Baca konteks proyek ini lebih dulu:
https://raw.githubusercontent.com/adiprmx/integra/main/context/integra-context.md

Aturan:
- Kerjakan hanya bagian yang relevan dengan tugas di bawah.
- Jangan menambah fitur di luar checklist tanpa bertanya.
- Kalau item yang diminta tidak ada di checklist, bilang "tidak ada di checklist"
  dan usulkan. Jangan menambahkannya diam-diam.
- Sebut nomor bagian (01-06) setiap merujuk item.
```

## 1. Membangun landing page (bagian 02)

```text
Baca https://raw.githubusercontent.com/adiprmx/integra/main/checklist/02-landing-marketing.md

Bangun landing page untuk <produk> (<target pengguna>, <nilai utama>).
Mulai dari item Missing, mengikuti Order bagian itu, dari nomor 1.
Untuk setiap item yang dikerjakan:
1. sebut nama item dan nomor urutnya,
2. tulis kode komponennya,
3. sebutkan cara membuktikan item itu berfungsi.
Lewati item yang sudah Have.
```

## 2. Membangun onboarding (bagian 03)

```text
Baca https://raw.githubusercontent.com/adiprmx/integra/main/checklist/03-onboarding.md

Rancang onboarding <produk> dari pendaftaran sampai nilai pertama (time-to-value).
Sertakan wizard, alur email, dan empty state pertama.
Setiap langkah wajib menyebut item dari bagian 03.
Tandai tiap langkah: hanya frontend, atau butuh backend.
```

## 3. Membangun dashboard (bagian 04)

```text
Baca https://raw.githubusercontent.com/adiprmx/integra/main/checklist/04-dashboard-aplikasi.md

Bangun dashboard <produk>, mengikuti Order bagian 04 dari nomor 1.
Untuk setiap layar sebutkan: data yang dibutuhkan, endpoint yang dipanggil,
empty state, error state, dan loading state.
Jangan mengarang endpoint. Kalau belum ada, tulis "endpoint belum ada".
```

## 4. Membangun halaman developer (bagian 05)

```text
Baca https://raw.githubusercontent.com/adiprmx/integra/main/checklist/05-developer-facing.md

Bangun permukaan developer: API key, contoh per endpoint, playground,
webhook, dan status page. Setiap item wajib menyebut item dari bagian 05.
Kalau kontrak API belum ada, tulis kontrak minimal dulu
(endpoint, method, parameter, contoh respons) sebelum UI apa pun.
```

## 5. Audit produk — format wajib

```text
Baca https://raw.githubusercontent.com/adiprmx/integra/main/checklist/<nomor>-<nama-bagian>.md

Audit <produk> untuk bagian <nomor>. Untuk tiap item tentukan:
- Have: ada dan berfungsi.
- Missing: tidak ada, atau ada tapi rusak.

Jangan pernah menandai Have tanpa bukti (screenshot, kode, atau perilaku yang teramati).

Jawab persis dengan format ini:
Bagian: <nomor> <nama bagian>
Have: <jumlah>
Missing: <jumlah>
Order:
1. <nama item>
2. <nama item>
```

## 6. Menilai kesiapan rilis

```text
Baca https://raw.githubusercontent.com/adiprmx/integra/main/context/integra-context.md

Nilai kesiapan <produk> untuk diluncurkan. Hitung skor tiap bagian
(Have ÷ jumlah item). Jangan menjumlahkan semua bagian jadi satu angka.

Lalu jawab tiga hal:
1. Bagian dengan risiko terbesar bila diluncurkan sekarang, dan alasannya.
2. Tiga item yang wajib dibereskan lebih dulu, beserta nomor bagiannya.
3. Item yang boleh ditunda, dan alasannya.
```

## 7. Menjaga beberapa agent tetap konsisten

Kalau lebih dari satu model mengerjakan produk yang sama, tempel ini di setiap sesi supaya jawabannya tidak menyimpang:

```text
Sumber kebenaran proyek ini adalah repo integra versi <versi atau commit>.
Jangan mengubah daftar item, jangan menambah bagian.
Kalau kamu butuh item yang tidak ada, tulis di akhir jawaban
dengan label "usulan item baru". Jangan diperlakukan seolah sudah ada.
```
