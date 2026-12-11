# Integra — konteks proyek

File ini dihasilkan otomatis oleh `scripts/build_context.py` dari `data/checklist.json`.
Jangan diedit manual. Repo: https://github.com/adiprmx/integra

## Apa ini

Konteks proyek dan checklist kelengkapan untuk membangun website dan aplikasi.
Dibuat supaya AI agent dan manusia memakai pemahaman yang sama tentang apa yang
dibangun, untuk siapa, dan apa yang masih kurang.

## Aturan pemakaian

1. Kerjakan hanya bagian yang relevan dengan tugas. Jangan mulai dari semua item.
2. Jangan menambah item di luar daftar ini tanpa bertanya. Kalau butuh, tulis sebagai usulan.
3. Status `Punya` (Have) hanya untuk item yang terbukti ada dan berfungsi. Ragu berarti Belum.
4. Satu item, satu status. Item Punya tidak masuk urutan.
5. Selalu sebut nomor bagian (01-06) saat merujuk item.
6. Skor dihitung per bagian: jumlah Punya dibagi jumlah item bagian itu.
   Jangan menggabungkan skor semua bagian menjadi satu angka.

## Infrastruktur — tiap lapisan tinggal di mana

Integra adalah dua separuh yang tersambung: checklist ini (apa yang harus
ada) dan riset fullstack-needs (di mana tiap lapisan tinggal: 160 kebutuhan
infrastruktur, 1.000 entri provider). Peta ringkasnya: docs/stack.md di repo
ini. Perburuan lengkapnya: https://github.com/adiprmx/fullstack-needs

Sebelum menulis kode, sebutkan stack sebagai tabel, satu baris per lapisan
yang dibutuhkan produk: hosting frontend/CDN, edge compute, runtime backend,
database, KV/cache, object storage, auth, realtime, antrean/cron, email,
pembayaran, pencarian, AI/LLM, egress/IP/proxy, DNS, observability, analitik.
Tiap baris: provider, plafon kuota, beban yang diperkirakan, jalur cadangan.
Aturan: kuota diukur sebelum beban ditaruh; tiap jalur kritis punya jalur
cadangan sejak hari pertama (combo/mix/rotate); jangan las mesin ke satu
host; free-forever mengalahkan free-trial; diagnosis dari kode error resmi.

## Ringkasan

| Section | Item | Punya | Belum |
|---|--:|--:|--:|
| 01-shell-global | 117 | 6 | 111 |
| 02-landing-marketing | 119 | 14 | 105 |
| 03-onboarding | 126 | 2 | 124 |
| 04-dashboard-aplikasi | 151 | 6 | 145 |
| 05-developer-facing | 134 | 5 | 129 |
| 06-lintas-potong | 143 | 5 | 138 |
| **Total** | **790** | **38** | **752** |

## Contents

## 01-shell-global

Shell global

Item: 117 — Punya 6, Belum 111.

### Item

- header produk tampil di semua halaman
- logo produk di header
- logo dapat diklik untuk kembali ke beranda
- navigasi utama di header
- penanda halaman aktif pada navigasi
- mega-menu untuk navigasi bercabang
- tombol hamburger di layar kecil
- drawer navigasi di layar kecil
- breadcrumb untuk halaman bertingkat
- breadcrumb dapat dibuka untuk naik ke tingkat atas
- tautan lompat ke konten utama
- tombol kembali ke atas halaman
- pencarian global dari header
- saran hasil saat mengetik pencarian global
- halaman hasil pencarian global
- penyaringan hasil pencarian global
- riwayat pencarian terakhir
- command palette dapat dibuka dengan pintasan keyboard
- command palette mencari halaman dan perintah
- command palette menampilkan halaman terakhir dikunjungi
- command palette menjalankan aksi cepat produk
- bantuan daftar pintasan keyboard
- lonceng notifikasi di header
- lencana jumlah notifikasi belum dibaca
- pusat notifikasi
- penyaringan notifikasi
- tandai semua notifikasi telah dibaca
- pengaturan notifikasi per jenis kejadian
- ringkasan notifikasi berkala melalui email
- notifikasi push ke perangkat
- menu pengguna di header
- avatar pengguna dengan cadangan inisial
- pengalih workspace di header
- pengalih akun di header
- indikator status layanan di header
- indikator status dapat diklik menuju detail status
- tombol asisten AI di header
- banner mode impersonasi admin
- peringatan sesi akan berakhir
- prompt memuat versi baru aplikasi
- sinkronisasi keadaan antar tab browser
- modal kabar fitur baru setelah rilis
- banner pengumuman produk
- pengumuman dapat ditutup pengguna
- arsip pengumuman produk
- prioritas tampilan pengumuman bersamaan
- pengalih tema terang dan gelap
- tema mengikuti pengaturan sistem operasi
- tema tersimpan untuk kunjungan berikutnya
- pemilih bahasa antarmuka
- bahasa terdeteksi otomatis dari browser
- bahasa pilihan tersimpan untuk kunjungan berikutnya
- format tanggal dan angka mengikuti bahasa terpilih
- banner persetujuan cookie
- pusat preferensi cookie
- preferensi cookie dapat dibuka lagi dari footer
- footer tampil di semua halaman
- footer memuat tautan produk dan perusahaan
- footer memuat tautan legal dan kebijakan
- footer memuat tautan komunitas dan media sosial
- formulir langganan buletin di footer
- wadah toast untuk pesan umpan balik
- indikator pemuatan global
- banner keadaan offline
- banner masa pemeliharaan
- judul tab browser berubah mengikuti halaman
- favicon menunjukkan status layanan
- posisi gulir dipulihkan saat kembali ke halaman
- tombol salin tautan halaman
- halaman 404 kustom dengan pencarian
- halaman 500 kustom dengan tombol coba lagi
- halaman 403 kustom
- halaman 429 kustom dengan hitung mundur coba lagi
- halaman pemeliharaan kustom dengan perkiraan selesai
- halaman offline kustom dengan tombol coba lagi
- fokus terperangkap di dalam drawer dan modal terbuka
- seluruh shell dapat dioperasikan dengan keyboard
- tombol menu mengumumkan keadaan terbuka ke teknologi bantu
- landmark halaman untuk teknologi bantu
- wilayah live screen reader untuk perubahan penting
- animasi shell menghormati preferensi gerak dikurangi
- target sentuh shell cukup besar untuk jari
- prompt memasang aplikasi web
- ikon aplikasi dan manifest web terpasang
- warna tema browser mengikuti tema produk
- tampilan menghormati safe-area perangkat
- banner membuka produk di aplikasi mobile
- halaman terakhir tetap terbuka saat perangkat offline
- aksi yang dilakukan saat offline masuk antrean sinkronisasi
- indikator antrean sinkronisasi yang belum terkirim
- indikator kualitas koneksi jaringan pengguna
- mode hemat data untuk koneksi lambat
- konten pilihan dapat diunduh untuk dibaca offline
- pintasan layar utama menuju halaman penting aplikasi
- produk dapat menerima bagikan dari aplikasi lain
- pengalih ukuran teks antarmuka
- mode kontras tinggi untuk keterbacaan
- indikator fokus keyboard terlihat jelas di semua elemen
- halaman tetap terbaca saat diperbesar dua kali lipat
- mode baca untuk halaman berisi teks panjang
- pencarian global dapat diisi dengan dikte suara
- tata letak mengikuti arah baca bahasa terpilih
- format mata uang mengikuti wilayah pengguna
- zona waktu pengguna terdeteksi dan ditampilkan
- pemutar media tetap berjalan saat berpindah halaman
- peta lokasi layanan terdekat dari posisi pengguna
- indikator jumlah pengguna yang sedang aktif
- lencana pencapaian tampil di menu pengguna
- bilah kemajuan kelengkapan profil di menu pengguna
- tombol mengundang teman dari menu pengguna
- kode undangan pribadi dapat disalin dari menu pengguna
- banner promosi musiman dengan hitung mundur
- kalender acara produk dapat dibuka dari header
- pengingat acara yang diikuti pengguna
- umpan balik getar pada aksi penting di perangkat mobile
- gestur usap untuk menutup drawer navigasi
- tombol aksi utama melayang di layar kecil

### Urutan pengerjaan

1. breadcrumb untuk halaman bertingkat
2. drawer navigasi di layar kecil
3. mega-menu untuk navigasi bercabang
4. pusat notifikasi
5. menu pengguna di header
6. halaman 404 kustom dengan pencarian
7. pemilih bahasa antarmuka
8. banner persetujuan cookie
9. halaman hasil pencarian global
10. indikator status dapat diklik menuju detail status

## 02-landing-marketing

Landing / marketing

Item: 119 — Punya 14, Belum 105.

### Item

- headline menyatakan proposisi nilai produk
- label kategori produk di atas headline
- subheadline menjelaskan manfaat utama produk
- visual produk di samping teks hero
- CTA primer di hero
- CTA sekunder di hero
- keterangan syarat mulai di dekat CTA hero
- tangkapan layar produk asli di halaman landing
- grid fitur utama produk
- ikon pendamping tiap fitur utama
- grid kategori produk
- tabel katalog produk
- tabel cakupan runtime yang didukung
- penjelasan cara kerja produk bertahap
- demo interaktif tanpa perlu mendaftar
- video demo produk dengan takarir
- tur produk terpandu
- sampel kode penggunaan produk
- tombol salin pada sampel kode
- seksi demo fitur AI produk
- deretan logo pelanggan
- testimoni pelanggan dengan nama dan peran
- studi kasus pelanggan dengan hasil terukur
- band statistik produk
- strip aktivitas langsung produk
- logo mitra dan liputan media
- ulasan pihak ketiga yang dapat diverifikasi
- direktori integrasi yang dapat dicari
- halaman detail tiap integrasi
- panduan pemasangan tiap integrasi
- kartu kasus penggunaan
- halaman kasus penggunaan
- halaman produk per segmen pengguna
- galeri templat kasus penggunaan
- kode awal untuk kasus penggunaan
- halaman harga produk
- tabel perbandingan fitur antar paket
- batas paket gratis dinyatakan terperinci
- pengalih harga bulanan dan tahunan
- penanda paket terpopuler
- harga tampil dalam mata uang lokal pengunjung
- keterangan pajak pada harga
- paket enterprise dengan jalur hubungi penjualan
- diskon pembayaran tahunan dinyatakan jelas
- program harga khusus dinyatakan jelas
- keterangan dapat berhenti berlangganan kapan saja
- jaminan uang kembali dinyatakan jelas
- tabel perbandingan dengan kompetitor
- halaman alternatif kompetitor
- perbandingan membangun sendiri melawan memakai produk
- kalkulator perkiraan biaya penggunaan
- panduan migrasi dari produk lain
- seksi tanya jawab yang dapat dibuka tutup
- pencarian di dalam tanya jawab
- tautan menghubungi dukungan dari tanya jawab
- formulir permintaan demo
- validasi isian formulir lead
- halaman terima kasih setelah formulir terkirim
- formulir daftar tunggu
- konfirmasi ganda langganan email
- CTA lengket di layar kecil
- tombol menghubungi melalui WhatsApp
- penjadwalan demo dengan tim penjualan
- alat gratis sebagai pintu masuk produk
- pendaftaran akses awal produk
- pelacakan konversi halaman landing
- atribusi kunjungan dari parameter UTM
- eksperimen A/B halaman landing
- halaman landing menyesuaikan kampanye pengunjung
- daftar artikel blog
- pencarian artikel blog
- artikel terkait di akhir artikel
- changelog publik produk
- langganan kabar changelog melalui email
- roadmap publik produk
- pengunjung dapat memberi suara pada roadmap
- status pengerjaan tiap butir roadmap
- halaman tentang tim produk
- halaman karier dan lowongan terbuka
- kit media dan aset merek untuk diunduh
- halaman keamanan dan kepatuhan produk
- halaman komunitas produk
- forum komunitas pengguna
- halaman webinar dan acara produk
- panduan produk yang dapat diunduh
- halaman landing dalam bahasa lain
- tautan mengunduh aplikasi mobile
- tombol bagikan halaman landing
- band CTA penutup halaman
- data terstruktur mesin pencari pada halaman publik
- halaman landing khusus tiap kota layanan
- glosarium istilah produk yang dapat dicari
- halaman program referral dengan syarat imbalan jelas
- halaman program afiliasi dengan komisi dinyatakan terbuka
- landing menyesuaikan kata kunci iklan pengunjung
- penilaian bintang pelanggan tampil di hero
- lencana sertifikasi dan penghargaan produk
- video testimoni pelanggan dengan takarir
- rekaman webinar dapat ditonton tanpa mendaftar
- tur virtual produk atau lokasi layanan
- peta cabang dan titik layanan produk
- kalender acara publik dengan pendaftaran peserta
- galeri karya pengguna yang dipamerkan publik
- papan peringkat pengguna teraktif publik
- tantangan komunitas berkala dengan hadiah dinyatakan
- podcast produk dapat didengarkan dari halaman landing
- laporan riset industri dapat diunduh gratis
- buku elektronik panduan dapat diunduh gratis
- templat gratis sebagai pintu masuk produk
- kalkulator penghematan biaya bagi calon pelanggan
- kuis interaktif untuk menilai kebutuhan pengunjung
- penilaian kesiapan digital pengunjung dengan hasil skor
- pernyataan aksesibilitas produk di halaman publik
- halaman landing menyesuaikan negara pengunjung
- mata uang harga mengikuti negara pengunjung secara otomatis
- seksi liputan media dengan tautan artikel asli
- jumlah pengguna aktif dinyatakan dengan sumber data
- garansi layanan dinyatakan dengan syarat tertulis
- halaman mitra resmi produk

### Urutan pengerjaan

1. headline menyatakan proposisi nilai produk
2. halaman harga produk
3. demo interaktif tanpa perlu mendaftar
4. formulir permintaan demo
5. deretan logo pelanggan
6. testimoni pelanggan dengan nama dan peran
7. tabel perbandingan dengan kompetitor
8. seksi tanya jawab yang dapat dibuka tutup
9. kalkulator perkiraan biaya penggunaan
10. halaman kasus penggunaan

## 03-onboarding

Onboarding

Item: 126 — Punya 2, Belum 124.

### Item

- daftar dengan email dan kata sandi
- masuk dengan email dan kata sandi
- masuk dengan Google
- masuk dengan GitHub
- masuk dengan Microsoft
- masuk dengan Apple
- tautan masuk sekali pakai lewat email
- kode OTP masuk lewat WhatsApp
- kode OTP masuk lewat SMS
- masuk dengan passkey
- SSO SAML untuk workspace perusahaan
- SSO OIDC untuk workspace perusahaan
- daftar hanya dengan undangan
- daftar masuk daftar tunggu sebelum akses dibuka
- ingat sesi masuk di perangkat tepercaya
- biometrik perangkat untuk masuk kembali
- tautkan beberapa akun login ke satu akun
- layar persetujuan akses aplikasi pihak ketiga
- validasi format email langsung saat mengetik
- penolakan email sekali pakai saat daftar
- penolakan domain email yang diblokir workspace
- captcha pada formulir daftar dan masuk
- batas percobaan masuk gagal sebelum penguncian sementara
- peringatan masuk dari perangkat atau lokasi baru
- persetujuan syarat layanan tercatat dengan versi dan waktu
- verifikasi alamat email setelah daftar
- kirim ulang email verifikasi
- tautan verifikasi email yang kedaluwarsa dengan aman
- verifikasi kepemilikan saat mengganti email
- verifikasi nomor telepon akun
- lupa kata sandi lewat tautan email
- atur ulang kata sandi lewat kode WhatsApp
- tautan atur ulang kata sandi yang kedaluwarsa dengan aman
- indikator kekuatan kata sandi saat membuat kata sandi
- penolakan kata sandi yang pernah bocor
- ganti kata sandi saat sudah masuk
- pemulihan akun saat akses email hilang
- pemulihan MFA saat authenticator hilang
- aktifkan MFA dengan aplikasi authenticator
- aktifkan MFA lewat SMS
- kode cadangan MFA yang bisa diunduh
- buat ulang kode cadangan MFA
- daftarkan passkey baru
- lihat daftar passkey terdaftar
- hapus passkey terdaftar
- ingat perangkat tepercaya agar MFA tidak diminta berulang
- lengkapi nama tampilan saat mulai
- unggah foto profil saat mulai
- pilih zona waktu saat mulai
- buat workspace pertama setelah daftar
- nama workspace yang bisa diubah saat pembuatan
- alamat slug workspace yang unik
- logo workspace saat pembuatan
- verifikasi domain perusahaan untuk workspace
- gabung otomatis ke workspace berdasarkan domain email terverifikasi
- undang anggota lewat email saat mulai
- tautan undangan yang bisa dibagikan
- masa berlaku undangan anggota
- undang banyak anggota sekaligus dari daftar email
- lihat undangan yang masih menunggu
- kirim ulang undangan anggota
- cabut undangan anggota yang belum diterima
- undang kolaborator tamu dari luar workspace
- impor undangan anggota dari berkas CSV
- bandingkan paket saat memilih paket awal
- mulai trial tanpa kartu pembayaran
- pengingat trial akan berakhir
- peringatan batas pemakaian selama trial
- pilih paket berbayar setelah trial berakhir
- panduan mulai cepat bertahap sampai aktivasi pertama
- perintah siap salin di panduan mulai cepat
- indikator kemajuan langkah panduan mulai cepat
- simpan draf langkah panduan dan lanjutkan nanti
- lewati langkah panduan dan kembali lagi nanti
- pengingat melanjutkan panduan yang belum selesai
- daftar periksa aktivasi dengan status tiap langkah
- tur interaktif fitur utama produk
- lewati tur interaktif
- data contoh agar produk tidak kosong saat pertama dibuka
- workspace demo dengan data contoh
- atur ulang data contoh ke keadaan awal
- peristiwa aktivasi pertama tercatat untuk diukur
- video tutorial memulai
- jadwalkan demo langsung dengan tim produk
- keadaan kosong yang mengarahkan pengguna ke langkah pertama
- email selamat datang setelah daftar
- rangkaian email panduan selama masa awal
- email panduan dalam bahasa pilihan pengguna
- berhenti berlangganan email panduan
- widget bantuan di dalam produk selama masa awal
- panduan di dalam produk sesuai konteks halaman
- pilih tujuan utama penggunaan saat mulai
- pilih peran pengguna saat mulai agar panduan menyesuaikan
- rekomendasi template workspace menurut jenis usaha
- poin penyelesaian untuk tiap langkah aktivasi
- lencana pencapaian setelah aktivasi pertama selesai
- level kemajuan pengguna selama masa awal
- tantangan harian untuk menyelesaikan penyiapan akun
- tautan referral pribadi setelah daftar
- masukkan kode referral saat daftar
- hadiah referral yang terlihat statusnya bagi pengundang
- undang teman dari daftar kontak perangkat
- gabung ke workspace dengan kode undangan
- minta persetujuan admin untuk bergabung ke workspace
- pilih peran anggota saat mengirim undangan
- atur batas akses tamu saat mengundang kolaborator
- beralih antar workspace setelah bergabung ke banyak workspace
- buat workspace tambahan dari akun yang sama
- impor data awal dari produk lain saat mulai
- hubungkan integrasi pertama dalam panduan mulai
- hubungkan kalender untuk penjadwalan otomatis
- pengingat kalender untuk sesi panduan terjadwal
- izin notifikasi push diminta pada momen yang relevan
- atur preferensi notifikasi saat mulai
- asisten percakapan untuk menjawab pertanyaan saat daftar
- tawaran bantuan manusia saat pengguna tersangkut di panduan
- pilih bahasa antarmuka saat mulai
- pilih mata uang tampilan saat mulai
- atur ukuran teks dan kontras saat mulai
- unduh data awal untuk dipakai tanpa koneksi
- sisa kuota trial yang terlihat selama masa awal
- rekomendasi paket berdasarkan jumlah anggota tim
- verifikasi identitas untuk fitur yang mewajibkannya
- lengkapi profil perusahaan untuk keperluan penagihan
- persetujuan pemrosesan data yang granular saat daftar
- cek ketersediaan nama pengguna secara langsung

### Urutan pengerjaan

1. daftar dengan email dan kata sandi
2. masuk dengan Google
3. verifikasi alamat email setelah daftar
4. lupa kata sandi lewat tautan email
5. aktifkan MFA dengan aplikasi authenticator
6. masuk dengan passkey
7. buat workspace pertama setelah daftar
8. undang anggota lewat email saat mulai
9. mulai trial tanpa kartu pembayaran
10. daftar periksa aktivasi dengan status tiap langkah

## 04-dashboard-aplikasi

Dashboard aplikasi

Item: 151 — Punya 6, Belum 145.

### Item

- ringkasan KPI utama di halaman awal dashboard
- grafik tren metrik utama
- pilihan rentang tanggal untuk analitik
- bandingkan metrik dengan periode sebelumnya
- pemakaian kuota terhadap batas paket
- peringatan pemakaian mendekati batas kuota
- proyeksi biaya dari pemakaian berjalan
- metrik latensi persentil
- tingkat galat layanan
- daftar sumber daya tersibuk
- umpan aktivitas langsung secara real-time
- status kesehatan layanan
- riwayat insiden layanan
- pengguna aktif harian dan bulanan
- skor kesehatan akun pelanggan
- aturan peringatan dengan ambang kustom
- riwayat peringatan yang pernah terpicu
- kanal peringatan yang bisa dipilih pengguna
- buat sumber daya inti produk
- ubah sumber daya inti produk
- hapus sumber daya inti produk
- tempat sampah dengan pemulihan data terhapus
- ubah banyak baris sekaligus
- hapus banyak baris sekaligus
- tabel data dengan pengurutan kolom
- tabel data dengan filter
- pencarian di dalam tabel data
- penomoran halaman tabel data
- pilih kolom tabel yang ditampilkan
- ekspor tabel data ke CSV
- tautan langsung ke tampilan tabel yang sudah terfilter
- simpan tampilan tabel untuk dipakai lagi
- bagikan tampilan tabel ke tim
- rincian baris data dalam panel samping
- formulir buat dan ubah dengan validasi sebaris
- simpan draf formulir otomatis
- impor data massal dari berkas CSV
- pemetaan kolom saat impor data
- laporan galat baris saat impor data
- riwayat perubahan tiap objek data
- alur persetujuan sebelum perubahan penting berlaku
- lampiran berkas pada objek data
- daftar anggota workspace
- hapus anggota dari workspace
- ubah peran anggota
- peran kustom dengan izin yang bisa diatur
- matriks izin per peran
- pindahkan kepemilikan workspace
- pindahkan kepemilikan konten anggota yang keluar
- cabut akses anggota yang keluar dari perusahaan
- peninjauan akses berkala untuk semua anggota
- wajibkan SSO untuk semua anggota workspace
- wajibkan MFA untuk semua anggota workspace
- daftar sesi aktif akun
- cabut sesi aktif tertentu
- keluar dari semua perangkat
- daftar aplikasi pihak ketiga yang terhubung
- cabut akses aplikasi pihak ketiga
- daftar IP yang diizinkan mengakses workspace
- halaman checkout untuk berlangganan
- paywall saat fitur berbayar diakses paket gratis
- bayar dengan QRIS
- bayar dengan virtual account bank
- bayar dengan e-wallet
- bayar dengan transfer bank
- bayar dengan kartu kredit atau debit
- kelola metode pembayaran tersimpan
- peringatan metode pembayaran akan kedaluwarsa
- ubah paket langganan naik atau turun
- pratinjau selisih biaya sebelum ubah paket
- perhitungan prorata saat ubah paket
- tagihan berdasarkan jumlah kursi pengguna
- tagihan berdasarkan pemakaian
- batas belanja maksimum yang bisa diatur
- jeda langganan sementara
- batalkan langganan
- masa tenggang data setelah langganan berakhir
- daftar invoice langganan
- unduh invoice dalam format PDF
- riwayat pembayaran langganan
- PPN tercantum pada invoice
- NPWP perusahaan pada invoice
- e-Faktur untuk transaksi yang memenuhi syarat
- alamat penagihan perusahaan
- harga dan tagihan dalam rupiah
- pengingat pembayaran gagal
- percobaan ulang pembayaran gagal otomatis
- sengketa pembayaran dan chargeback tercatat
- kredit saldo akun yang bisa dipakai membayar
- pengembalian dana yang statusnya terlihat
- pengaturan profil akun
- pengaturan keamanan akun
- pengaturan zona waktu dashboard
- ekspor data akun pribadi
- permintaan penghapusan data pribadi
- hapus akun permanen dengan konfirmasi kata sandi
- ubah nama workspace
- hapus workspace dengan konfirmasi kata sandi
- ekspor data workspace
- catatan audit tindakan penting di workspace
- filter catatan audit menurut pengguna
- ekspor catatan audit
- riwayat versi pengaturan workspace
- buat tiket dukungan dari dashboard
- daftar tiket dukungan beserta statusnya
- balas tiket dukungan
- lampiran tangkapan layar pada tiket dukungan
- target waktu respons dukungan menurut paket
- kirim umpan balik produk dari dashboard
- usulkan fitur dan beri suara pada usulan
- catatan perubahan produk di dalam dashboard
- laporan terjadwal lewat email
- tautan berbagi dashboard dengan masa berlaku
- atur ulang susunan widget dashboard
- tambah dan hapus widget dashboard
- pintasan keyboard di dashboard
- tampilan kalender untuk jadwal dan tenggat
- buat acara kalender dari dashboard
- acara berulang dengan pola pengulangan yang bisa diatur
- pengingat acara sebelum jadwal dimulai
- sinkronisasi kalender dengan layanan kalender eksternal
- undang peserta ke acara kalender
- poin aktivitas pengguna yang tercatat di dashboard
- lencana pencapaian untuk tonggak penggunaan
- papan peringkat aktivitas antar anggota tim
- rentetan hari aktif yang terlihat pengguna
- tantangan berkala dengan hadiah di dalam aplikasi
- saldo poin loyalitas yang bisa ditukar
- tingkat keanggotaan berdasarkan aktivitas atau belanja
- lacak undangan referral yang berhasil bergabung
- klaim hadiah referral dari dashboard
- asisten percakapan di dalam dashboard
- saran tindakan berikutnya berdasarkan data pengguna
- ringkasan otomatis aktivitas periode berjalan
- pengalih workspace untuk pengguna banyak workspace
- data tiap workspace terpisah dan tidak tercampur
- izin akses per proyek di dalam workspace
- izin akses per folder atau koleksi data
- komentar pada objek data dengan penyebutan anggota
- indikator anggota yang sedang melihat halaman yang sama
- penyuntingan bersama secara real-time
- penyelesaian konflik saat dua anggota mengubah data yang sama
- pusat notifikasi di dalam dashboard
- notifikasi push untuk peristiwa penting
- atur preferensi notifikasi per jenis peristiwa
- mode offline untuk membaca data dashboard
- antrean perubahan offline yang tersinkron saat koneksi kembali
- status sinkronisasi data yang terlihat pengguna
- tema gelap dan terang yang bisa dipilih pengguna
- atur ukuran teks dashboard untuk aksesibilitas
- navigasi dashboard sepenuhnya dengan keyboard

### Urutan pengerjaan

1. ringkasan KPI utama di halaman awal dashboard
2. pemakaian kuota terhadap batas paket
3. halaman checkout untuk berlangganan
4. bayar dengan QRIS
5. daftar invoice langganan
6. daftar anggota workspace
7. peran kustom dengan izin yang bisa diatur
8. catatan audit tindakan penting di workspace
9. buat sumber daya inti produk
10. tempat sampah dengan pemulihan data terhapus

## 05-developer-facing

Developer-facing

Item: 134 — Punya 5, Belum 129.

### Item

- halaman pengelolaan API key
- pembuatan API key baru
- penggantian nama API key
- pencabutan API key
- awalan API key yang membedakan kunci publik dan rahasia
- masa berlaku dan kedaluwarsa API key
- cakupan izin API key per endpoint
- rotasi API key terjadwal
- rotasi API key melalui API
- daftar alamat IP yang diizinkan untuk API key
- pembuatan endpoint webhook
- penyuntingan endpoint webhook
- penghapusan endpoint webhook
- katalog jenis peristiwa webhook
- pengiriman peristiwa uji webhook
- log pengiriman webhook dengan isi permintaan dan respons
- percobaan ulang pengiriman webhook secara otomatis dengan backoff
- percobaan ulang pengiriman webhook secara manual
- tanda tangan HMAC pada setiap pengiriman webhook
- rotasi rahasia penandatanganan webhook
- validasi URL endpoint webhook termasuk perlindungan SSRF
- playground API interaktif untuk mencoba endpoint
- editor permintaan playground untuk header dan isi JSON
- tautan playground yang dapat dibagikan
- riwayat permintaan playground
- impor dan ekspor permintaan playground dalam format curl
- dokumentasi API yang dihasilkan dari OpenAPI
- unduhan spesifikasi OpenAPI dalam JSON dan YAML
- pencarian dalam dokumentasi API
- contoh permintaan dan respons untuk setiap endpoint
- penjelajah skema respons endpoint
- panduan memulai cepat untuk developer
- resep integrasi untuk kasus penggunaan umum
- panduan pemecahan masalah integrasi API
- dokumentasi API dalam format Markdown yang dapat dibaca LLM
- berkas llms.txt untuk produk sendiri
- SDK resmi JavaScript dan TypeScript
- SDK resmi Python
- SDK resmi Go
- koleksi Postman resmi
- pembuatan kode klien dari OpenAPI
- pembuatan tipe TypeScript dari OpenAPI
- contoh aplikasi yang menggunakan SDK
- catatan perubahan setiap rilis SDK
- alat baris perintah resmi untuk API
- lingkungan sandbox terpisah dari produksi
- kunci sandbox terpisah dari kunci produksi
- data contoh realistis di sandbox
- server mock untuk pengujian tanpa memanggil API produksi
- indikator visual lingkungan sandbox yang sedang aktif
- pengujian API otomatis dalam CI
- pengujian kontrak API terhadap konsumen
- batas laju permintaan global
- batas laju permintaan per endpoint
- batas laju permintaan per API key
- header batas laju pada setiap respons API
- header Retry-After saat batas laju tercapai
- tampilan sisa kuota dan waktu reset kuota
- peringatan saat penggunaan mendekati batas laju
- batas ukuran payload permintaan yang terdokumentasi
- batas waktu permintaan yang terdokumentasi
- batas unggahan berkas yang terdokumentasi
- katalog kode error API yang dapat dicari
- format error standar problem+json
- pesan error yang menyebut penyebab dan cara perbaikan
- kebijakan versi API yang terdokumentasi
- pemberitahuan penghentian versi API sebelum tanggal sunset
- panduan migrasi antar versi API
- header peringatan deprecation pada respons API
- catatan perubahan API per rilis
- idempotensi untuk permintaan yang mengubah data
- konvensi paginasi yang konsisten
- konvensi pengurutan dan penyaringan yang konsisten
- validasi permintaan dengan pesan kesalahan per kolom
- kebijakan CORS yang terdokumentasi
- dukungan ETag untuk permintaan bersyarat
- kompresi respons API
- ID permintaan pada setiap respons untuk penelusuran
- otorisasi per objek untuk mencegah BOLA
- pengujian keamanan API berdasarkan OWASP API Security Top 10
- autentikasi OAuth 2.0 dengan PKCE untuk aplikasi pihak ketiga
- cakupan izin OAuth yang granular
- endpoint batch untuk operasi massal
- pekerjaan asinkron dengan status yang dapat diperiksa
- spesifikasi AsyncAPI untuk peristiwa asinkron
- aliran peristiwa real-time melalui SSE
- aliran peristiwa real-time melalui WebSocket
- penyaringan aliran peristiwa berdasarkan jenis peristiwa
- status kesehatan dan latensi per endpoint
- halaman status API publik
- langganan pemberitahuan perubahan status API
- integrasi model LLM dengan konfigurasi per fitur
- streaming respons LLM yang dapat dibatalkan pengguna
- fallback otomatis antar model LLM saat model utama gagal
- batas biaya token LLM per pengguna
- eval kualitas keluaran LLM dengan dataset uji
- guardrail terhadap prompt injection
- moderasi konten masukan dan keluaran LLM
- embedding dan pencarian vektor untuk data produk
- server MCP agar produk dapat dipanggil AI agent
- umpan balik kualitas jawaban LLM dari pengguna
- redaksi data pribadi sebelum dikirim ke model LLM
- laporan ketersediaan API per bulan untuk pelanggan
- kredit layanan otomatis saat SLA API tidak tercapai
- jendela pemeliharaan API yang diumumkan ke developer
- riwayat insiden API dengan akar penyebab dan tindak lanjut
- API untuk membuat dan menonaktifkan kode kupon
- API untuk memvalidasi kupon sebelum pembayaran
- API untuk membaca saldo dan riwayat komisi mitra
- API untuk menerbitkan dan mengunduh faktur pelanggan
- API untuk menghitung pajak transaksi per wilayah
- webhook peristiwa pembayaran berhasil dan gagal
- webhook peristiwa langganan berubah paket
- ekspor data pelanggan melalui API dalam format terbuka
- impor data massal melalui API dengan laporan baris gagal
- API untuk mengelola anggota dan peran dalam workspace
- API untuk membaca log audit workspace
- token akses berumur pendek untuk integrasi server ke server
- daftar aplikasi pihak ketiga yang terhubung ke akun
- pencabutan akses aplikasi pihak ketiga dari akun
- kuota penggunaan API per paket langganan
- peringatan kuota API melalui webhook dan email
- tagihan kelebihan penggunaan API yang terperinci per endpoint
- dataset eval LLM yang berversi dan dapat dibandingkan antar rilis
- pengukuran biaya token LLM per fitur dan per pelanggan
- cache respons LLM untuk permintaan yang berulang persis
- batas konkurensi permintaan LLM per pelanggan
- jejak prompt dan respons LLM yang dapat ditelusuri untuk audit
- pengujian regresi kualitas LLM sebelum rilis model baru
- API untuk mengelola embedding dan indeks vektor pelanggan
- umpan perubahan data pelanggan untuk sinkronisasi sistem luar
- replay peristiwa webhook dari rentang waktu tertentu
- simulasi kegagalan API di sandbox untuk menguji penanganan error
- sertifikasi integrasi mitra sebelum akses produksi diberikan

### Urutan pengerjaan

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

## 06-lintas-potong

Lintas-potong (sering dilupakan)

Item: 143 — Punya 5, Belum 138.

### Item

- token desain untuk warna dan tipografi dan jarak
- pustaka komponen antarmuka yang terdokumentasi
- dokumentasi komponen interaktif untuk setiap komponen
- pustaka ikon yang konsisten
- ilustrasi dan keadaan kosong yang dirancang khusus
- keadaan kosong dan memuat dan error pada setiap tampilan
- keadaan sukses dan nonaktif yang konsisten pada komponen
- kerangka skeleton saat konten dimuat
- mode gelap yang konsisten di seluruh antarmuka
- tata letak responsif dari layar kecil sampai layar lebar
- target sentuh minimal 44 piksel pada elemen interaktif
- kepatuhan aksesibilitas WCAG 2.2 AA sebagai standar minimum
- peningkatan kontras AAA sebagai opsi di atas standar AA
- indikator fokus yang terlihat jelas saat navigasi keyboard
- urutan fokus keyboard yang mengikuti urutan visual
- navigasi keyboard penuh pada antarmuka utama
- label aksesibel pada setiap elemen interaktif
- teks alternatif pada gambar yang bermakna
- pengumuman perubahan konten untuk pembaca layar
- dukungan pengurangan gerak sesuai preferensi sistem
- pengujian aksesibilitas dengan pembaca layar
- pernyataan aksesibilitas publik
- antarmuka dalam bahasa Indonesia dan Inggris
- cadangan bahasa saat terjemahan belum tersedia
- format tanggal dan angka dan mata uang sesuai locale
- dukungan tata letak kanan ke kiri
- zona waktu pengguna pada semua tampilan waktu
- rendering sisi server untuk halaman publik
- anggaran ukuran bundle yang dipantau setiap rilis
- skor performa halaman kunci memenuhi ambang yang ditetapkan
- Core Web Vitals halaman kunci memenuhi ambang yang ditetapkan
- optimasi gambar otomatis termasuk format modern
- pemuatan font tanpa menggeser tata letak
- pemuatan malas untuk konten di luar layar
- jaringan pengiriman konten untuk aset statis
- cache aset statis dengan invalidasi yang benar
- pemantauan performa pengguna nyata di lapangan
- judul dan deskripsi meta unik untuk setiap halaman
- gambar Open Graph untuk setiap halaman publik
- peta situs XML yang mutakhir
- berkas robots.txt yang benar
- URL kanonis pada setiap halaman publik
- data terstruktur schema.org pada halaman yang relevan
- tautan hreflang untuk halaman multibahasa
- pengalihan permanen saat URL berubah
- kebijakan crawler AI yang dinyatakan eksplisit
- header keamanan HTTP termasuk CSP dan HSTS
- perlindungan CSRF pada formulir yang mengubah data
- penyimpanan kata sandi dengan hashing modern
- kedaluwarsa sesi dan pencabutan sesi jarak jauh
- perlindungan terhadap percobaan masuk paksa
- pemindaian rahasia yang bocor di repositori
- pemindaian kerentanan dependensi secara berkala
- pembaruan dependensi keamanan yang cepat
- daftar bahan perangkat lunak SBOM yang mutakhir
- pengujian penetrasi berkala
- kebijakan pengungkapan kerentanan yang bertanggung jawab
- berkas security.txt yang mutakhir
- firewall aplikasi web WAF di depan layanan publik
- mitigasi serangan DDoS
- rekaman SPF untuk domain pengirim email
- tanda tangan DKIM pada email keluar
- kebijakan DMARC untuk domain pengirim email
- pemantauan deliverability dan reputasi pengirim email
- kebijakan privasi yang mutakhir
- syarat layanan yang mutakhir
- halaman kebijakan cookie
- kepatuhan UU PDP untuk pemrosesan data pribadi
- persetujuan pemrosesan data yang tercatat
- hak subjek data untuk mengakses data pribadinya
- hak subjek data untuk menghapus data pribadinya
- kebijakan retensi dan penghapusan data yang dijalankan otomatis
- klasifikasi data pribadi dan data sensitif
- anonimisasi data untuk keperluan analitik
- daftar subprosesor yang memproses data pengguna
- perjanjian pemrosesan data untuk pelanggan bisnis
- riwayat versi kebijakan privasi dan syarat layanan
- pencatatan error aplikasi dengan konteks rilis
- logging terstruktur yang dapat dicari
- tracing terdistribusi antar layanan
- alerting saat error atau latensi melewati ambang
- SLO yang ditetapkan untuk layanan kunci
- error budget yang dipantau terhadap SLO
- ID error yang dapat dikutip pengguna saat melapor
- laporan postmortem insiden besar
- jendela pemeliharaan yang diumumkan sebelumnya
- catatan rilis publik setiap versi
- backup basis data otomatis berkala
- uji pemulihan backup secara berkala
- enkripsi backup saat disimpan
- pemulihan titik waktu untuk basis data
- rencana pemulihan bencana yang terdokumentasi
- target waktu pemulihan dan kehilangan data yang ditetapkan
- lingkungan staging yang menyerupai produksi
- feature flag dengan peluncuran bertahap
- pengujian beban sebelum peluncuran besar
- pusat bantuan dengan artikel yang dapat dicari
- dukungan melalui email
- obrolan dukungan langsung di dalam produk
- umpan balik kegunaan pada artikel bantuan
- papan umpan balik dan permintaan fitur publik
- peta jalan produk publik
- program beta dengan kanal umpan balik
- analitik produk tanpa cookie pelacak pihak ketiga
- corong konversi untuk alur kunci
- analitik retensi pengguna per kohort
- eksperimen varian dengan pengukuran yang sah
- persetujuan analitik yang dapat ditarik pengguna
- atribusi sumber pendaftaran pengguna
- log audit untuk setiap perubahan data penting
- log audit yang tidak dapat diubah setelah ditulis
- ekspor log audit untuk pemeriksaan kepatuhan
- isolasi data antar tenant yang teruji otomatis
- batas sumber daya per tenant yang ditegakkan platform
- domain kustom per tenant dengan sertifikat otomatis
- pencadangan lintas wilayah untuk data kritis
- latihan pemulihan bencana terjadwal dengan laporan hasil
- failover layanan ke wilayah cadangan yang teruji
- enkripsi data saat transit untuk semua koneksi internal
- rotasi rahasia dan kunci enkripsi secara berkala
- manajemen rahasia terpusat tanpa rahasia di kode sumber
- pemantauan biaya infrastruktur per layanan
- peringatan saat biaya infrastruktur melewati anggaran
- atribusi biaya infrastruktur per tenant
- pengelolaan jalur egress keluar dengan daftar tujuan yang diizinkan
- pemantauan reputasi alamat IP pengirim dan egress
- jalur egress cadangan saat jalur utama terblokir
- sistem tiket dukungan dengan prioritas dan status yang jelas
- target waktu respons dukungan per tingkat prioritas
- eskalasi tiket dukungan yang melewati target respons
- basis pengetahuan internal untuk tim dukungan
- survei kepuasan setelah tiket dukungan selesai
- perhitungan pajak penjualan yang mengikuti aturan wilayah pelanggan
- nomor faktur berurutan yang tidak dapat dilompati
- rekonsiliasi pembayaran dengan catatan transaksi harian
- pengelolaan kode kupon dan masa berlakunya
- pengelolaan komisi mitra dan jadwal pembayarannya
- deteksi transaksi mencurigakan sebelum pembayaran diproses
- anggaran kinerja halaman yang menggagalkan rilis bila terlampaui
- pemantauan ukuran dan biaya query basis data terberat
- pengarsipan data lama ke penyimpanan murah yang tetap dapat dicari
- portabilitas data pelanggan dalam format terbuka yang terdokumentasi
- penghapusan akun yang menghapus data di semua layanan turunan

### Urutan pengerjaan

1. gambar Open Graph untuk setiap halaman publik
2. peta situs XML yang mutakhir
3. header keamanan HTTP termasuk CSP dan HSTS
4. pencatatan error aplikasi dengan konteks rilis
5. logging terstruktur yang dapat dicari
6. alerting saat error atau latensi melewati ambang
7. backup basis data otomatis berkala
8. uji pemulihan backup secara berkala
9. kepatuhan UU PDP untuk pemrosesan data pribadi
10. pusat bantuan dengan artikel yang dapat dicari


## Format laporan audit

```text
Bagian: <nomor> <nama bagian>
Punya: <jumlah>
Belum: <jumlah>
Urutan:
1. <nama item>
2. <nama item>
```
