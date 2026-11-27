# Glosarium

English: [`docs/glossary.md`](../../../docs/glossary.md)

Istilah yang dipakai di seluruh checklist. Definisi sengaja pendek.

## Konsep inti

| Istilah | Arti |
|---|---|
| Item | Satu fitur, ditulis satu baris. Satuan checklist. |
| Have | Status item yang ada di produk berjalan dan berfungsi saat dipakai. Butuh bukti. |
| Missing | Status item yang tidak ada, setengah jadi, atau rusak. Status bawaan. |
| Order | Daftar berperingkat item Missing dalam satu bagian, nomor 1 paling awal. |
| Bagian | Satu dari enam kelompok item. Jumlahnya tetap enam. |
| Skor | `Have ÷ jumlah item` untuk satu bagian. Tidak pernah dijumlahkan antar bagian. |

## Area produk

| Istilah | Arti |
|---|---|
| Shell | Rangka tetap di sekeliling konten: header, navigasi, pencarian, notifikasi, footer. |
| Landing | Permukaan marketing publik: hero, bukti sosial, harga, perbandingan, FAQ. |
| Onboarding | Semua yang terjadi antara daftar dan aksi berguna pertama: wizard, alur email, empty state. |
| Dashboard | Permukaan produk setelah login: navigasi, tabel, filter, chart, pengaturan. |
| Developer-facing | Kebutuhan integrator: API key, referensi, playground, webhook, status page, SDK. |
| Lintas-potong | Hal yang menyentuh semua bagian: aksesibilitas, keamanan, performa, SEO, legal, observability. |

## Istilah teknis

| Istilah | Arti |
|---|---|
| Command palette | Pencarian dan peluncur aksi berbasis keyboard, biasanya ⌘K atau Ctrl+K. |
| Breadcrumb | Jalur halaman saat ini di dalam hierarki, dengan leluhur yang bisa diklik. |
| Drawer | Panel yang bergeser menutup konten, dipakai untuk navigasi atau detail di mobile. |
| Empty state | Tampilan sebelum ada data, termasuk aksi yang menciptakan data pertama. |
| Skeleton | Bentuk placeholder saat konten dimuat, ukurannya menyerupai konten asli. |
| Toast | Pesan singkat penanda aksi selesai, beda dengan error inline. |
| Rate limit | Batas jumlah request per jendela waktu, dengan header pemberi tahu kapan boleh mengulang. |
| Idempotency key | Nilai dari klien yang membuat request berulang aman diulang tanpa efek ganda. |
| Webhook | Callback server ke server saat sebuah peristiwa terjadi. |
| SSE | Server-Sent Events: satu koneksi HTTP panjang yang mengalirkan pembaruan dari server ke browser. |
| OpenAPI | Deskripsi API yang bisa dibaca mesin: endpoint, parameter, respons. |
| Playground | Halaman interaktif untuk memanggil API dari browser tanpa menulis kode. |
| Workspace | Wadah yang mengelompokkan anggota, proyek, dan pengaturan untuk satu tim. |
| Audit log | Catatan kronologis siapa melakukan apa dan kapan, untuk investigasi dan kepatuhan. |
| CORS | Aturan browser yang menentukan origin mana boleh memanggil API dari domain lain. |
| CSP | Content Security Policy: aturan sumber daya apa saja yang boleh dimuat halaman. |
| SLA | Service Level Agreement: janji tertulis soal uptime atau waktu respons dukungan. |
| DPA | Data Processing Agreement: bagaimana data pribadi diproses, disimpan, dan dilindungi. |
| PWA | Progressive Web App: aplikasi web yang bisa diinstal dan dipakai offline. |
| WCAG | Web Content Accessibility Guidelines. Checklist menyasar level AA. |
| Reduced motion | Preferensi browser yang meminta animasi dihapus atau dipersingkat. |
| Churn | Persentase pengguna yang berhenti memakai produk pada periode tertentu. |
