# 05. Developer-facing

134 item — 5 Punya, 129 Belum.

File ini dihasilkan otomatis oleh `scripts/build_context.py` dari `data/checklist.json`. Jangan diedit manual; ubah JSON-nya, lalu jalankan generatornya.

## Item

- [x] halaman pengelolaan API key
- [ ] pembuatan API key baru
- [ ] penggantian nama API key
- [ ] pencabutan API key
- [ ] awalan API key yang membedakan kunci publik dan rahasia
- [ ] masa berlaku dan kedaluwarsa API key
- [ ] cakupan izin API key per endpoint
- [ ] rotasi API key terjadwal
- [ ] rotasi API key melalui API
- [ ] daftar alamat IP yang diizinkan untuk API key
- [ ] pembuatan endpoint webhook
- [ ] penyuntingan endpoint webhook
- [ ] penghapusan endpoint webhook
- [ ] katalog jenis peristiwa webhook
- [ ] pengiriman peristiwa uji webhook
- [ ] log pengiriman webhook dengan isi permintaan dan respons
- [ ] percobaan ulang pengiriman webhook secara otomatis dengan backoff
- [ ] percobaan ulang pengiriman webhook secara manual
- [ ] tanda tangan HMAC pada setiap pengiriman webhook
- [ ] rotasi rahasia penandatanganan webhook
- [ ] validasi URL endpoint webhook termasuk perlindungan SSRF
- [x] playground API interaktif untuk mencoba endpoint
- [ ] editor permintaan playground untuk header dan isi JSON
- [ ] tautan playground yang dapat dibagikan
- [ ] riwayat permintaan playground
- [ ] impor dan ekspor permintaan playground dalam format curl
- [x] dokumentasi API yang dihasilkan dari OpenAPI
- [ ] unduhan spesifikasi OpenAPI dalam JSON dan YAML
- [ ] pencarian dalam dokumentasi API
- [ ] contoh permintaan dan respons untuk setiap endpoint
- [ ] penjelajah skema respons endpoint
- [ ] panduan memulai cepat untuk developer
- [ ] resep integrasi untuk kasus penggunaan umum
- [ ] panduan pemecahan masalah integrasi API
- [ ] dokumentasi API dalam format Markdown yang dapat dibaca LLM
- [ ] berkas llms.txt untuk produk sendiri
- [ ] SDK resmi JavaScript dan TypeScript
- [ ] SDK resmi Python
- [ ] SDK resmi Go
- [ ] koleksi Postman resmi
- [ ] pembuatan kode klien dari OpenAPI
- [ ] pembuatan tipe TypeScript dari OpenAPI
- [ ] contoh aplikasi yang menggunakan SDK
- [ ] catatan perubahan setiap rilis SDK
- [ ] alat baris perintah resmi untuk API
- [ ] lingkungan sandbox terpisah dari produksi
- [ ] kunci sandbox terpisah dari kunci produksi
- [ ] data contoh realistis di sandbox
- [ ] server mock untuk pengujian tanpa memanggil API produksi
- [ ] indikator visual lingkungan sandbox yang sedang aktif
- [ ] pengujian API otomatis dalam CI
- [ ] pengujian kontrak API terhadap konsumen
- [ ] batas laju permintaan global
- [ ] batas laju permintaan per endpoint
- [ ] batas laju permintaan per API key
- [x] header batas laju pada setiap respons API
- [ ] header Retry-After saat batas laju tercapai
- [ ] tampilan sisa kuota dan waktu reset kuota
- [ ] peringatan saat penggunaan mendekati batas laju
- [ ] batas ukuran payload permintaan yang terdokumentasi
- [ ] batas waktu permintaan yang terdokumentasi
- [ ] batas unggahan berkas yang terdokumentasi
- [ ] katalog kode error API yang dapat dicari
- [ ] format error standar problem+json
- [ ] pesan error yang menyebut penyebab dan cara perbaikan
- [ ] kebijakan versi API yang terdokumentasi
- [ ] pemberitahuan penghentian versi API sebelum tanggal sunset
- [ ] panduan migrasi antar versi API
- [ ] header peringatan deprecation pada respons API
- [ ] catatan perubahan API per rilis
- [ ] idempotensi untuk permintaan yang mengubah data
- [ ] konvensi paginasi yang konsisten
- [ ] konvensi pengurutan dan penyaringan yang konsisten
- [ ] validasi permintaan dengan pesan kesalahan per kolom
- [ ] kebijakan CORS yang terdokumentasi
- [ ] dukungan ETag untuk permintaan bersyarat
- [ ] kompresi respons API
- [ ] ID permintaan pada setiap respons untuk penelusuran
- [ ] otorisasi per objek untuk mencegah BOLA
- [ ] pengujian keamanan API berdasarkan OWASP API Security Top 10
- [ ] autentikasi OAuth 2.0 dengan PKCE untuk aplikasi pihak ketiga
- [ ] cakupan izin OAuth yang granular
- [ ] endpoint batch untuk operasi massal
- [ ] pekerjaan asinkron dengan status yang dapat diperiksa
- [ ] spesifikasi AsyncAPI untuk peristiwa asinkron
- [x] aliran peristiwa real-time melalui SSE
- [ ] aliran peristiwa real-time melalui WebSocket
- [ ] penyaringan aliran peristiwa berdasarkan jenis peristiwa
- [ ] status kesehatan dan latensi per endpoint
- [ ] halaman status API publik
- [ ] langganan pemberitahuan perubahan status API
- [ ] integrasi model LLM dengan konfigurasi per fitur
- [ ] streaming respons LLM yang dapat dibatalkan pengguna
- [ ] fallback otomatis antar model LLM saat model utama gagal
- [ ] batas biaya token LLM per pengguna
- [ ] eval kualitas keluaran LLM dengan dataset uji
- [ ] guardrail terhadap prompt injection
- [ ] moderasi konten masukan dan keluaran LLM
- [ ] embedding dan pencarian vektor untuk data produk
- [ ] server MCP agar produk dapat dipanggil AI agent
- [ ] umpan balik kualitas jawaban LLM dari pengguna
- [ ] redaksi data pribadi sebelum dikirim ke model LLM
- [ ] laporan ketersediaan API per bulan untuk pelanggan
- [ ] kredit layanan otomatis saat SLA API tidak tercapai
- [ ] jendela pemeliharaan API yang diumumkan ke developer
- [ ] riwayat insiden API dengan akar penyebab dan tindak lanjut
- [ ] API untuk membuat dan menonaktifkan kode kupon
- [ ] API untuk memvalidasi kupon sebelum pembayaran
- [ ] API untuk membaca saldo dan riwayat komisi mitra
- [ ] API untuk menerbitkan dan mengunduh faktur pelanggan
- [ ] API untuk menghitung pajak transaksi per wilayah
- [ ] webhook peristiwa pembayaran berhasil dan gagal
- [ ] webhook peristiwa langganan berubah paket
- [ ] ekspor data pelanggan melalui API dalam format terbuka
- [ ] impor data massal melalui API dengan laporan baris gagal
- [ ] API untuk mengelola anggota dan peran dalam workspace
- [ ] API untuk membaca log audit workspace
- [ ] token akses berumur pendek untuk integrasi server ke server
- [ ] daftar aplikasi pihak ketiga yang terhubung ke akun
- [ ] pencabutan akses aplikasi pihak ketiga dari akun
- [ ] kuota penggunaan API per paket langganan
- [ ] peringatan kuota API melalui webhook dan email
- [ ] tagihan kelebihan penggunaan API yang terperinci per endpoint
- [ ] dataset eval LLM yang berversi dan dapat dibandingkan antar rilis
- [ ] pengukuran biaya token LLM per fitur dan per pelanggan
- [ ] cache respons LLM untuk permintaan yang berulang persis
- [ ] batas konkurensi permintaan LLM per pelanggan
- [ ] jejak prompt dan respons LLM yang dapat ditelusuri untuk audit
- [ ] pengujian regresi kualitas LLM sebelum rilis model baru
- [ ] API untuk mengelola embedding dan indeks vektor pelanggan
- [ ] umpan perubahan data pelanggan untuk sinkronisasi sistem luar
- [ ] replay peristiwa webhook dari rentang waktu tertentu
- [ ] simulasi kegagalan API di sandbox untuk menguji penanganan error
- [ ] sertifikasi integrasi mitra sebelum akses produksi diberikan

## Urutan pengerjaan

1. pembuatan endpoint webhook
2. tanda tangan HMAC pada setiap pengiriman webhook
3. log pengiriman webhook dengan isi permintaan dan respons
4. lingkungan sandbox terpisah dari produksi
5. katalog kode error API yang dapat dicari
6. kebijakan versi API yang terdokumentasi
7. otorisasi per objek untuk mencegah BOLA
8. idempotensi untuk permintaan yang mengubah data
9. SDK resmi JavaScript dan TypeScript
10. server MCP agar produk dapat dipanggil AI agent
